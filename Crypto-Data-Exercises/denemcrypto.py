import requests
from main import user_input


def get_crypto_data():
    response=requests.get("https://raw.githubusercontent.com/atilsamancioglu/K21-JSONDataSet/master/crypto.json")
    if response.status_code==200:
        return response.json()


my_variable=get_crypto_data()
user_input=input("Enter your currency")
for x in my_variable:
    if x["currency"]==user_input:
        print(x["price"])
        break
