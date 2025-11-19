from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.utils import timezone
from .models import Memory, MemoryLike, MemoryComment
from .forms import MemoryForm, MemoryCommentForm

def memory_list(request):
    # Get filter parameters
    category = request.GET.get('category', '')
    importance = request.GET.get('importance', '')
    search = request.GET.get('search', '')
    sort = request.GET.get('sort', 'newest')
    
    # Start with approved memories
    memories = Memory.objects.filter(is_approved=True)
    
    # Apply filters
    if category:
        memories = memories.filter(category=category)
    if importance:
        memories = memories.filter(importance=importance)
    if search:
        memories = memories.filter(
            Q(title__icontains=search) |
            Q(content__icontains=search) |
            Q(tags__icontains=search)
        )
    
    # Apply sorting
    if sort == 'oldest':
        memories = memories.order_by('created_at')
    elif sort == 'most_liked':
        memories = memories.annotate(like_count=Count('likes')).order_by('-like_count', '-created_at')
    elif sort == 'most_commented':
        memories = memories.annotate(comment_count=Count('comments')).order_by('-comment_count', '-created_at')
    elif sort == 'important':
        importance_order = {'LIFE_CHANGING': 0, 'HIGH': 1, 'MEDIUM': 2, 'LOW': 3}
        memories = sorted(memories, key=lambda x: importance_order.get(x.importance, 3))
    else:  # newest
        memories = memories.order_by('-created_at')
    
    # Get featured memories (first 3)
    featured_memories = memories.filter(is_featured=True)[:3]
    
    # Pagination
    paginator = Paginator(memories, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Statistics for template
    total_memories = Memory.objects.filter(is_approved=True).count()
    life_changing_count = Memory.objects.filter(importance='LIFE_CHANGING', is_approved=True).count()
    unique_authors = Memory.objects.filter(is_approved=True).values('author').distinct().count()
    total_comments = MemoryComment.objects.count()
    
    context = {
        'memories': page_obj,
        'page_obj': page_obj,
        'featured_memories': featured_memories,
        'total_memories': total_memories,
        'life_changing_count': life_changing_count,
        'unique_authors': unique_authors,
        'total_comments': total_comments,
        'current_filters': {
            'category': category,
            'importance': importance,
            'search': search,
            'sort': sort,
        }
    }
    
    return render(request, 'fan_memories/memory_list.html', context)

def memory_detail(request, pk):
    memory = get_object_or_404(Memory, pk=pk, is_approved=True)
    comments = memory.comments.all()
    
    if request.method == 'POST' and request.user.is_authenticated:
        comment_form = MemoryCommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.memory = memory
            comment.user = request.user
            comment.save()
            messages.success(request, 'Your comment has been added!')
            return redirect('fan_memories:memory_detail', pk=memory.pk)
    else:
        comment_form = MemoryCommentForm()
    
    # Check if user has liked this memory
    user_has_liked = False
    if request.user.is_authenticated:
        user_has_liked = MemoryLike.objects.filter(memory=memory, user=request.user).exists()
    
    context = {
        'memory': memory,
        'comments': comments,
        'comment_form': comment_form,
        'user_has_liked': user_has_liked,
    }
    return render(request, 'fan_memories/memory_detail.html', context)

@login_required
def add_memory(request):
    if request.method == 'POST':
        form = MemoryForm(request.POST, request.FILES)
        if form.is_valid():
            memory = form.save(commit=False)
            memory.author = request.user
            memory.save()
            messages.success(request, 'Your memory has been shared successfully!')
            return redirect('fan_memories:memory_list')
    else:
        form = MemoryForm()
    
    context = {'form': form}
    return render(request, 'fan_memories/add_memory.html', context)

@login_required
def edit_memory(request, pk):
    memory = get_object_or_404(Memory, pk=pk, author=request.user)
    
    if request.method == 'POST':
        form = MemoryForm(request.POST, request.FILES, instance=memory)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your memory has been updated successfully!')
            return redirect('fan_memories:memory_detail', pk=memory.pk)
    else:
        form = MemoryForm(instance=memory)
    
    context = {'form': form, 'memory': memory}
    return render(request, 'fan_memories/edit_memory.html', context)

@login_required
def delete_memory(request, pk):
    memory = get_object_or_404(Memory, pk=pk, author=request.user)
    
    if request.method == 'POST':
        memory.delete()
        messages.success(request, 'Your memory has been deleted successfully!')
        return redirect('fan_memories:memory_list')
    
    context = {'memory': memory}
    return render(request, 'fan_memories/delete_memory.html', context)

@login_required
def like_memory(request, pk):
    memory = get_object_or_404(Memory, pk=pk, is_approved=True)
    
    if request.method == 'POST':
        like, created = MemoryLike.objects.get_or_create(
            memory=memory,
            user=request.user
        )
        
        if not created:
            # User already liked, so unlike
            like.delete()
            liked = False
        else:
            liked = True
        
        likes_count = memory.likes.count()
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'liked': liked,
                'likes_count': likes_count
            })
    
    return redirect('fan_memories:memory_detail', pk=memory.pk)

@login_required
def add_comment(request, pk):
    memory = get_object_or_404(Memory, pk=pk, is_approved=True)
    
    if request.method == 'POST':
        form = MemoryCommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.memory = memory
            comment.user = request.user
            comment.save()
            messages.success(request, 'Your comment has been added!')
    
    return redirect('fan_memories:memory_detail', pk=memory.pk)
