from django.contrib import admin
from .models import Comment, Reply, Poll, PollOption

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['author', 'content_preview', 'created_at', 'is_approved', 'likes']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['author', 'content']
    actions = ['approve_comments']
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    
    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = "Approve selected comments"

@admin.register(Reply)
class ReplyAdmin(admin.ModelAdmin):
    list_display = ['author', 'comment', 'created_at']
    list_filter = ['created_at']
    search_fields = ['author', 'content']

class PollOptionInline(admin.TabularInline):
    model = PollOption
    extra = 3

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ['question', 'created_at', 'is_active']
    list_filter = ['is_active', 'created_at']
    inlines = [PollOptionInline]