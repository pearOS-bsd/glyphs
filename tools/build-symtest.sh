#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# Builds tools/symtest.m ON pearOS / FreeBSD (clang for x86_64-apple-macosx + ld64.lld, the way IconServices/build-bsd.sh does it):
#   sh build-symtest.sh OUTDIR      needs SDK_WORK (default /root/oss) and pearOS-bsd/darwinator's tests/macho-toolchain (DARWINATOR, default /root/darwinator)
set -e
OUT="${1:?output directory}"; H="$(cd "$(dirname "$0")" && pwd)"; W="${SDK_WORK:-/root/oss}"; I="$W/sdk/usr/include"; D="${DARWINATOR:-/root/darwinator}"
RES=$(ls -d /usr/local/llvm*/lib/clang/*/include 2>/dev/null | tail -1); LD=$(ls /usr/local/llvm*/bin/ld64.lld 2>/dev/null | tail -1)
rm -rf "$OUT/ravyn"; mkdir -p "$OUT/o" "$OUT/fw"
cp -R "$W/sdk/ravyn" "$OUT/ravyn"; grep -rl "typedef float CGFloat;" "$OUT/ravyn" | while read f; do sed -i.bak "s/typedef float CGFloat;/typedef double CGFloat;/" "$f"; rm -f "$f.bak"; done
T="--target=x86_64-apple-macosx14.0 -DXNU_PLATFORM_MacOSX -nostdinc -isystem $RES -isystem $I"
clang $T -x objective-c -fobjc-runtime=macosx-14.0 -fobjc-arc -Wno-everything -O1 -isystem "$OUT/ravyn" -isystem "$W/sdk/stubs" -c "$H/symtest.m" -o "$OUT/o/symtest.o"
FW=""; for n in Foundation CoreFoundation CoreGraphics ImageIO; do
	V=A; [ $n = Foundation ] && V=C; mkdir -p "$OUT/fw/$n.framework"; printf -- "--- !tapi-tbd\ntbd-version:     4\ntargets:         [ x86_64-macos ]\ninstall-name:    '/System/Library/Frameworks/$n.framework/Versions/$V/$n'\ncurrent-version: 1\nexports:\n  - targets:         [ x86_64-macos ]\n    symbols:         []\n...\n" > "$OUT/fw/$n.framework/$n.tbd"; FW="$FW -framework $n"; done
$LD -arch x86_64 -platform_version macos 14.0 14.0 -undefined dynamic_lookup -F"$OUT/fw" -L"$D/tests/macho-toolchain" -L"$D/tests/macho-toolchain/objc" -lSystem -lobjc $FW -o "$OUT/symtest" "$OUT/o/symtest.o"
echo "built $OUT/symtest"
