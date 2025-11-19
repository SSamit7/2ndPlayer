from django.contrib import admin
from .models import Memory, MemoryLike, MemoryComment

@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'importance', 'is_featured', 'is_approved', 'created_at']
    list_filter = ['category', 'importance', 'is_featured', 'is_approved', 'created_at']
    search_fields = ['title', 'content', 'author__username']
    list_editable = ['is_featured', 'is_approved']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'content', 'author', 'image')
        }),
        ('Categorization', {
            'fields': ('category', 'importance', 'memory_date', 'tags')
        }),
        ('Moderation', {
            'fields': ('is_featured', 'is_approved')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(MemoryLike)
class MemoryLikeAdmin(admin.ModelAdmin):
    list_display = ['memory', 'user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['memory__title', 'user__username']

@admin.register(MemoryComment)
class MemoryCommentAdmin(admin.ModelAdmin):
    list_display = ['memory', 'user', 'created_at', 'content_preview']
    list_filter = ['created_at']
    search_fields = ['memory__title', 'user__username', 'content']
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content Preview'