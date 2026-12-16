import requests
import string
import pandas as pd

all_meals = []

for letter in string.ascii_lowercase:
    url = f"https://www.themealdb.com/api/json/v1/1/search.php?f={letter}"
    response = requests.get(url)
    data = response.json()

    if data["meals"] is not None:
        all_meals.extend(data["meals"])

meal_ingredients = []

for meal in all_meals:
    for i in range(1,21):
        ingredient = meal.get(f"strIngredient{i}")
        measure = meal.get(f"strMeasure{i}")
        
        if not ingredient:
            continue
        
        ingredient = ingredient.strip().title()

        if not ingredient:
            continue

        row = {
            "meal_id": meal["idMeal"],
            "ingredient": ingredient,
            "measure": measure
        }
        meal_ingredients.append(row)

df_meal_ingredients = pd.DataFrame(meal_ingredients)
df_meal_ingredients.to_csv("data/meal_ingredients.csv", index=False)

meals = []

for meal in all_meals:
    row = {
        "meal_id": meal["idMeal"],
        "meal_name": meal["strMeal"].strip(),
        "category": meal["strCategory"],
        "area": meal["strArea"],
        "instructions": meal["strInstructions"],
        "thumbnail": meal["strMealThumb"]
    }
    meals.append(row)

df_meals = pd.DataFrame(meals)
df_meals.to_csv("data/meals.csv", index=False)

# Datakvalitet: category och area kontrollerade – inga dubbletter (2026-12-16)
df_categories = df_meals[["category"]].drop_duplicates()
df_categories.to_csv("data/categories.csv", index=False)

df_area = df_meals[["area"]].drop_duplicates()
df_area.to_csv("data/areas.csv", index=False)

df_ingredients = df_meal_ingredients[["ingredient"]].drop_duplicates()
df_ingredients.to_csv("data/ingredients.csv", index=False)
