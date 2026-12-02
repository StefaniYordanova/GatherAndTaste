from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.http import HttpRequest, Http404
from django.shortcuts import redirect, render, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import DeleteView, DetailView, ListView
from .forms import RecipeCreateForm, RecipeEditForm, RecipeDeleteForm, IngredientCreateFormSet, IngredientEditFormSet, StepCreateFormSet, StepEditFormSet
from .models import Recipe
from .choices import Visibility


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
            with transaction.atomic():
                saved_recipe = form.save(commit=False)

                if not editable:
                    saved_recipe.author = request.user

                saved_recipe.save()

                ingredient_formset.instance = saved_recipe
                ingredient_formset.save()

                step_formset.instance = saved_recipe
                step_formset.save()

            return redirect('common:home')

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
        return redirect('common:home')

    return _handle_recipe_form_with_formsets(
        request=request,
        form_class=RecipeEditForm,
        template_name='recipes/edit-recipe-page.html',
        recipe=recipe,
    )


class RecipeDeleteView(LoginRequiredMixin, DeleteView):
    model = Recipe
    form_class = RecipeDeleteForm
    template_name = 'recipes/delete-recipe-page.html'
    success_url = reverse_lazy('common:home')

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
            return Http404('Recipe not found')

        return recipe


def apply_recipe_search(queryset, query: str | None):
    cleaned_query = (query or "").strip()
    if not cleaned_query:
        return queryset

    return queryset.filter(
        Q(title__icontains=cleaned_query)
        | Q(author__username__icontains=cleaned_query)
        | Q(tag__icontains=cleaned_query)
        | Q(difficulty_level__icontains=cleaned_query)
        | Q(ingredients__name__icontains=cleaned_query)
    ).distinct()


class MyRecipeListView(LoginRequiredMixin, ListView):
    model = Recipe
    template_name = 'recipes/list-recipe-page.html'
    context_object_name = 'recipes'

    VALID_VISIBILITIES = {
        Visibility.PUBLIC.value: Visibility.PUBLIC,
        Visibility.PRIVATE.value: Visibility.PRIVATE,
    }

    def _get_selected_visibility(self) -> str:
        value = (self.request.GET.get('visibility') or 'all').strip().lower()
        return value if value in self.VALID_VISIBILITIES else 'all'

    def _get_search_query(self) -> str:
        return (self.request.GET.get('query') or '').strip()

    def get_queryset(self):
        queryset = (
            Recipe.objects.filter(author=self.request.user)
            .select_related('author')
            .order_by('-created_at', '-id')
        )

        self.selected_visibility = self._get_selected_visibility()
        if self.selected_visibility in self.VALID_VISIBILITIES:
            queryset = queryset.filter(
                visibility=self.VALID_VISIBILITIES[self.selected_visibility]
            )

        self.search_query = self._get_search_query()
        return apply_recipe_search(queryset, self.search_query)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['visibility'] = getattr(
            self, 'selected_visibility', self._get_selected_visibility()
        )
        context['query'] = getattr(
            self, 'search_query', self._get_search_query()
        )
        return context