from django.db import models
from django.conf import settings
from recipes.models import Recipe
from common.mixins import CreationTimestampMixin


class Collection(CreationTimestampMixin):
    name = models.CharField(
        max_length=50,
    )
    owner = models.ForeignKey(
        to=settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='collections',
    )
    recipes = models.ManyToManyField(
        to=Recipe,
        related_name='collections',
        blank=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["name", "owner"],
                name="unique_collection_name_per_owner",
            )
        ]

    def __str__(self):
        return f"{self.name} - {self.owner.username}"

