import requests
import string

all_meals = []

for letter in string.ascii_lowercase:
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?f={letter}"
    response = requests.get(url)
    data = response.json()

    if data["meals"] is not None:
        all_meals.extend(data["meals"])

print(len(all_meals))
