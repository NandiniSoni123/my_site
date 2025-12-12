from django.shortcuts import render
from blogpanel.models import Blog

# Create your views here.
def blog_page(request):
    blogs = Blog.objects.all()
    return render(request,'blog.html',{'blogs': blogs})
