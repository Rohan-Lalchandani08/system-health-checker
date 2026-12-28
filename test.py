import unittest
from health import check


class TestHealth(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(check(50, 80), "OK")

    def test_warning(self):
        self.assertEqual(check(90, 80), "WARNING")


if __name__ == "__main__":
    unittest.main()