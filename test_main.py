
import unittest
from unittest.mock import patch
from pydantic import ValidationError

from main import PersonProfile, generate_profile


class TestStructuredOutput(unittest.TestCase):

    # Test 1: Check valid JSON data
    def test_valid_json(self):

        data = {
            "name": "Ashwini",
            "age": 20,
            "occupation": "Computer Science Student",
            "skills": ["Python", "Java"]
        }

        profile = PersonProfile.model_validate(data)

        self.assertEqual(profile.name, "Ashwini")
        self.assertEqual(profile.age, 20)

    # Test 2: Reject incorrect age type
    def test_invalid_age_type(self):

        data = {
            "name": "Ashwini",
            "age": "twenty",
            "occupation": "Student",
            "skills": ["Python"]
        }

        with self.assertRaises(ValidationError):
            PersonProfile.model_validate(data)

    # Test 3: Reject missing required field
    def test_missing_field(self):

        data = {
            "name": "Ashwini",
            "age": 20,
            "skills": ["Python"]
        }

        with self.assertRaises(ValidationError):
            PersonProfile.model_validate(data)

    # Test 4: Reject unexpected extra field
    def test_extra_field(self):

        data = {
            "name": "Ashwini",
            "age": 20,
            "occupation": "Student",
            "skills": ["Python"],
            "password": "12345"
        }

        with self.assertRaises(ValidationError):
            PersonProfile.model_validate(data)

    # Test 5: Check retry mechanism
    def test_retry_success(self):

        profile = generate_profile()

        self.assertEqual(profile.name, "Ashwini")
        self.assertEqual(profile.age, 20)

    # Test 6: Check failure after 3 attempts
    @patch(
        "main.mock_model_response",
        return_value='{"name": "Ashwini", "age": "wrong", '
                     '"occupation": "Student", "skills": []}'
    )
    def test_retry_failure(self, mock_response):

        with self.assertRaises(RuntimeError):
            generate_profile()

        self.assertEqual(mock_response.call_count, 3)


# Run all tests
if __name__ == "__main__":
    unittest.main(verbosity=2)
