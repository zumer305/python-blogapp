from django.shortcuts import render
from .models import Blog
from django.shortcuts import get_object_or_404, redirect

# List
def blog_list(request):
    blogs = Blog.objects.all()
    return render(request, 'blog/list.html', {'blogs': blogs})

# Detail
def blog_detail(request, id):
    blog = get_object_or_404(Blog, id=id)
    return render(request, 'blog/detail.html', {'blog': blog})

# Create
def blog_create(request):
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        Blog.objects.create(title=title, content=content)
        return redirect('blog_list')

    return render(request, 'blog/create.html')