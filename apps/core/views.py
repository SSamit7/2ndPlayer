from django.shortcuts import render
from apps.stats_content.models import Match, Achievement
from apps.fan_discussion.models import Comment

def home(request):
    """Home page view with latest content"""
    recent_matches = Match.objects.all().order_by('-date')[:3]
    recent_achievements = Achievement.objects.all().order_by('-date')[:3]
    recent_comments = Comment.objects.all().order_by('-created_at')[:5]
    
    context = {
        'recent_matches': recent_matches,
        'recent_achievements': recent_achievements,
        'recent_comments': recent_comments,
    }
    return render(request, 'core/home.html', context)

def about(request):
    """About page view"""
    return render(request, 'core/about.html')