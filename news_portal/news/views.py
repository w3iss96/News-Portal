from django.shortcuts import render, get_object_or_404
from .models import Post


def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'news/post_list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, id=pk)
    return render(request, 'news/post_detail.html', {'post': post})

def news_list(request):

    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'news/news_list.html', {'posts': posts})

def news_detail(request, post_id):

    post = get_object_or_404(Post, id=post_id)
    return render(request, 'news/news_detail.html', {'post': post})