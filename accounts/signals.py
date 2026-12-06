from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import Profile
from django.contrib.auth.models import Group


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def assign_user_group(sender, instance, created, **kwargs):
    moderators = Group.objects.filter(name="Moderators").first()
    creators = Group.objects.filter(name="Verified Creators").first()

    if instance.is_staff and moderators:
        instance.groups.add(moderators)
    elif created and creators and not instance.groups.exists():
        instance.groups.add(creators)
