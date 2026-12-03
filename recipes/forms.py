from django import forms
from django.forms.models import inlineformset_factory
from .models import Recipe, RecipeIngredient, RecipeStep
from GatherAndTaste.mixins import DisabledFieldsFormMixin
from common.forms import SearchForm
from .choices import Visibility


class RecipeSearchForm(SearchForm):
    VISIBILITY_CHOICES = [
        ("all", "All"),
        *Visibility.choices,
    ]

    visibility = forms.ChoiceField(
        choices=VISIBILITY_CHOICES,
        required=False,
        initial="all",
    )


class RecipeBaseForm(forms.ModelForm):
    class Meta:
        model = Recipe
        exclude = ['author', 'slug', 'created_at', 'updated_at']

        widgets = {
            "title": forms.TextInput(attrs={
                "placeholder": "Enter the title of your recipe here.",
                "autofocus": True,
            }),
            "servings": forms.NumberInput(attrs={
                "placeholder": "Enter the number of servings."
            }),
            "prep_time_minutes": forms.NumberInput(attrs={
                "placeholder": "Preparation time (in minutes)."
            }),
            "cook_time_minutes": forms.NumberInput(attrs={
                "placeholder": "Cooking time (in minutes)."
            }),
        }


class RecipeCreateForm(RecipeBaseForm):
    pass


class RecipeEditForm(RecipeBaseForm):
    pass


class RecipeDeleteForm(DisabledFieldsFormMixin, RecipeBaseForm):
    pass


# Create Formsets for ingredients and steps - they have one initial empty form (extra=1):
IngredientCreateFormSet = inlineformset_factory(
    parent_model=Recipe,
    model=RecipeIngredient,
    fields=["quantity", "unit", "name"],
    extra=1,
    can_delete=True,
)
StepCreateFormSet = inlineformset_factory(
    parent_model=Recipe,
    model=RecipeStep,
    fields=["order", "description", "image"],
    extra=1,
    can_delete=True,
)


# Edit Formsets - they have no initial empty form (extra=0):
IngredientEditFormSet = inlineformset_factory(
    parent_model=Recipe,
    model=RecipeIngredient,
    fields=["quantity", "unit", "name"],
    extra=0,
    can_delete=True,
)

StepEditFormSet = inlineformset_factory(
    parent_model=Recipe,
    model=RecipeStep,
    fields=["order", "description", "image"],
    extra=0,
    can_delete=True,
)
