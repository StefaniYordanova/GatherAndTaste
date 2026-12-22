from django.urls import path, include
from . import views

app_name = 'follows'


urlpatterns = [
    path('following-list/', views.FollowingListView.as_view(), name='following-list'),
    path('followers-list/', views.FollowersListView.as_view(), name='followers-list'),
    path('<int:pk>/', include([
        path('', views.FollowHandlerView.as_view(), name='follow'),
        path('following-list/', views.FollowingListView.as_view(), name='public-following-list'),
        path('followers-list/', views.FollowersListView.as_view(), name='public-followers-list'),
    ])),
]