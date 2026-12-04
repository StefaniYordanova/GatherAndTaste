from django.urls import path
from . import views

app_name = 'reviews'

urlpatterns = [
    path('add/<int:recipe_pk>/', views.ReviewCreateView.as_view(), name='add'),

]