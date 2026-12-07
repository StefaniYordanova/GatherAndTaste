from celery import shared_task
from django.db.models import Avg
from accounts.models import CustomUser
from recipes.choices import Visibility

# Background Celery task that aggregates a user's activity metrics without blocking the main request thread.
@shared_task
def calculate_user_statistics(user_id):
    user = CustomUser.objects.get(pk=user_id)

    public_recipes = user.recipes.filter(
        visibility=Visibility.PUBLIC,
    )
    average_rating = public_recipes.aggregate(
        avg_rating=Avg('reviews__rating'),
    )['avg_rating'] or 0

    user_statistics = {
        'username': user.username,
        'created_recipes': public_recipes.count(),
        'made_reviews': user.reviews.count(),
        'average_rating_user_recipes': average_rating,
    }

    return user_statistics
