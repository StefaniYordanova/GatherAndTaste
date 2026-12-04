from decimal import Decimal
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from recipes.models import Recipe


class Review(models.Model):
    recipe = models.ForeignKey(
        to=Recipe,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    author = models.ForeignKey(
        to=settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[
            MinValueValidator(Decimal("0.00")),
            MaxValueValidator(Decimal("5.00")),
        ],
        default=Decimal("5.00"),
    )
    comment = models.TextField(
        null=True,
        blank=True,
    )
    created_at = models.DateField(
        auto_now_add=True,
    )
    updated_at = models.DateField(
        auto_now=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['recipe', 'author'],
                name='one_review_per_user_for_recipe',
            )
        ]

    def clean(self):
        super().clean()

        if self.recipe_id and self.author_id:
            if self.recipe.author_id == self.author_id:
                raise ValidationError(
                    "You cannot review your own recipe",
                )

    def __str__(self) -> str:
        return f"{self.recipe.title} by {self.recipe.author} - {self.rating}"
