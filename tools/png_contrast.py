"""Approximate text contrast from a screenshot region (stdlib only).

Usage: python -I tools/png_contrast.py image.png x0 y0 x1 y1

Takes the most common colour in the box as background and the colour furthest
from it as text, then prints the WCAG contrast ratio. Anti-aliased small text
rarely reaches its true colour, so the result is a rough estimate (usually a
lower bound); confirm with DevTools or a contrast checker before reporting.
Supports 8-bit non-interlaced RGB/RGBA PNG.
"""
import collections, struct, sys, zlib


def load(path):
    data = open(path, "rb").read()
    pos, idat = 8, b""
    while pos < len(data):
        n, t = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + n]
        if t == b"IHDR":
            w, h, depth, ctype, _, _, interlace = struct.unpack(">IIBBBBB", chunk)
        if t == b"IDAT":
            idat += chunk
        pos += 12 + n
    if depth != 8 or interlace != 0 or ctype not in (2, 6):
        raise SystemExit("unsupported PNG (need 8-bit non-interlaced RGB/RGBA)")
    bpp = 3 if ctype == 2 else 4
    raw, stride, rows, prev, off = zlib.decompress(idat), w * bpp, [], bytearray(w * bpp), 0
    for _ in range(h):
        f = raw[off]
        cur = bytearray(raw[off + 1:off + 1 + stride])
        off += 1 + stride
        for x in range(stride):
            a = cur[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if f == 1:
                cur[x] = (cur[x] + a) & 255
            elif f == 2:
                cur[x] = (cur[x] + b) & 255
            elif f == 3:
                cur[x] = (cur[x] + (a + b) // 2) & 255
            elif f == 4:
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                cur[x] = (cur[x] + pr) & 255
        rows.append(cur)
        prev = cur
    return w, h, bpp, rows


def luminance(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main(argv):
    path, x0, y0, x1, y1 = argv[0], *map(int, argv[1:5])
    w, h, bpp, rows = load(path)
    px = [tuple(rows[y][x * bpp:x * bpp + 3]) for y in range(y0, min(y1, h)) for x in range(x0, min(x1, w))]
    bg = collections.Counter(px).most_common(1)[0][0]
    fg = max(px, key=lambda c: ratio(c, bg))
    print(f"background={bg} text~{fg} contrast~{ratio(fg, bg):.2f}:1 (approximate)")


if __name__ == "__main__":
    if len(sys.argv) != 6:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
