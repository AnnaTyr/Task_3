import random
import string

from faker import Faker


# метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string


# генерируем логин, пароль и имя пользователя
def generate_random_credentials():
    fake = Faker()
    email = fake.email()
    password = generate_random_string(20)
    name = generate_random_string(20)
    return email, password, name