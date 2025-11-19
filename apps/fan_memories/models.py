from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class Memory(models.Model):
    CATEGORY_CHOICES = [
        ('GOAL', 'Unforgettable Goal'),
        ('MATCH', 'Memorable Match'),
        ('TROPHY', 'Trophy Celebration'),
        ('PERSONAL', 'Personal Moment'),
        ('MEETING', 'Meeting Messi'),
        ('INSPIRATION', 'Inspirational Moment'),
        ('OTHER', 'Other'),
    ]
    
    IMPORTANCE_CHOICES = [
        ('LOW', 'Nice Memory'),
        ('MEDIUM', 'Special Moment'),
        ('HIGH', 'Unforgettable'),
        ('LIFE_CHANGING', 'Life-Changing'),
    ]
    
    # Basic fields
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='memories')
    
    # Categorization
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='OTHER')
    importance = models.CharField(max_length=15, choices=IMPORTANCE_CHOICES, default='MEDIUM')
    
    # Dates
    memory_date = models.DateField(null=True, blank=True, help_text="When did this memory happen?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Media and tags
    image = models.ImageField(upload_to='memories/%Y/%m/', null=True, blank=True)
    tags = models.CharField(max_length=500, blank=True, help_text="Comma-separated tags")
    
    # Moderation
    is_featured = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Memories"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['created_at']),
            models.Index(fields=['category']),
            models.Index(fields=['importance']),
        ]
    
    def __str__(self):
        return f"{self.title} by {self.author.username}"
    
    def get_absolute_url(self):
        return reverse('fan_memories:memory_detail', kwargs={'pk': self.pk})
    
    def get_tags_list(self):
        """Convert comma-separated tags to list"""
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []
    
    def likes_count(self):
        return self.likes.count()
    
    def comments_count(self):
        return self.comments.count()
    
    def is_recent(self):
        return (timezone.now() - self.created_at).days < 7

class MemoryLike(models.Model):
    memory = models.ForeignKey(Memory, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['memory', 'user']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} likes {self.memory.title}"

class MemoryComment(models.Model):
    memory = models.ForeignKey(Memory, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Comment by {self.user.username} on {self.memory.title}"