import requests
from config.config import Config


class APIClient:
    def __init__(self):
        self.config = Config()
        self.base_url = self.config.BASE_URL
        self.session = requests.Session()

    def login(self):
        """API login to get session"""
        payload = {
            "username": self.config.USERNAME,
            "password": self.config.PASSWORD
        }
        response = self.session.post(
            f"{self.base_url}/auth/validate",
            data=payload
        )
        return response.status_code == 200

    def delete_employee(self, emp_id: str):
        """Delete employee via API"""
        response = self.session.delete(
            f"{self.base_url}/api/v2/pim/employees",
            json={"ids": [emp_id]}
        )
        return response.status_code == 200
