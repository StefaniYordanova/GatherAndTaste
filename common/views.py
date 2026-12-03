from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from .forms import SearchForm
from recipes.models import Recipe
from recipes.choices import Visibility
from django.db.models import Q, QuerySet


def _apply_search_queryset(queryset: QuerySet, query: str) -> QuerySet:
    query = query.strip()
    if not query:
        return queryset

    return queryset.filter(
        Q(title__icontains=query) |
        Q(author__username__icontains=query) |
        Q(tag__icontains=query) |
        Q(difficulty_level__icontains=query)
    ).order_by('-created_at')


def home(request: HttpRequest) -> HttpResponse:
    recipes = Recipe.objects.filter(
        visibility=Visibility.PUBLIC,
    ).select_related('author__profile').order_by('-created_at')

    if request.user.is_authenticated:
        recipes = recipes.exclude(
            author=request.user,
        )

    search_form = SearchForm(request.GET or None)

    if request.GET and search_form.is_valid():
        query = search_form.cleaned_data['queryset']
        recipes = _apply_search_queryset(recipes, query)

    context = {
        'recipes': recipes,
        'search_form': search_form,
    }

    return render(request, 'common/home-page.html', context)
