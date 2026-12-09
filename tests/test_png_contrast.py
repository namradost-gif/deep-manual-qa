import pathlib
import struct
import sys
import tempfile
import unittest
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "accessibility-testing" / "scripts"))
import png_contrast  # noqa: E402


def write_png(path, pixels, ctype=2):
    """pixels: list of rows, each a list of tuples (RGB) or ints (grey)."""
    h, w = len(pixels), len(pixels[0])
    raw = b""
    for row in pixels:
        raw += b"\x00" + b"".join(bytes(p) if isinstance(p, tuple) else bytes([p]) for p in row)

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))

    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, ctype, 0, 0, 0))
    data += chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b"")
    pathlib.Path(path).write_bytes(data)


class PngContrastTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.p = pathlib.Path(self.t.name) / "x.png"

    def tearDown(self):
        self.t.cleanup()

    def test_black_on_white_is_21(self):
        rows = [[(255, 255, 255)] * 8 for _ in range(8)]
        rows[3][3] = (0, 0, 0)
        rows[4][3] = (0, 0, 0)
        write_png(self.p, rows)
        bg, fg, r = png_contrast.estimate(self.p, 0, 0, 8, 8)
        self.assertEqual((bg, fg), ((255, 255, 255), (0, 0, 0)))
        self.assertAlmostEqual(r, 21.0, places=1)

    def test_greyscale_supported(self):
        rows = [[255] * 4 for _ in range(4)]
        rows[1][1] = 0
        write_png(self.p, rows, ctype=0)
        self.assertAlmostEqual(png_contrast.estimate(self.p, 0, 0, 4, 4)[2], 21.0, places=1)

    def test_invalid_box_exits(self):
        write_png(self.p, [[(1, 2, 3)] * 4 for _ in range(4)])
        for box in [(2, 2, 2, 3), (-1, 0, 2, 2), (0, 0, 9, 9)]:
            with self.assertRaises(SystemExit):
                png_contrast.estimate(self.p, *box)

    def test_not_a_png_exits(self):
        self.p.write_bytes(b"hello")
        with self.assertRaises(SystemExit):
            png_contrast.estimate(self.p, 0, 0, 1, 1)


if __name__ == "__main__":
    unittest.main()
