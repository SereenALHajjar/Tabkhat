from sqlalchemy import select

from database import Dish

def find_dishes_by_ingredients(user_ingredients, session):
    user_ingredients = set([i.strip() for i in user_ingredients])

    matching_dishes = []

    for dish in session.query(Dish).all():
        dish_ingredients = set([ing.name for ing in dish.ingredients])
        common = user_ingredients & dish_ingredients
        if common:  
            matching_dishes.append((dish, len(common)))

    matching_dishes.sort(key=lambda x: x[1], reverse=True)
    return [dish.name for dish, score in matching_dishes[:5]]  
