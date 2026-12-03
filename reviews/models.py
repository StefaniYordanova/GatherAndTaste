from decimal import Decimal
from django.db import models
from GatherAndTaste.settings import AUTH_USER_MODEL
from django.core.validators import MinValueValidator, MaxValueValidator


class Review(models.Model):
    recipe = models.ForeignKey(
        to='recipes.Recipe',
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    author = models.ForeignKey(
        to=AUTH_USER_MODEL,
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

