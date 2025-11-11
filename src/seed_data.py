import json
from database import Dish, Ingredient, session

with open("data.json", "r", encoding="utf-8") as f:
    dish_data = json.load(f)

ingredient_cache = {}

for dish_name, ingredient_names in dish_data.items():
    ingredients = []
    for name in ingredient_names:
        if name not in ingredient_cache:
            ingredient_cache[name] = Ingredient(name=name)
        ingredients.append(ingredient_cache[name])
    session.add(Dish(name=dish_name, ingredients=ingredients))

session.commit()
print("Dishes imported successfully from JSON file!")
