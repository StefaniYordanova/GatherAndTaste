from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Collection


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_default_favorites_collection(sender, instance, created, **kwargs):
    if created:
        Collection.objects.create(
            name='Favourites',
            owner=instance,
        )
