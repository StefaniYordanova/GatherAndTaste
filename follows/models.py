from django.db import models
from django.conf import settings
from common.mixins import CreationTimestampMixin
from django.db.models import F, Q


class Follow(CreationTimestampMixin):
    follower = models.ForeignKey(   # The authenticated user who starts following another user (clicks the 'Follow' button)
        to=settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='following_relations',
    )
    following = models.ForeignKey(  # The user who is being followed
        to=settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='follower_relations',
    )

    class Meta:
        constraints = [
            # Ensures a user can follow another specific user only once:
            models.UniqueConstraint(
                fields=['follower', 'following'],
                name='unique_relationship_between_followers',
            ),
            # Checks and restricts users to follow themselves:
            models.CheckConstraint(
                condition=~Q(follower=F('following')),
                name='users_cannot_follow_themselves',
            )
        ]

