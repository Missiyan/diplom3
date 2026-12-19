import random
import string

def generate_email():
    return f"test_{''.join(random.choices(string.ascii_lowercase, k=8))}@yandex.ru"