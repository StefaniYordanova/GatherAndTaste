from django.urls import path, include
from . import views

app_name = 'collections'

urlpatterns = [
    path('save/<int:recipe_pk>/', views.SaveRecipeToCollectionView.as_view(), name='save-recipe'),
    path('add/', views.CollectionCreateView.as_view(), name='add'),
    path('list/', views.CollectionsListView.as_view(), name='list'),
    path('<int:pk>/', include([
        path('edit/', views.CollectionEditView.as_view(), name='edit'),
        path('delete/', views.CollectionDeleteView.as_view(), name='delete'),
        path('detail/', views.CollectionDetailView.as_view(), name='detail'),
    ])),

]