from django.contrib import admin
from .models import Match, Achievement, CareerStats

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['date', 'team', 'opponent', 'competition', 'goals', 'assists', 'result']
    list_filter = ['competition', 'date', 'team']
    search_fields = ['team', 'opponent', 'venue']
    readonly_fields = ['result']
    
    def result(self, obj):
        return obj.result
    result.short_description = 'Result'

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'year', 'importance', 'is_featured', 'organization']
    list_filter = ['category', 'importance', 'is_featured', 'year']
    search_fields = ['title', 'description', 'organization', 'club']
    list_editable = ['importance', 'is_featured']
    readonly_fields = ['year']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'date', 'year', 'image')
        }),
        ('Categorization', {
            'fields': ('category', 'importance', 'organization')
        }),
        ('Team Information', {
            'fields': ('club', 'competition'),
            'classes': ('collapse',)
        }),
        ('Featured', {
            'fields': ('is_featured',)
        }),
    )

@admin.register(CareerStats)
class CareerStatsAdmin(admin.ModelAdmin):
    list_display = ['season', 'club', 'appearances', 'goals', 'assists']
    list_filter = ['club', 'season']
    search_fields = ['season', 'club']