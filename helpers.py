import random
from data import DATA

def select_random_first_name():
    first_name = random.choice(DATA.DATA_ORDER1['first_names'])
    return first_name

def select_random_last_name():
    last_name = random.choice(DATA.DATA_ORDER1['last_names'])
    return last_name

def select_random_adress():
    adress = random.choice(DATA.DATA_ORDER1['adresses'])
    return adress

def select_random_number():
    number = f"8{random.randint(1111111111, 9999999999)}"
    return number

def select_random_comment_name():
    comment = random.choice(DATA.DATA_ORDER2['comments'])
    return comment