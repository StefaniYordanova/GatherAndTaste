from django.views.generic import CreateView, UpdateView, DeleteView
from .models import Review
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from .forms import ReviewCreateForm, ReviewEditForm, ReviewDeleteForm
from recipes.models import Recipe
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewCreateForm
    template_name = 'reviews/add-review-page.html'
    success_url = reverse_lazy('common:home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        form.instance.recipe = get_object_or_404(
            Recipe,
            pk=self.kwargs['recipe_pk'],
        )

        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['recipe'] = get_object_or_404(
            Recipe,
            pk=self.kwargs['recipe_pk'],
        )

        return context


class ReviewEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    form_class = ReviewEditForm
    template_name = 'reviews/edit-review-page.html'
    success_url = reverse_lazy('common:home')

    def test_func(self):
        return self.request.user == self.get_object().author


class ReviewDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Review
    form_class = ReviewDeleteForm
    template_name = 'reviews/delete-review-page.html'
    success_url = reverse_lazy('common:home')

    def test_func(self):
        return self.request.user == self.get_object().author

    def get_initial(self):
        return self.object.__dict__

    def form_invalid(self, form):
        return super().form_valid(form)
