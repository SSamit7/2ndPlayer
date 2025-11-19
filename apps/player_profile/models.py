from django.db import models

class PlayerProfile(models.Model):
    """Model for player biographical information"""
    full_name = models.CharField(max_length=200, default="Lionel Andrés Messi")
    birth_date = models.DateField()
    birth_place = models.CharField(max_length=200)
    nationality = models.CharField(max_length=100)
    height = models.CharField(max_length=20)
    position = models.CharField(max_length=100)
    current_club = models.CharField(max_length=100)
    shirt_number = models.IntegerField(default=10)
    biography = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    def __str__(self):
        return self.full_name


class CareerTimeline(models.Model):
    """Model for career milestones"""
    date = models.DateField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    club = models.CharField(max_length=100)
    image = models.ImageField(upload_to='timeline/', blank=True, null=True)
    
    class Meta:
        ordering = ['date']
    
    def __str__(self):
        return f"{self.date.year} - {self.title}"


class Quote(models.Model):
    """Model for memorable quotes"""
    text = models.TextField()
    author = models.CharField(max_length=200)
    context = models.CharField(max_length=300, blank=True)
    date = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.author}: {self.text[:50]}..."