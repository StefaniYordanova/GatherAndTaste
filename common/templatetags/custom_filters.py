from django import template
from recipes.models import Recipe
from django.db.models import Avg


register = template.Library()


@register.filter()
def avg_rating(obj: Recipe):
    """Calculates the average rating of a recipe"""
    recipe_rating = obj.reviews.aggregate(
        avg=Avg('rating'),
    )['avg']

    if recipe_rating is None:
        return None

    return f"{recipe_rating:.2f}"
