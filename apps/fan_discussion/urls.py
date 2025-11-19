from django.urls import path
from . import views

app_name = 'fan_discussion'

urlpatterns = [
    path('', views.comment_list, name='comment_list'),
    path('reply/<int:comment_id>/', views.add_reply, name='add_reply'),
    path('like/<int:comment_id>/', views.like_comment, name='like_comment'),
    path('polls/', views.poll_list, name='poll_list'),
    path('polls/<int:poll_id>/vote/<int:option_id>/', views.vote_poll, name='vote_poll'),
]