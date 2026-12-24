import unittest
from iban_validator import validate, format_iban

# Well-known example IBANs from the IBAN registry / Wikipedia.
VALID = ["DE89 3704 0044 0532 0130 00", "GB29 NWBK 6016 1331 9268 19",
         "FR14 2004 1010 0505 0001 3M02 606", "CH93 0076 2011 6238 5295 7"]
class TestIban(unittest.TestCase):
    def test_valid_examples(self):
        for iban in VALID:
            self.assertTrue(validate(iban)[0], iban)
    def test_typo_fails_checksum(self):
        ok, reason = validate("DE89 3704 0044 0532 0130 01")
        self.assertFalse(ok)
        self.assertIn("checksum", reason)
    def test_length_and_structure(self):
        self.assertFalse(validate("DE89 3704 0044")[0])
        self.assertFalse(validate("not an iban")[0])
        self.assertEqual(format_iban("de89370400440532013000"),
                         "DE89 3704 0044 0532 0130 00")

if __name__ == "__main__":
    unittest.main()
