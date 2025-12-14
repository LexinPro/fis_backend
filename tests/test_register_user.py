import unittest
import requests
from .mock_data import register_mock_data

class TestAuthRegistration(unittest.TestCase):
    @staticmethod
    def _print(test_name: str, data: dict):
        return
        print(f"\nТест: {test_name}")
        print(f"Данные: {data}")

    @classmethod
    def setUpClass(cls):
        cls.base_url = "http://localhost:8000"
        cls.url = f"{cls.base_url}/auth/register"
        cls.url_delete = f"{cls.base_url}/delete"
        cls.headers = {"Content-Type": "application/json"}
        cls.test_counter = 0
        cls.test_data = register_mock_data

    def setUp(self):
        self.user_id = None
        self.test_counter = type(self).test_counter
        type(self).test_counter += 1

    def tearDown(self):
        if self.user_id is not None:
            requests.delete(
                f"{self.url_delete}/{self.user_id}",
                headers=self.headers
            )

    def _test_registration(self, should_create_user=False):
        test_name, user_data, expected_code, expected_message = self.test_data[self.test_counter]
        self._print(test_name, user_data)
        response = requests.post(
            self.url,
            json=user_data,
            headers=self.headers
        )
        body = response.json()
        self.assertEqual(response.status_code, expected_code)
        self.assertEqual(body["message"], expected_message)
        if should_create_user:
            self.assertIn("data", body)
            self.assertIn("user_id", body["data"])
            self.assertIn("token", body["data"])
            self.user_id = body["data"]["user_id"]

    def test_01_successful_registration(self):
        self._test_registration(should_create_user=True)
    
    def test_02_duplicate_email(self):
        test_name, user_data, expected_code, expected_message = self.test_data[0]
        response = requests.post(self.url, json=user_data, headers=self.headers)
        self.user_id = response.json()["data"]["user_id"]
        self._test_registration(should_create_user=False)

    def test_03_invalid_email(self):
        self._test_registration(should_create_user=False)

    def test_04_email_not_string(self):
        self._test_registration(should_create_user=False)

    def test_05_empty_email(self):
        self._test_registration(should_create_user=False)

    def test_06_missing_email(self):
        self._test_registration(should_create_user=False)
    
    def test_07_multilingual_password(self):
        self._test_registration(should_create_user=True)

    def test_08_short_password(self):
        self._test_registration(should_create_user=False)
    
    def test_09_long_password(self):
        self._test_registration(should_create_user=False)
    
    def test_10_missing_password(self):
        self._test_registration(should_create_user=False)
    
    def test_11_password_not_string(self):
        self._test_registration(should_create_user=False)

    def test_12_multilingual_username(self):
        self._test_registration(should_create_user=True)
    
    def test_13_username_not_string(self):
        self._test_registration(should_create_user=False)

    def test_14_short_username(self):
        self._test_registration(should_create_user=False)
    
    def test_15_long_username(self):
        self._test_registration(should_create_user=False)

    def test_16_missing_username(self):
        self._test_registration(should_create_user=False)


if __name__ == "__main__":
    unittest.main()