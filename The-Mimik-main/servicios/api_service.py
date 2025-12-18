import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def get_usuarios():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        return response.json()
    return None


def post_usuario(data: dict):
    response = requests.post(BASE_URL, json=data)
    if response.status_code == 201:
        return response.json()
    return None


def delete_usuario(user_id: int):
    response = requests.delete(f"{BASE_URL}/{user_id}")
    if response.status_code == 200:
        return True
    return False

