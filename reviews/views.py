from django.views.generic import CreateView
from .models import Review
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from .forms import ReviewCreateForm, ReviewEditForm, ReviewDeleteForm
from recipes.models import Recipe


class ReviewCreateView(CreateView):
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
