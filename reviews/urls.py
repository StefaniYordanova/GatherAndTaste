from django.urls import path, include
from . import views

app_name = 'reviews'

urlpatterns = [
    path('add/<int:recipe_pk>/', views.ReviewCreateView.as_view(), name='add'),
    path('<int:pk>/', include([
        path('edit/', views.ReviewEditView.as_view(), name='edit'),
        path('delete/', views.ReviewDeleteView.as_view(), name='delete'),
        path('detail/', views.ReviewDetailView.as_view(), name='detail'),
    ]))
]