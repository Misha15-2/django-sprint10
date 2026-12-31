from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .constants import POSTS_LIMIT
from .models import Category, Post


def get_published_posts(queryset=None):
    """Возвращает базовый QuerySet опубликованных постов."""
    queryset = queryset or Post.objects.all()
    return queryset.select_related(
        'author', 'location', 'category'
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    """Главная страница: пять последних опубликованных постов."""
    post_list = get_published_posts()[:POSTS_LIMIT]
    context = {'post_list': post_list}
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    """Страница отдельного поста."""
    post = get_object_or_404(
        get_published_posts(),
        id=id,
    )
    context = {'post': post}
    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Страница категории."""
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    post_list = get_published_posts(category.posts.all())
    context = {
        'category': category,
        'post_list': post_list,
    }
    return render(request, 'blog/category.html', context)
