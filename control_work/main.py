import requests
import json
from pprint import pprint


def get_name(name):
    idx = 0
    if name.rfind("DDR5") != -1:
        idx = 5
    elif name.rfind("DDR4") != -1:
        idx = 4
    elif name.rfind("DDR3") != -1:
        idx = 3
    return idx

def get_value(name):
    value = 0
    if name.rfind("2x16") != -1:
        value = 32
    elif name.rfind("2x8") != -1:
        value = 16
    elif name.rfind("2x4") != -1:
        value = 8
    elif name.rfind("2x32") != -1:
        value = 64
    elif name.rfind("32") != -1:
        value = 32
    elif name.rfind("64") != -1:
        value = 64
    elif name.rfind("16") != -1:
        value = 16
    elif name.rfind("8") != -1:
        value = 8
    elif name.rfind("4") != -1:
        value = 4
    elif name.rfind("128") != -1:
        value = 128
    return value

max3 = 1e9
max4 = 1e9
max5 = 1e9

id3 = -1
id4 = -1
id5 = -1

def set_max_and_id(idx, value, amount, ID):
    global max5, id5, max4, id4, max3, id3
    if value != 0:
        if idx == 5:
            if max5 > 1000.0 / value * amount:
                id5 = ID
                max5 = 1000.0 / value * amount
        elif idx == 4:
            if max4 > 1000.0 / value * amount:
                id4 = ID
                max4 = 1000.0 / value * amount
        elif idx == 3:
            if max3 > 1000.0 / value * amount:
                id3 = ID
                max3 = 1000.0 / value * amount
    return True
    
print("Загрузка данных началась!")
for page in range(1, 1000):
    try:
        params = {"group": 0, "group_limit": 800, "limit": 50, "page": page}
        resp = requests.get('https://catalog.onliner.by/sdapi/catalog.api/search/dram', params)
        data = resp.json()
        for product in data["products"]:
            ID = product["id"]
            FULL_NAME = product["full_name"]
            amount = float(product["prices"]["price_min"]["amount"])
            value = float(get_value(FULL_NAME))
            name = int(get_name(FULL_NAME))
            pprint(f"{ID}: {amount} : {value} : {name}")
            set_max_and_id(name, value, amount, ID)
    except Exception as e:
        print("Загрузка данных закончена!")
        break
    
print(f"ДДР5: {id5} : {max5} BYN")
print(f"ДДР4: {id4} : {max4} BYN")
print(f"ДДР3: {id3} : {max3} BYN")
