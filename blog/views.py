from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Blog, Blogger, Comment
from django.core.paginator import Paginator

# Create your views here.

def home(request):
    return render(request, 'blog/home.html')


def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')

    paginator = Paginator(blogs, 5)  # 5 posts per page

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/blog_list.html', {'blogs': page_obj})


def blog_detail(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    return render(request, 'blog/blog_detail.html', {'blog': blog})


def blogger_list(request):
    bloggers = Blogger.objects.all()
    return render(request, 'blog/blogger_list.html', {'bloggers': bloggers})


def blogger_detail(request, author_id):
    blogger = get_object_or_404(Blogger, id=author_id)
    blogs = Blog.objects.filter(author=blogger)

    return render(request, 'blog/blogger_detail.html', {
        'blogger': blogger,
        'blogs': blogs
    })

@login_required
def create_comment(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)

    if request.method == "POST":
        text = request.POST.get("text")

        Comment.objects.create(
            blog=blog,
            user=request.user,
            text=text
        )

        return redirect('blog_detail', blog_id=blog.id)

    return render(request, 'blog/comment_form.html', {'blog': blog})