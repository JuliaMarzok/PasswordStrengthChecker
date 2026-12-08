
import unittest
from password_checker import check_password


class TestPasswordChecker(unittest.TestCase):

    def test_weak_password(self):

        result = check_password("abc")

        self.assertEqual(
            result["strength"], "Weak"
        )


    def test_common_password(self):

        result = check_password("password123")

        self.assertTrue(result["common"])

        self.assertEqual(
            result["strength"], "Weak"
        )


    def test_moderate_password(self):

        result = check_password("Apple789!")

        self.assertEqual(
            result["strength"], "Moderate"
        )


    def test_strong_password(self):

        result = check_password(
            "River!Cloud72Moon"
        )

        self.assertEqual(
            result["strength"], "Strong"
        )


    def test_very_strong_password(self):

        result = check_password(
            "Cedar!Moon82River#Cloud"
        )

        self.assertEqual(
            result["strength"], "Very Strong"
        )


    def test_password_length(self):

        result = check_password("Hello123")

        self.assertEqual(result["length"], 8)


    def test_uppercase(self):

        result = check_password("Hello")

        self.assertTrue(result["uppercase"])


    def test_lowercase(self):

        result = check_password("Hello")

        self.assertTrue(result["lowercase"])


    def test_numbers(self):

        result = check_password("Hello123")

        self.assertTrue(result["numbers"])


    def test_special_characters(self):

        result = check_password("Hello!")

        self.assertTrue(result["special"])


    def test_predictable_pattern(self):

        result = check_password("Hello1234")

        self.assertTrue(result["pattern"])


    def test_recommendations(self):

        result = check_password("abc")

        self.assertIn(
            "Use at least 15 characters.",
            result["recommendations"]
        )


    def test_empty_password(self):

        result = check_password("")

        self.assertEqual(result["length"], 0)

        self.assertEqual(
            result["strength"], "Weak"
        )

    def test_no_uppercase(self):

        result = check_password("hello123")

        self.assertFalse(result["uppercase"])


    def test_no_numbers(self):

        result = check_password("HelloWorld!")

        self.assertFalse(result["numbers"])


    def test_case_insensitive(self):

        result = check_password("PASSWORD123")

        self.assertTrue(result["common"])


if __name__ == "__main__":

    unittest.main()
