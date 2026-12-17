from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from blog.models import Category, Post

COUNT_POSTS = 5


def filtered_posts():
    return Post.objects.filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now()
    )


def index(request):
    template = "blog/index.html"
    posts = filtered_posts()[:COUNT_POSTS]
    context = {"posts": posts}
    return render(request, template, context)


def post_detail(request, post_id):
    post = get_object_or_404(filtered_posts(), pk=post_id)
    template = "blog/detail.html"
    context = {"post": post}
    return render(request, template, context)


def category_posts(request, category_slug):
    template = "blog/category.html"
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True
    )
    post_list = filtered_posts().filter(category=category)
    context = {
        "category": category,
        "post_list": post_list,
    }
    return render(request, template, context)
