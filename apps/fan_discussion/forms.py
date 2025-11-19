from django import forms
from .models import Comment, Reply

class CommentForm(forms.ModelForm):
    """Form for creating comments"""
    class Meta:
        model = Comment
        fields = ['author', 'email', 'content']
        widgets = {
            'author': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your email (optional)'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Share your thoughts...',
                'rows': 4
            }),
        }


class ReplyForm(forms.ModelForm):
    """Form for creating replies"""
    class Meta:
        model = Reply
        fields = ['author', 'content']
        widgets = {
            'author': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Your name'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'Write a reply...',
                'rows': 3
            }),
        }