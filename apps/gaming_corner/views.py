from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Quiz, QuizQuestion, QuizScore, Leaderboard

def quiz_home(request):
    """Display available quizzes"""
    quizzes = Quiz.objects.filter(is_active=True)
    leaderboard = Leaderboard.objects.all()[:10]
    
    context = {
        'quizzes': quizzes,
        'leaderboard': leaderboard,
    }
    return render(request, 'gaming_corner/quiz_home.html', context)


def quiz_detail(request, pk):
    """Display quiz questions"""
    quiz = get_object_or_404(Quiz, pk=pk)
    questions = quiz.questions.all()
    
    if request.method == 'POST':
        player_name = request.POST.get('player_name')
        score = 0
        
        for question in questions:
            answer = request.POST.get(f'question_{question.id}')
            if answer == question.correct_answer:
                score += 1
        
        # Save score
        QuizScore.objects.create(
            quiz=quiz,
            player_name=player_name,
            score=score,
            total_questions=questions.count()
        )
        
        # Update leaderboard
        leaderboard, created = Leaderboard.objects.get_or_create(
            player_name=player_name,
            defaults={'total_points': 0, 'quizzes_completed': 0}
        )
        leaderboard.total_points += score
        leaderboard.quizzes_completed += 1
        leaderboard.save()
        
        messages.success(request, f'Quiz completed! Your score: {score}/{questions.count()}')
        return redirect('gaming_corner:quiz_results', pk=pk)
    
    context = {
        'quiz': quiz,
        'questions': questions,
    }
    return render(request, 'gaming_corner/quiz_detail.html', context)


def quiz_results(request, pk):
    """Display quiz results and high scores"""
    quiz = get_object_or_404(Quiz, pk=pk)
    high_scores = QuizScore.objects.filter(quiz=quiz)[:10]
    
    context = {
        'quiz': quiz,
        'high_scores': high_scores,
    }
    return render(request, 'gaming_corner/quiz_results.html', context)


def leaderboard_view(request):
    """Display overall leaderboard"""
    leaderboard = Leaderboard.objects.all()
    context = {'leaderboard': leaderboard}
    return render(request, 'gaming_corner/leaderboard.html', context)