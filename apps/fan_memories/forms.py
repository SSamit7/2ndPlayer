from django import forms
from .models import Memory, MemoryComment

class MemoryForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ['title', 'content', 'category', 'importance', 'memory_date', 'tags', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Give your memory a title...'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Describe your memory in detail...'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'importance': forms.Select(attrs={'class': 'form-control'}),
            'memory_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'tags': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., World Cup, Barcelona, free kick'
            }),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'memory_date': 'When did this memory happen?',
            'tags': 'Tags (comma separated)',
        }

class MemoryCommentForm(forms.ModelForm):
    class Meta:
        model = MemoryComment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add your comment...'
            })
        }