from django.urls import path
from . import views

app_name = 'follows'


urlpatterns = [
    path('<int:pk>/', views.FollowHandlerView.as_view(), name='follow'),
    path('following-list/', views.FollowingList.as_view(), name='following-list'),
    path('followers-list/', views.FollowersList.as_view(), name='followers-list'),
]