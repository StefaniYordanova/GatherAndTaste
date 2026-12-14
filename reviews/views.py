from django.views.generic import CreateView, UpdateView, DeleteView, DetailView
from .models import Review
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy, reverse
from .forms import ReviewCreateForm, ReviewEditForm, ReviewDeleteForm
from recipes.models import Recipe
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin, PermissionRequiredMixin
from recipes.choices import Visibility
from django.http import Http404


class ReviewCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Review
    form_class = ReviewCreateForm
    template_name = 'reviews/add-review-page.html'

    def _get_recipe(self):
        if not hasattr(self, 'recipe'):
            self.recipe = get_object_or_404(
                Recipe,
                pk=self.kwargs['recipe_pk'],
            )

            if self.recipe.visibility == Visibility.PRIVATE or self.recipe.author == self.request.user:
                raise Http404("You cannot write a review for this recipe.")

        return self.recipe

    def test_func(self):
        recipe = self._get_recipe()
        return recipe.author != self.request.user

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.recipe = self._get_recipe()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('recipes:detail', kwargs={'pk': self._get_recipe().pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recipe'] = self._get_recipe()
        return context


class ReviewEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    form_class = ReviewEditForm
    template_name = 'reviews/edit-review-page.html'
    success_url = reverse_lazy('common:home')

    def test_func(self):
        return self.request.user == self.get_object().author


class ReviewDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'reviews.delete_review'
    model = Review
    form_class = ReviewDeleteForm
    template_name = 'reviews/delete-review-page.html'
    success_url = reverse_lazy('common:home')

    def get_initial(self):
        return self.object.__dict__

    def form_invalid(self, form):
        return super().form_valid(form)


class ReviewDetailView(DetailView):
    model = Review
    template_name = 'reviews/detail-review-page.html'
