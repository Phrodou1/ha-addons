"""Regression tests for PS5 wake credential conversion (no console needed)."""

import unittest

from wakeup_compat import wakeup_credential_from_regist_key


class WakeupCredentialTests(unittest.TestCase):
    def test_even_length_matches_upstream(self):
        inner_hex = "1a2b3c4d"
        upstream = str(int.from_bytes(bytes.fromhex(inner_hex), "big"))
        self.assertEqual(wakeup_credential_from_regist_key(inner_hex.encode().hex()), upstream)

    def test_odd_length_hex_no_longer_fails(self):
        inner_hex = "a1b2c3d"  # old nested bytes.fromhex raises at position 7
        self.assertEqual(
            wakeup_credential_from_regist_key(inner_hex.encode().hex()),
            str(int(inner_hex, 16)),
        )

    def test_odd_length_with_leading_zeroes(self):
        self.assertEqual(wakeup_credential_from_regist_key(b"0000f".hex()), "15")

    def test_invalid_content_is_rejected(self):
        with self.assertRaises(ValueError):
            wakeup_credential_from_regist_key(b"1234XYZ".hex())

    def test_invalid_outer_encoding_is_rejected(self):
        with self.assertRaises(ValueError):
            wakeup_credential_from_regist_key("this-is-not-hex")

    def test_empty_key_is_rejected(self):
        with self.assertRaises(ValueError):
            wakeup_credential_from_regist_key("")


if __name__ == "__main__":
    unittest.main()
