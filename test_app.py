
import unittest
from app import get_greeting


class TestGreeting(unittest.TestCase):

    def test_greeting(self):
        result = get_greeting("Kishen")
        self.assertEqual(
            result,
            "Hello, Kishen! Welcome to Python CI/CD."
        )

    def test_greeting_with_different_name(self):
        result = get_greeting("Alex")
        self.assertEqual(
            result,
            "Hello, Alex! Welcome to Python CI/CD."
        )


if __name__ == "__main__":
    unittest.main()
