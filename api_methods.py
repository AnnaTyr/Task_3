import random

import requests
from requests import HTTPError

from helpers import generate_random_credentials
from urls import URL_CREATE_USER, URL_USER, URL_CREATE_ORDER, URL_INGREDIENTS, URL_LOGIN_API


def retry_if_failed(function):
    def inner(*args, **kwargs):
        try:
            email, password, access_token = function(*args, **kwargs)
        except HTTPError as e:
            if "Не удалось создать пользователя" in str(e):
                email, password, name = generate_random_credentials()
                email, password, access_token = function(email, password, name)
        return email, password, access_token
    return inner

@retry_if_failed
def create_user(email, password, name):
    payload = {
        'email': email,
        'password': password,
        'name': name
    }
    response = requests.post(URL_CREATE_USER, data=payload)
    try:
        response.raise_for_status()
        access_token = response.json()['accessToken']
        return email, password, access_token
    except HTTPError:
        raise HTTPError("Не удалось создать пользователя")

def login_user(email, password):
    return requests.post(
        url=URL_LOGIN_API,
        data={
            "email": email,
            "password": password
        })

def delete_user(email, password, access_token):
    payload = {
        'email': email,
        'password': password
    }
    response = requests.delete(f'{URL_USER}', data=payload, headers={'Authorization': access_token})
    if response.status_code != 202:
        raise Exception('Пользователь не был удален')


def create_order(access_token):
    ingredient_ids, _ = get_ingredient_ids_and_names()
    payload = {
        "ingredients": random.choice(ingredient_ids)
    }
    response = requests.post(f'{URL_CREATE_ORDER}', data=payload, headers={'Authorization': access_token})
    if response.status_code == 200:
        return response.json()['order']['number'], response.json()['order']['_id']


def get_ingredient_ids_and_names():
    response = requests.get(f'{URL_INGREDIENTS}')
    if response.status_code == 200:
        ids = []
        names = []
        for i in range(len(response.json()['data'])):
            ids.append(response.json()['data'][i]['_id'])
            names.append(response.json()['data'][i]['name'])
        return ids, names
