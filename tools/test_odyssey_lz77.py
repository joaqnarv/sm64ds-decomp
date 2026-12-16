import unittest

from odyssey_lz77 import (
    LZ77DecodeError,
    decompress_lz10,
    decompress_sm64ds_resource,
)


class LZ77Tests(unittest.TestCase):
    def test_literals(self):
        # LZ10 header: output size 3; one flag byte with three literal bits.
        self.assertEqual(decompress_lz10(bytes([0x10, 3, 0, 0, 0, 65, 66, 67])), b"ABC")

    def test_overlapping_back_reference(self):
        # One literal 'A', then a length-five distance-one copy.
        stream = bytes([0x10, 6, 0, 0, 0x40, 65, 0x20, 0x00])
        self.assertEqual(decompress_lz10(stream), b"AAAAAA")

    def test_sm64ds_prefix(self):
        stream = b"LZ77" + bytes([0x10, 3, 0, 0, 0, 65, 66, 67])
        self.assertEqual(decompress_sm64ds_resource(stream), b"ABC")

    def test_bad_prefix(self):
        with self.assertRaises(LZ77DecodeError):
            decompress_sm64ds_resource(b"NOPE" + bytes([0x10, 0, 0, 0]))

    def test_invalid_back_reference(self):
        stream = bytes([0x10, 3, 0, 0, 0x80, 0, 0])
        with self.assertRaises(LZ77DecodeError):
            decompress_lz10(stream)


if __name__ == "__main__":
    unittest.main()
