from django.urls import path
from . import views


urlpatterns = [
    path('overall-stats/', views.OverallStatisticsAPIView.as_view(), name='overall-stats'),
    path('personal-stats/', views.PersonalStatisticsAPIView.as_view(), name='personal-stats'),
]