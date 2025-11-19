from django.shortcuts import render
from .models import PlayerProfile, CareerTimeline, Quote

def profile_detail(request):
    """Display player profile"""
    try:
        profile = PlayerProfile.objects.first()
    except PlayerProfile.DoesNotExist:
        profile = None
    
    timeline = CareerTimeline.objects.all()
    quotes = Quote.objects.all()[:5]
    
    context = {
        'profile': profile,
        'timeline': timeline,
        'quotes': quotes,
    }
    return render(request, 'player_profile/profile_detail.html', context)


def timeline_view(request):
    """Display career timeline"""
    timeline = CareerTimeline.objects.all()
    context = {'timeline': timeline}
    return render(request, 'player_profile/timeline.html', context)


def quotes_view(request):
    """Display all quotes"""
    quotes = Quote.objects.all()
    context = {'quotes': quotes}
    return render(request, 'player_profile/quotes.html', context)