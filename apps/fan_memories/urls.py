from django.urls import path
from . import views

app_name = 'fan_memories'

urlpatterns = [
    path('', views.memory_list, name='memory_list'),
    path('add/', views.add_memory, name='add_memory'),
    path('<int:pk>/', views.memory_detail, name='memory_detail'),
    path('<int:pk>/edit/', views.edit_memory, name='edit_memory'),
    path('<int:pk>/delete/', views.delete_memory, name='delete_memory'),
    path('<int:pk>/like/', views.like_memory, name='like_memory'),
    path('<int:pk>/comment/', views.add_comment, name='add_comment'),
  
]