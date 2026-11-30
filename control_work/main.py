import requests
import json
from pprint import pprint


def get_name(name):
    return 

print("Загрузка данных началась!")
for page in range(1, 61):
    try:
        params = {"group": 0, "group_limit": 800, "limit": 50, "page": page}
        resp = requests.get('https://catalog.onliner.by/sdapi/catalog.api/search/dram', params)
        data = resp.json()
        for product in data["products"]:
            ID = product["id"]
            FULL_NAME = product["full_name"]
            amount = float(product["prices"]["price_min"]["amount"])
            if FULL_NAME.rfind("DDR") != -1:
                ddr_idx = FULL_NAME.rfind("GB")
                ddr_idx_x2 = FULL_NAME.rfind("2x")
                #if ddr_idx_x2 != -1:
                pprint(f"{ID}: {amount}")
    except Exception as e:
        print("Загрузка данных закончена!")
        break
        
