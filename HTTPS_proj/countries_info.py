import requests

country = input("Enter your country name : ")

response  = requests.get(f"https://restcountries.com/v3.1/name/{country}")

def return_capitals(list):

    if len(list) > 1:
        print("your country's capitals are : ")
        for i, h in enumerate(list):
            print(f"{i+1} - {h}")

    else:
        print("your country's capital is " + list[0])

if response.status_code == 200:
    data = response.json()
    print("your country's name", data[0]["name"]["common"])
    print("your country's currency", data[0]["currencies"])
    return_capitals(data[0]["capital"])
else :
    print("not found")