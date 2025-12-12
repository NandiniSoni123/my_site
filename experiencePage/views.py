from django.shortcuts import render
from experiencePage.models import Experience

# Create your views here.
def experience_page(request):
    experiences = Experience.objects.all()
    return render(request,'experience.html',{'experiences': experiences})
