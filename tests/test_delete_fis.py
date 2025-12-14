import unittest
import requests
from .mock_data import delete_fis_mock_data

class TestDeleteFisLogin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base_url = "http://localhost:8000"
        cls.url = f"{cls.base_url}/fuzzy/delete"
        cls.url_register = f"{cls.base_url}/auth/register"
        cls.url_create_fis = f"{cls.base_url}/fuzzy/create"
        cls.url_delete_user = f"{cls.base_url}/delete"
        cls.headers = {"Content-Type": "application/json"}

        cls.user_data = [
            {
                "email": "test1@gmail.com",
                "password": "1234567890",
                "username": "test1"
            },
            {
                "email": "test2@gmail.com",
                "password": "0987654321",
                "username": "test2"
            }
        ]
        cls.user_responses = list()
        for user in cls.user_data:
            response = requests.post(
                cls.url_register,
                json=user,
                headers=cls.headers
            )
            body = response.json()
            if response.status_code == 201:
                cls.user_responses.append(body["data"])
            else:
                print(body)

        cls.fis_data = {
            "name": "Test_config",
            "second_name": "Тестовая конфигурация"
        }
        
        cls.test_counter = 0      
        cls.test_data = delete_fis_mock_data
        cls.flag = True
        cls.fis_id = None

    def setUp(self):
        if type(self).flag:
            self.test_counter = type(self).test_counter
            response = requests.post(
                self.url_create_fis,
                json=self.fis_data,
                headers= {
                    **self.headers,
                    "Authorization": f"Bearer {self.user_responses[0]['token']}"
                }
            )
            body = response.json()
            if response.status_code == 201:
                type(self).fis_id = body["data"]["fis_id"]
            else:
                print(body)
            type(self).flag = False
        self.test_counter = type(self).test_counter
        type(self).test_counter += 1

    @classmethod
    def tearDownClass(cls):
        if not cls.flag:
            requests.delete(
                f"{cls.url}/{cls.fis_id}",
                headers= {
                    **cls.headers,
                    "Authorization": f"Bearer {cls.user_responses[0]['token']}"
                }
            )
        for user in cls.user_responses:
            requests.delete(
                f"{cls.url_delete_user}/{user["user_id"]}",
                headers=cls.headers
            )

    def _delete_fis(self, fis_id, i=0):
        response = requests.delete(
            f"{self.url}/{fis_id}",
            headers={
                **self.headers,
                "Authorization": f"Bearer {self.user_responses[i]["token"]}"
            }
        )
        return response

    def test_01_successful_create_fis(self):
        _, expected_code, expected_message = self.test_data[self.test_counter]
        response = self._delete_fis(type(self).fis_id)
        body = response.json()
        if response.status_code == expected_code:
            type(self).flag = True
        else:
            print(body)
        self.assertEqual(response.status_code, expected_code)
        self.assertEqual(response.json()["message"], expected_message)

    def test_02_fis_not_found(self):
        _, expected_code, expected_message = self.test_data[self.test_counter]
        response = self._delete_fis("6910f4f185e466772876ffdb")
        body = response.json()
        if response.status_code != expected_code:
            print(body)
        self.assertEqual(response.status_code, expected_code)
        self.assertEqual(response.json()["message"], expected_message)
    
    def test_03_user_not_have_fis(self):
        _, expected_code, expected_message = self.test_data[self.test_counter]
        response = self._delete_fis(type(self).fis_id, 1)
        body = response.json()
        if response.status_code != expected_code:
            print(body)
        self.assertEqual(response.status_code, expected_code)
        self.assertEqual(response.json()["message"], expected_message)
        


if __name__ == "__main__":
    unittest.main()