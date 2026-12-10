#!/usr/bin/env python3
"""Pure-python BSDIFF40 patcher: bspatch.py <old> <new> <patch>"""
import sys, bz2, struct

def offtin(b):
    y = b[7] & 0x7f
    for i in range(6, -1, -1):
        y = y * 256 + b[i]
    if b[7] & 0x80:
        y = -y
    return y

def main():
    oldf, newf, patchf = sys.argv[1], sys.argv[2], sys.argv[3]
    old = open(oldf, 'rb').read()
    patch = open(patchf, 'rb').read()
    if patch[:8] != b'BSDIFF40':
        sys.exit('not a BSDIFF40 patch')
    ctrl_len = offtin(patch[8:16]); diff_len = offtin(patch[16:24]); newsize = offtin(patch[24:32])
    ctrl = bz2.decompress(patch[32:32 + ctrl_len])
    diff = bz2.decompress(patch[32 + ctrl_len:32 + ctrl_len + diff_len])
    extra = bz2.decompress(patch[32 + ctrl_len + diff_len:])
    out = bytearray()
    oldpos = 0; cp = 0; dp = 0; ep = 0
    while len(out) < newsize:
        if cp + 24 > len(ctrl):
            sys.exit('control block exhausted')
        x = offtin(ctrl[cp:cp + 8]); y = offtin(ctrl[cp + 8:cp + 16]); z = offtin(ctrl[cp + 16:cp + 24])
        cp += 24
        if x < 0 or y < 0 or oldpos + x > len(old):
            sys.exit('bad control triple')
        seg = bytearray(diff[dp:dp + x])
        dp += x
        for i in range(len(seg)):
            seg[i] = (seg[i] + old[oldpos + i]) & 0xff
        out += seg
        oldpos += x
        out += extra[ep:ep + y]
        ep += y
        oldpos += z
    if len(out) != newsize:
        sys.exit('size mismatch')
    open(newf, 'wb').write(bytes(out))
    print('wrote', len(out), 'bytes')

if __name__ == '__main__':
    main()
