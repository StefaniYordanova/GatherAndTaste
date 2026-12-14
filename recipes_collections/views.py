from django.http import HttpRequest, HttpResponse, Http404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from recipes.models import Recipe
from .forms import SaveRecipeToCollectionsForm
from django.views.generic import CreateView, ListView, DetailView, DeleteView, UpdateView
from .models import Collection
from django.urls import reverse_lazy
from .forms import CollectionCreateForm, CollectionEditForm, CollectionDeleteForm
from django.contrib import messages
from recipes.choices import Visibility


class SaveRecipeToCollectionView(LoginRequiredMixin, View):
    def post(self, request: HttpRequest, recipe_pk: int) -> HttpResponse:
        recipe = get_object_or_404(
            Recipe,
            pk=recipe_pk
        )

        if recipe.visibility == Visibility.PRIVATE or recipe.author == request.user:
            raise Http404("You cannot interact with this recipe.")

        form = SaveRecipeToCollectionsForm(request.user, request.POST)

        if form.is_valid():
            selected_collections = form.cleaned_data['collections']
            all_user_collections = Collection.objects.filter(owner=request.user)

            for collection in all_user_collections:
                if collection in selected_collections:
                    collection.recipes.add(recipe)
                else:
                    collection.recipes.remove(recipe)

            count = len(selected_collections)
            if count:
                messages.success(
                    request,
                    f'Saved "{recipe.title}" to {count} collection{"s" if count != 1 else ""}.',
                )
            else:
                messages.info(
                    request,
                    f'Removed "{recipe.title}" from all of your collections.',
                )
        else:
            messages.error(request, "Could not update your collections. Please try again.")

        return redirect('recipes:detail', pk=recipe_pk)


class CollectionCreateView(LoginRequiredMixin, CreateView):
    model = Collection
    form_class = CollectionCreateForm
    template_name = 'recipes_collections/add-collection-page.html'
    success_url = reverse_lazy('collections:list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class CollectionEditView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Collection
    form_class = CollectionEditForm
    template_name = 'recipes_collections/edit-collection-page.html'
    success_url = reverse_lazy('collections:list')

    def test_func(self):
        return self.request.user == self.get_object().owner


class CollectionDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Collection
    form_class = CollectionDeleteForm
    template_name = 'recipes_collections/delete-collection-page.html'
    success_url = reverse_lazy('collections:list')

    def test_func(self):
        return self.request.user == self.get_object().owner

    def get_initial(self):
        return self.object.__dict__

    def form_invalid(self, form):
        return super().form_valid(form)


class CollectionsListView(LoginRequiredMixin, ListView):
    model = Collection
    template_name = 'recipes_collections/list-collections-page.html'

    def get_queryset(self):
        return Collection.objects.filter(
            owner=self.request.user,
        ).order_by('-created_at')


class CollectionDetailView(LoginRequiredMixin, DetailView):
    model = Collection
    template_name = 'recipes_collections/detail-collections-page.html'

    def get_queryset(self):
        return Collection.objects.filter(
            owner=self.request.user,
        ).prefetch_related('recipes__author__profile')

