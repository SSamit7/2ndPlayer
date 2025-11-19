from django.db import models

class Quiz(models.Model):
    """Model for trivia quizzes"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=[
        ('easy', 'Easy'),
        ('medium', 'Medium'),
        ('hard', 'Hard')
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = 'Quizzes'
    
    def __str__(self):
        return self.title


class QuizQuestion(models.Model):
    """Model for quiz questions"""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question_text = models.CharField(max_length=300)
    option_a = models.CharField(max_length=200)
    option_b = models.CharField(max_length=200)
    option_c = models.CharField(max_length=200)
    option_d = models.CharField(max_length=200)
    correct_answer = models.CharField(max_length=1, choices=[
        ('A', 'Option A'),
        ('B', 'Option B'),
        ('C', 'Option C'),
        ('D', 'Option D')
    ])
    explanation = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.question_text


class QuizScore(models.Model):
    """Model for quiz scores"""
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    player_name = models.CharField(max_length=100)
    score = models.IntegerField()
    total_questions = models.IntegerField()
    completed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-score', 'completed_at']
    
    def __str__(self):
        return f"{self.player_name} - {self.score}/{self.total_questions}"
    
    @property
    def percentage(self):
        return round((self.score / self.total_questions) * 100, 1)


class Leaderboard(models.Model):
    """Model for overall leaderboard"""
    player_name = models.CharField(max_length=100, unique=True)
    total_points = models.IntegerField(default=0)
    quizzes_completed = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-total_points']
    
    def __str__(self):
        return f"{self.player_name} - {self.total_points} points"