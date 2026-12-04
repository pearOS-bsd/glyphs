# SPDX-License-Identifier: GPL-3.0-only
# Writer (and a small reader for the tests) of the BOM store that Apple's asset catalogs (.car) live in.
# The layout is the one CoreUI reads: header, block table, named variables, B+ trees ("tree" blocks).
import struct


class BomWriter:
    def __init__(self):
        self.blocks = [b""]          # block 0 is the null block
        self.vars = []               # (name, block index)

    def add(self, data):
        self.blocks.append(bytes(data))
        return len(self.blocks) - 1

    def set_var(self, name, index):
        self.vars.append((name, index))

    def add_tree(self, entries, keysize=0xFFFFFFFF, flag=0, block_size=4096, per_leaf=None):
        """entries: [(key bytes, value bytes)]; sorted here by key bytes (the order CoreUI's catalogs keep).
        Trees with fixed-size keys (keysize != 0xFFFFFFFF) also keep the keys INLINE in every page, after the table of
        (value block, key block) pairs: CoreUI's page search reads them there.  Returns the block index of the tree header."""
        entries = sorted(entries, key=lambda e: e[0])
        fixed = keysize not in (0xFFFFFFFF, 0)
        if per_leaf is None:
            per_leaf = 250 if fixed else max(1, (block_size - 12) // 8 - 10)
        keys = [k for k, _ in entries]
        pairs = [(self.add(v), self.add(k)) for k, v in entries]       # (value block, key block)
        chunks = [list(range(i, min(i + per_leaf, len(pairs)))) for i in range(0, len(pairs), per_leaf)] or [[]]

        def page(isleaf, idx, fwd, back, kids):          # kids: [(first u32, second u32, key bytes)]
            body = struct.pack(">HHII", isleaf, len(kids), fwd, back) + b"".join(struct.pack(">II", a, b_) for a, b_, _ in kids)
            if fixed:      # the keys start 4 bytes after the pair table (16 + 8n), as in the system's catalogs
                body += b"\0\0\0\0" + b"".join(kb for _, _, kb in kids)
            # the allocation of a page is block_size bytes, plus the inline keys of a fixed-key tree (what CoreUI's catalogs have)
            return body.ljust(block_size + (len(kids) * keysize if fixed else 0), b"\0")

        leaf_ids = [self.add(b"") for _ in chunks]                     # reserve ids, fill below
        for n, (lid, chunk) in enumerate(zip(leaf_ids, chunks)):
            fwd = leaf_ids[n + 1] if n + 1 < len(leaf_ids) else 0
            back = leaf_ids[n - 1] if n else 0
            self.blocks[lid] = page(1, lid, fwd, back, [(pairs[i][0], pairs[i][1], keys[i]) for i in chunk])
        if len(leaf_ids) == 1:
            root = leaf_ids[0]
        else:
            kids = [(lid, pairs[chunk[-1]][1], keys[chunk[-1]]) for lid, chunk in zip(leaf_ids, chunks)]
            root = self.add(page(0, 0, 0, 0, kids))
        head = b"tree" + struct.pack(">IIIIB", 1, root, block_size, len(pairs), flag)
        head += struct.pack(">I", keysize) + b"\0\0\0\0"
        return self.add(head)

    def add_int_tree(self, items, block_size=1024, flag=1):
        """a tree whose keys are 32-bit integers stored in the key slot itself (BITMAPKEYS: identifier -> info), items: [(int, value bytes)]"""
        items = sorted(items)
        pairs = [(self.add(v), k) for k, v in items]
        per = (block_size - 12) // 8 - 4
        chunks = [pairs[i:i + per] for i in range(0, len(pairs), per)] or [[]]
        ids = [self.add(b"") for _ in chunks]
        for n, (pid, chunk) in enumerate(zip(ids, chunks)):
            body = struct.pack(">HHII", 1, len(chunk), ids[n + 1] if n + 1 < len(ids) else 0, ids[n - 1] if n else 0)
            self.blocks[pid] = (body + b"".join(struct.pack(">II", v, k) for v, k in chunk)).ljust(block_size, b"\0")
        if len(ids) == 1:
            root = ids[0]
        else:
            body = struct.pack(">HHII", 0, len(ids), 0, 0) + b"".join(struct.pack(">II", pid, chunk[-1][1]) for pid, chunk in zip(ids, chunks))
            root = self.add(body.ljust(block_size, b"\0"))
        head = b"tree" + struct.pack(">IIIIB", 1, root, block_size, len(pairs), flag) + b"\0" * 8
        return self.add(head)

    def build(self):
        out = bytearray(b"\0" * 32)
        table = []
        for data in self.blocks:
            if not data:
                table.append((0, 0))
                continue
            while len(out) % 4:
                out.append(0)
            table.append((len(out), len(data)))
            out += data
        while len(out) % 4:
            out.append(0)
        ioff = len(out)
        out += struct.pack(">I", len(table)) + b"".join(struct.pack(">II", o, l) for o, l in table)
        ilen = len(out) - ioff
        voff = len(out)
        out += struct.pack(">I", len(self.vars))
        for name, idx in self.vars:
            nb = name.encode()
            out += struct.pack(">IB", idx, len(nb)) + nb
        vlen = len(out) - voff
        out[0:32] = b"BOMStore" + struct.pack(">6I", 1, len(table), ioff, ilen, voff, vlen)
        return bytes(out)


class BomReader:
    def __init__(self, data):
        self.b = data
        assert data[:8] == b"BOMStore"
        _, self.n, self.ioff, _, voff, _ = struct.unpack(">6I", data[8:32])
        nv = struct.unpack(">I", data[voff:voff + 4])[0]
        p = voff + 4
        self.vars = {}
        for _ in range(nv):
            idx, ln = struct.unpack(">IB", data[p:p + 5])
            self.vars[data[p + 5:p + 5 + ln].decode()] = idx
            p += 5 + ln

    def blk(self, i):
        o, l = struct.unpack(">II", self.b[self.ioff + 4 + 8 * i:self.ioff + 12 + 8 * i])
        return self.b[o:o + l]

    def tree(self, name):
        t = self.blk(self.vars[name])
        assert t[:4] == b"tree"
        node = struct.unpack(">I", t[8:12])[0]
        while True:                                   # down the first children to the leftmost leaf
            n = self.blk(node)
            if struct.unpack(">H", n[:2])[0]:
                break
            node = struct.unpack(">I", n[12:16])[0]
        out = []
        while node:
            n = self.blk(node)
            cnt = struct.unpack(">H", n[2:4])[0]
            for k in range(cnt):
                v, key = struct.unpack(">II", n[12 + 8 * k:20 + 8 * k])
                out.append((self.blk(key), self.blk(v)))
            node = struct.unpack(">I", n[4:8])[0]
        return out
