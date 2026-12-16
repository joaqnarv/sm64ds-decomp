import unittest

from odyssey_anim_audit import ResourceFormatError, inspect_bca, inspect_bmd


class AnimationAuditTests(unittest.TestCase):
    def test_bmd_single_bone_header(self):
        raw = bytearray(0x78)
        struct_pack = __import__("struct").pack_into
        struct_pack("<I", raw, 0x04, 1)
        struct_pack("<I", raw, 0x08, 0x38)
        struct_pack("<I", raw, 0x0c, 0)
        struct_pack("<iii", raw, 0x38 + 0x24, 1, 2, 3)
        result = inspect_bmd(bytes(raw))
        self.assertEqual(result["num_bones"], 1)
        self.assertEqual(result["bones"][0]["rest_translation"], [1, 2, 3])

    def test_bca_track_count_from_trailing_table(self):
        raw = bytearray(0x18 + 0x24 * 2)
        __import__("struct").pack_into("<H", raw, 0x02, 30)
        raw[0x04] = 1
        __import__("struct").pack_into("<IIII", raw, 0x08, 0x18, 0x18, 0x18, 0x18)
        result = inspect_bca(bytes(raw))
        self.assertEqual(result["num_frames"], 30)
        self.assertEqual(result["track_count_from_file_tail"], 2)

    def test_rejects_bad_bmd_pointer(self):
        raw = bytearray(0x38)
        __import__("struct").pack_into("<I", raw, 0x04, 1)
        __import__("struct").pack_into("<I", raw, 0x08, 0x37)
        with self.assertRaises(ResourceFormatError):
            inspect_bmd(bytes(raw))

    def test_rejects_partial_bca_track(self):
        raw = bytearray(0x19)
        __import__("struct").pack_into("<IIII", raw, 0x08, 0x18, 0x18, 0x18, 0x18)
        with self.assertRaises(ResourceFormatError):
            inspect_bca(bytes(raw))


if __name__ == "__main__":
    unittest.main()
