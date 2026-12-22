import requests

BASE_URL = "https://stellarburgers.education-services.ru/api"


def create_user_api(email, password, name):
    response = requests.post(
        f"{BASE_URL}/auth/register",
        json={"email": email, "password": password, "name": name},
    )
    response.raise_for_status()
    return response

def login_user_api(email, password):
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password},
    )
    response.raise_for_status()
    return response.json()

def delete_user_api(email, password):
    login = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": email, "password": password},
    )
    if login.status_code == 200:
        token = login.json()["accessToken"]
        requests.delete(
            f"{BASE_URL}/auth/user",
            headers={"Authorization": token},
        )