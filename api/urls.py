from django.urls import path, include
from . import views


urlpatterns = [
    path('stats/', include([
        path('overview/', views.OverallStatisticsAPIView.as_view(), name='overall-stats'),
        path('user/', views.UserStatisticsAPIView.as_view(), name='user-stats'),
        path('tasks/<int:task_id>/', views.UserStatisticsTaskStatusAPIView.as_view(), name='taks-status'),
        path('me/', views.PersonalStatisticsAPIView.as_view(), name='personal-stats'),
    ])),
]