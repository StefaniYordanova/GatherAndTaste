from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from .forms import SearchForm
from recipes.models import Recipe
from recipes.choices import Visibility
from django.db.models import Q

def home(request: HttpRequest) -> HttpResponse:
    recipes = Recipe.objects.filter(
        visibility=Visibility.PUBLIC,
    ).order_by('-created_at')
    search_form = SearchForm(request.GET or None)

    if request.GET and search_form.is_valid():
        query = search_form.cleaned_data['query']
        recipes = recipes.filter(
            Q(title__icontains=query) |
            Q(author__username__icontains=query) |
            Q(author__first_name__icontains=query) |
            Q(author__last_name__icontains=query) |
            Q(tag__icontains=query) |
            Q(difficulty_level__icontains=query)
        ).order_by('-created_at')

    context = {
        'recipes': recipes,
        'search_form': search_form,
    }

    return render(request, 'common/home-page.html', context)
