
import unittest
from ip_validation import validate_ip


class TestIPValidation(unittest.TestCase):

    def test_valid_ipv4(self):
        result = validate_ip("192.168.1.1")
        self.assertTrue(result["valid"])
        self.assertEqual(result["version"], 4)

    def test_valid_ipv6(self):
        result = validate_ip("2001:db8::1")
        self.assertTrue(result["valid"])
        self.assertEqual(result["version"], 6)

    def test_invalid_ip(self):
        result = validate_ip("999.999.999.999")
        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
