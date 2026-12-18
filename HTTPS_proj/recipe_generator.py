import requests

food = input('Enter your dish name :')
def get_recipe(food):
    response = requests.get(f"https://api.api-ninjas.com/v2/recipe?title={food}", headers={"X-Api-Key":"cuBFZGsQtAkjRh6zccU4eg==GSGTf2gsK89Lmqa1"})

    data = response.json()

    return data
"""
print(f"For {data[0]["title"]} we need: ")

for i in data[0]["ingredients"]:
    print(i)

print(data[0]["instructions"])"""