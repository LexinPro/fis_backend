import unittest
import requests
from .mock_data import create_fis_mock_data

class TestCreateFisLogin(unittest.TestCase):
    @staticmethod
    def _print(test_name: str, data: dict):
        return
        print(f"\nТест: {test_name}")
        print(f"Данные: {data}")

    @classmethod
    def setUpClass(cls):
        cls.base_url = "http://localhost:8000"
        cls.url = f"{cls.base_url}/fuzzy/create"
        cls.url_register = f"{cls.base_url}/auth/register"
        cls.url_delete_fis = f"{cls.base_url}/fuzzy/delete"
        cls.url_delete_user = f"{cls.base_url}/delete"
        cls.headers = {"Content-Type": "application/json"}
        cls.test_counter = 0
        cls.test_data = create_fis_mock_data
        cls.fis_id = None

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
        body = response.json()["data"]
        cls.user_id = body["user_id"]
        cls.token = body["token"]

    def setUp(self):
        self.test_counter = type(self).test_counter
        type(self).test_counter += 1
    
    def tearDown(self):
        if self.fis_id:
            response = requests.delete(
                f"{self.url_delete_fis}/{self.fis_id}",
                headers={
                    **self.headers,
                    "Authorization": f"Bearer {self.token}"
                }
            )
            if response.status_code != 200:
                print(response.json())
            self.fis_id = None

    @classmethod
    def tearDownClass(cls):
        requests.delete(
            f"{cls.url_delete_user}/{cls.user_id}",
            headers=cls.headers
        )

    def _test_create_fis(self, successful=False):
        test_name, fis_data, expected_code, expected_message = self.test_data[self.test_counter]
        self._print(test_name, fis_data)
        response = requests.post(
            self.url,
            json=fis_data,
            headers={
                **self.headers,
                "Authorization": f"Bearer {self.token}"
            }
        )
        body = response.json()
        if response.status_code != expected_code:
            print(body)
        self.assertEqual(response.status_code, expected_code)
        self.assertEqual(body["message"], expected_message)
        if successful:
            self.assertIn("data", body)
            self.assertIn("fis_id", body["data"])
            self.assertIn("key", body["data"])
            self.assertIn("name", body["data"])
            self.assertIn("second_name", body["data"])
            self.fis_id = body["data"]["fis_id"]

    def test_01_successful_create_fis(self):
        self._test_create_fis(successful=True)

    def test_02_missing_name(self):
        self._test_create_fis(successful=False)
    
    def test_03_missing_second_name(self):
        self._test_create_fis(successful=True)

    def test_04_name_not_string(self):
        self._test_create_fis(successful=False)
    
    def test_05_second_name_not_string(self):
        self._test_create_fis(successful=False)
    
    def test_06_name_incorrect(self):
        self._test_create_fis(successful=False)
    
    def test_07_name_incorrect(self):
        self._test_create_fis(successful=False)


if __name__ == "__main__":
    unittest.main()