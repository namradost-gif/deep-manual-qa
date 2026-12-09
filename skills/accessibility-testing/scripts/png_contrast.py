"""Approximate text contrast from a screenshot region (stdlib only).

Usage: python -I png_contrast.py image.png x0 y0 x1 y1

Takes the most common colour in the box as the background and the colour
furthest from it as the text, then prints the WCAG contrast ratio.

Limits: pick a box that contains only text and its background (no icons,
borders or images). Anti-aliased small text rarely reaches its true colour and
backgrounds may be gradients, so the result is a rough estimate; confirm with
DevTools or a contrast checker before reporting. Supports 8-bit, non-interlaced
PNG (greyscale, palette, RGB, with or without alpha).
"""
import collections
import struct
import sys
import zlib

CHANNELS = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}  # PNG colour type -> samples per pixel


def load(path, max_rows=None):
    """Return (width, height, to_rgb(row, x), rows); decodes at most max_rows rows."""
    data = open(path, "rb").read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("not a PNG file")
    pos, idat, ihdr, palette = 8, b"", None, None
    while pos + 8 <= len(data):
        n, t = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + n]
        if t == b"IHDR":
            ihdr = struct.unpack(">IIBBBBB", chunk)
        elif t == b"PLTE":
            palette = [tuple(chunk[i:i + 3]) for i in range(0, len(chunk), 3)]
        elif t == b"IDAT":
            idat += chunk
        pos += 12 + n
    if ihdr is None:
        raise SystemExit("invalid PNG: missing IHDR")
    w, h, depth, ctype, _, _, interlace = ihdr
    if depth != 8 or interlace != 0 or ctype not in CHANNELS:
        raise SystemExit("unsupported PNG (need 8-bit, non-interlaced)")
    if ctype == 3 and palette is None:
        raise SystemExit("invalid PNG: palette image without PLTE")
    bpp = CHANNELS[ctype]
    stride, raw = w * bpp, zlib.decompress(idat)
    rows, prev, off = [], bytearray(stride), 0
    for _ in range(h if max_rows is None else min(h, max_rows)):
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

    def rgb(row, x):
        if ctype in (0, 4):
            g = row[x * bpp]
            return (g, g, g)
        if ctype == 3:
            return palette[row[x]]
        return tuple(row[x * bpp:x * bpp + 3])

    return w, h, rgb, rows


def luminance(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def estimate(path, x0, y0, x1, y1):
    """Return (background, text, contrast_ratio) for the box [x0,x1) x [y0,y1)."""
    if min(x0, y0) < 0 or x1 <= x0 or y1 <= y0:
        raise SystemExit("invalid box: need 0 <= x0 < x1 and 0 <= y0 < y1")
    w, h, rgb, rows = load(path, max_rows=y1)
    if x1 > w or y1 > h:
        raise SystemExit(f"box outside the image ({w}x{h})")
    px = [rgb(rows[y], x) for y in range(y0, y1) for x in range(x0, x1)]
    bg = collections.Counter(px).most_common(1)[0][0]
    fg = max(px, key=lambda c: ratio(c, bg))
    return bg, fg, ratio(fg, bg)


def main(argv):
    try:
        x0, y0, x1, y1 = map(int, argv[1:5])
    except ValueError:
        raise SystemExit(__doc__)
    bg, fg, r = estimate(argv[0], x0, y0, x1, y1)
    print(f"background={bg} text~{fg} contrast~{r:.2f}:1 (approximate)")


if __name__ == "__main__":
    if len(sys.argv) != 6:
        raise SystemExit(__doc__)
    main(sys.argv[1:])
