import unittest

from hello import greet, main


class TestHello(unittest.TestCase):
    def test_default(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_name(self):
        self.assertEqual(greet("Casey"), "Hello, Casey!")

    def test_main_with_name(self):
        self.assertEqual(main(["hello.py", "Casey"]), "Hello, Casey!")

    def test_main_without_name(self):
        self.assertEqual(main(["hello.py"]), "Hello, world!")


if __name__ == "__main__":
    unittest.main()
