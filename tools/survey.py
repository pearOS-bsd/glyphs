#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""survey.py VALID_NAMES.txt DIR...: which symbol names do the sources ask for, ranked by number of uses.
VALID_NAMES.txt: one SF symbol name per line (the set of names the system knows; used only to tell a symbol name from any other
string, nothing of it is stored here).  Prints `count name files`; names.txt is the result of the run over the pearOS apps."""
import os, re, sys, collections
valid = {l.strip() for l in open(sys.argv[1]) if l.strip()}
lit = re.compile(r'@?"([a-z][a-z0-9]*(?:\.[a-z0-9]+)*)"')
cnt, where = collections.Counter(), collections.defaultdict(set)
for root in sys.argv[2:]:
    for dp, dn, fn in os.walk(root):
        if "/.git" in dp:
            continue
        for f in fn:
            if f.endswith((".m", ".h", ".c", ".mm", ".swift", ".plist")):
                for m in lit.finditer(open(os.path.join(dp, f), errors="ignore").read()):
                    if m.group(1) in valid and len(m.group(1)) > 2:
                        cnt[m.group(1)] += 1; where[m.group(1)].add(os.path.relpath(os.path.join(dp, f), os.path.dirname(root.rstrip("/"))))
for n, c in cnt.most_common():
    print(c, n, ",".join(sorted(where[n]))[:100])
