import unittest
import requests

from .mock_data import login_mock_data


class TestAuthLogin(unittest.TestCase):
    @staticmethod
    def _print(test_name: str, data: dict):
        return
        print(f"\nТест: {test_name}")
        print(f"Данные: {data}")

    @classmethod
    def setUpClass(cls):
        cls.base_url = "http://localhost:8000"
        cls.url = f"{cls.base_url}/auth/login"
        cls.url_register = f"{cls.base_url}/auth/register"
        cls.url_delete = f"{cls.base_url}/delete"
        cls.headers = {"Content-Type": "application/json"}
        cls.test_counter = 0
        cls.test_data = login_mock_data

        cls.user_data = {
            "email": "test1@gmail.com",
            "password": "1234567890",
            "username": "test"
        }
        response = requests.post(
            cls.url_register,
            json=cls.user_data,
            headers=cls.headers
        )
        cls.user_id = response.json()["data"]["user_id"]

    def setUp(self):
        self.test_counter = type(self).test_counter
        type(self).test_counter += 1

    @classmethod
    def tearDownClass(cls):
        requests.delete(
            f"{cls.url_delete}/{cls.user_id}",
            headers=cls.headers
        )

    def _test_login(self, successful=False):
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
        if successful:
            self.assertIn("data", body)
            self.assertIn("token", body["data"])
            self.assertIn("user_id", body["data"])
            self.assertIn("email", body["data"])
            self.assertIn("username", body["data"])
            self.assertIn("fis_ids", body["data"])

    def test_01_successful_login(self):
        self._test_login(successful=True)

    def test_02_wrong_password(self):
        self._test_login(successful=False)

    def test_03_email_not_exists(self):
        self._test_login(successful=False)
    
    def test_04_email_is_missing(self):
        self._test_login(successful=False)

    def test_05_password_is_missing(self):
        self._test_login(successful=False)



if __name__ == "__main__":
    unittest.main()