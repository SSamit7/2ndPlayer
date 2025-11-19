from django.urls import path
from . import views

app_name = 'player_profile'

urlpatterns = [
    path('', views.profile_detail, name='profile_detail'),
    path('timeline/', views.timeline_view, name='timeline'),
    path('quotes/', views.quotes_view, name='quotes'),
]