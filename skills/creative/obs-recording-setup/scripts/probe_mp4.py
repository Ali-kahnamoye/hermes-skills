#!/usr/bin/env python
"""Probe an MP4/MOV without ffprobe: per-track handler, codec fourcc,
resolution and (for audio) channel count + sample rate.

Usage: python probe_mp4.py <file.mp4>

The point is to *prove* what OBS produced: codec tag (hvc1/hev1/avc1/av01),
real canvas size, and how many audio tracks survived the mux (multi-track
audio is easy to configure and easy to silently lose).
"""
import struct
import sys


def boxes(d, s, e):
    i = s
    while i + 8 <= e:
        size, typ = struct.unpack(">I4s", d[i:i + 8])
        hdr = 8
        if size == 1:
            size = struct.unpack(">Q", d[i + 8:i + 16])[0]
            hdr = 16
        elif size == 0:
            size = e - i
        if size < 8:
            break
        yield typ.decode("latin1"), i + hdr, i + size
        i += size


def find(d, s, e, path):
    results = [(s, e)]
    for name in path:
        nxt = []
        for a, b in results:
            for typ, cs, ce in boxes(d, a, b):
                if typ == name:
                    nxt.append((cs, ce))
        results = nxt
    return results


def probe(path):
    d = open(path, "rb").read()
    tracks = find(d, 0, len(d), ["moov", "trak"])
    print("file: %s | tracks: %d" % (path.replace("\\", "/").split("/")[-1], len(tracks)))
    for i, (ts, te) in enumerate(tracks, 1):
        hdlr = find(d, ts, te, ["mdia", "hdlr"])
        kind = d[hdlr[0][0] + 8:hdlr[0][0] + 12].decode("latin1") if hdlr else "?"
        stsd = find(d, ts, te, ["mdia", "minf", "stbl", "stsd"])
        entry = stsd[0][0] + 8               # skip version/flags + entry_count
        fourcc = d[entry + 4:entry + 8].decode("latin1") if stsd else "?"
        tkhd = find(d, ts, te, ["tkhd"])[0]
        tb = d[tkhd[0]:tkhd[1]]
        woff = 88 if tb[0] == 1 else 76      # width/height in 16.16 fixed point
        w = struct.unpack(">I", tb[woff:woff + 4])[0] / 65536
        h = struct.unpack(">I", tb[woff + 4:woff + 8])[0] / 65536
        extra = ""
        if kind == "soun":
            ch = struct.unpack(">H", d[entry + 24:entry + 26])[0]
            sr = struct.unpack(">I", d[entry + 32:entry + 36])[0] >> 16
            extra = " | channels=%d samplerate=%d" % (ch, sr)
        print("  track %d: %-4s codec=%-5s %dx%d%s" % (i, kind, fourcc, round(w), round(h), extra))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("usage: python probe_mp4.py <file.mp4>")
    probe(sys.argv[1])
