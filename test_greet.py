import unittest

from greet import greet


class GreetTest(unittest.TestCase):
    def test_greet_with_name(self):
        self.assertEqual(greet("Collin"), "Hallo, Collin!")

    def test_greet_with_empty_string(self):
        self.assertEqual(greet(""), "Hallo, !")


if __name__ == "__main__":
    unittest.main()
