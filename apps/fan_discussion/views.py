from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Comment, Reply, Poll
from .forms import CommentForm, ReplyForm

def comment_list(request):
    """Display and create comments"""
    comments = Comment.objects.filter(is_approved=True)
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your comment has been posted!')
            return redirect('fan_discussion:comment_list')
    else:
        form = CommentForm()
    
    paginator = Paginator(comments, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'form': form,
        'page_obj': page_obj,
    }
    return render(request, 'fan_discussion/comment_list.html', context)


def add_reply(request, comment_id):
    """Add a reply to a comment"""
    comment = get_object_or_404(Comment, id=comment_id)
    
    if request.method == 'POST':
        form = ReplyForm(request.POST)
        if form.is_valid():
            reply = form.save(commit=False)
            reply.comment = comment
            reply.save()
            messages.success(request, 'Your reply has been posted!')
    
    return redirect('fan_discussion:comment_list')


def like_comment(request, comment_id):
    """Like a comment"""
    comment = get_object_or_404(Comment, id=comment_id)
    comment.likes += 1
    comment.save()
    return redirect('fan_discussion:comment_list')


def poll_list(request):
    """Display active polls"""
    polls = Poll.objects.filter(is_active=True)
    context = {'polls': polls}
    return render(request, 'fan_discussion/poll_list.html', context)


def vote_poll(request, poll_id, option_id):
    """Vote on a poll option"""
    poll = get_object_or_404(Poll, id=poll_id)
    option = poll.options.get(id=option_id)
    option.votes += 1
    option.save()
    messages.success(request, 'Thanks for voting!')
    return redirect('fan_discussion:poll_list')