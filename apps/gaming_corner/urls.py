from django.urls import path
from . import views

app_name = 'gaming_corner'

urlpatterns = [
    path('', views.quiz_home, name='quiz_home'),
    path('quiz/<int:pk>/', views.quiz_detail, name='quiz_detail'),
    path('quiz/<int:pk>/results/', views.quiz_results, name='quiz_results'),
    path('leaderboard/', views.leaderboard_view, name='leaderboard'),
]