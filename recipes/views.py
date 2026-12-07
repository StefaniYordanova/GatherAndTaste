from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.http import HttpRequest, Http404, HttpResponse
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import DeleteView, DetailView
from .forms import (RecipeCreateForm, RecipeEditForm, RecipeDeleteForm, IngredientCreateFormSet,
                    IngredientEditFormSet, StepCreateFormSet, StepEditFormSet, RecipeSearchForm)
from .models import Recipe
from .choices import Visibility
from common.views import _apply_search_queryset
from reviews.models import Review
from recipes_collections.models import Collection
from recipes_collections.forms import SaveRecipeToCollectionsForm


def _handle_recipe_form_with_formsets(
        request,
        form_class,
        template_name,
        recipe=None
    ):
    editable = recipe is not None

    form = form_class(
        request.POST or None,
        request.FILES or None,
        instance=recipe,
    )

    ingredient_formset_class = IngredientCreateFormSet if not editable else IngredientEditFormSet
    ingredient_formset = ingredient_formset_class(
        request.POST or None,
        instance=recipe,
        prefix="ingredients",
    )

    step_formset_class = StepCreateFormSet if not editable else StepEditFormSet
    step_formset = step_formset_class(
        request.POST or None,
        request.FILES or None,
        instance=recipe,
        prefix="steps",
    )

    if request.method == 'POST':
        form_valid = form.is_valid()
        ingredients_valid = ingredient_formset.is_valid()
        steps_valid = step_formset.is_valid()

        if form_valid and ingredients_valid and steps_valid:
            # Using transaction.atomic so any errors roll back
            with transaction.atomic():
                saved_recipe = form.save(commit=False)

                if not editable:
                    saved_recipe.author = request.user

                saved_recipe.save()

                ingredient_formset.instance = saved_recipe
                ingredient_formset.save()

                step_formset.instance = saved_recipe
                step_formset.save()

            return redirect('recipes:my-recipes')

    context = {
        "form": form,
        "ingredient_formset": ingredient_formset,
        "step_formset": step_formset,
        "editable": editable,
        "recipe": recipe,
    }

    return render(request, template_name, context=context)


@login_required
def recipe_create_view(request: HttpRequest):
    return _handle_recipe_form_with_formsets(
        request=request,
        form_class=RecipeCreateForm,
        template_name='recipes/add-recipe-page.html',
    )


@login_required
def recipe_edit_view(request: HttpRequest, pk: int):
    recipe = get_object_or_404(Recipe, pk=pk)

    if recipe.author != request.user:
        raise PermissionDenied("You cannot edit this recipe")

    return _handle_recipe_form_with_formsets(
        request=request,
        form_class=RecipeEditForm,
        template_name='recipes/edit-recipe-page.html',
        recipe=recipe,
    )


class RecipeDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Recipe
    form_class = RecipeDeleteForm
    template_name = 'recipes/delete-recipe-page.html'
    success_url = reverse_lazy('common:home')

    def test_func(self):
        return self.request.user == self.get_object().author

    def get_initial(self):
        return self.object.__dict__

    def form_invalid(self, form):
        return super().form_valid(form)


class RecipeDetailView(LoginRequiredMixin, DetailView):
    model = Recipe
    template_name = 'recipes/detail-recipe-page.html'

    def get_object(self, queryset = None):
        recipe = super().get_object(queryset)

        if recipe.visibility == Visibility.PRIVATE and recipe.author != self.request.user:
            raise Http404('Recipe not found')

        return recipe

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        reviews = Review.objects.filter(
            recipe=self.object,
        ).select_related('author__profile').order_by('created_at')

        own_review = None
        if self.request.user.is_authenticated:
            own_review = next((r for r in reviews if r.author == self.request.user), None)

            if self.request.user != self.object.author:
                user_collections = Collection.objects.filter(owner=self.request.user)
                saved_collections = user_collections.filter(recipes=self.object)

                context["save_to_collections_form"] = SaveRecipeToCollectionsForm(
                    user=self.request.user,
                    initial={"collections": saved_collections},
                )
                context["is_saved"] = saved_collections.exists()
                context["user_collections"] = user_collections

        context['reviews'] = reviews
        context['own_review'] = own_review
        return context


@login_required
def my_recipes_view(request: HttpRequest) -> HttpResponse:
    recipes = (
        Recipe.objects.filter(author=request.user)
        .select_related("author")
        .order_by("-created_at", "id")
    )

    search_form = RecipeSearchForm(request.GET or None)
    selected_visibility = "all"

    if request.GET and search_form.is_valid():
        visibility = (search_form.cleaned_data.get("visibility") or "all").strip().lower()
        if visibility in ("public", "private"):
            selected_visibility = visibility
            recipes = recipes.filter(
                visibility__iexact=selected_visibility,
            )

        query = search_form.cleaned_data.get("queryset")
        if query:
            recipes = _apply_search_queryset(recipes, query)

    context = {
        "recipes": recipes,
        "search_form": search_form,
        "visibility": selected_visibility,
    }
    return render(request, "recipes/list-recipe-page.html", context)
