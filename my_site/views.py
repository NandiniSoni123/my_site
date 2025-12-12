#from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
from myapp.models import MyApp
from contactdetail.models import Contactform
from django.core.mail import send_mail
from blogpanel.models import Blog
from servicepage.models import Service
from experiencePage.models import Experience
from portfolioPage.models import Portfolio
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
import requests
 

def hello_page(request):
   
   data=MyApp.objects.all()
   return render(request, 'index.html', {'data':data})
    
   #  alldata={
   #     'data':data
   #  }
   
   #  return render(request,'index.html',alldata)
 
def about_page(request):
   return render(request,'about.html')

def contact_page(request):
   msg=''
   if request.method=='POST':
      username=request.POST.get('username')
      useremail=request.POST.get('useremail')
      usersubject=request.POST.get('usersubject')
      usermessage=request.POST.get('usermessage')
      allData=Contactform(username=username,useremail=useremail,usersubject=usersubject,usermessage=usermessage)
      allData.save()
      msg='form Submitted!'
      
      # email content
      # send_mail(
      #             subject="Testing mail",
      #             message = "Hello World",
      #             from_email = "nandini2292soni@gmail.com",
      #             recipient_list=["nandinisonidemo@gmail.com"],
      #             fail_silently = False
      # )
      subject=f"Thank you {username} for logging in. {usersubject}"
        # render html template
      html_content=render_to_string('email.html',
        {'username':username,
        'useremail':useremail,
        'usersubject':usersubject,
        'usermessage':usermessage,
        })
        #plain text fallback
      text_content=(f"Dear {username},\n\n"
        "Thank you for logging in.\n\n")
        #send html email to user
      email=EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email="nandini2292soni@gmail.com",
            to=[useremail],
        )
      email.attach_alternative(html_content,"text/html")
      email.send(fail_silently=False)
        #send admin notification in plain text
      admin_subject=f"New contact form submission-{username}"
      admin_message=(
            f"Name: {username}\n"
            f"Email: {useremail}\n"
            f"Subject: {usersubject}\n"
            f"Message: {usermessage}\n"
        )  
      admin_email=EmailMultiAlternatives(
            subject=admin_subject,
            body=admin_message,
            from_email="nandinisonidemo@gmail.com",
            to=["nandini2292soni@gmail.com"],
        )
      admin_email.send(fail_silently=False)
      
   
   return render(request,'contact.html',{'msg':msg})

#API Fetching
def remote_jobs(request):
    api_url = "https://jobicy.com/api/v2/remote-jobs?count=20&geo=usa&industry=marketing&tag=seo"
    
    try:
        response = requests.get(api_url, timeout=10)
        data = response.json()

        jobs = data.get("jobs", [])   # API key "jobs" hota hai

    except Exception as e:
        jobs = []
        print("API Error:", e)

    return render(request, "jobs.html", {"jobs": jobs})

   
   

def service_page(request):
   services = Service.objects.all()
   return render(request,'service.html',{'services':services})

def experience_page(request):
   experiences = Experience.objects.all()
   return render(request,'experience.html',{'experiences': experiences})

def portfolio_page(request):
   portfolios = Portfolio.objects.all()
   return render(request,'portfolio.html',{'portfolios': portfolios})

def price_page(request):
   return render(request,'price.html')

def team_page(request):
   return render(request,'team.html')

def review_page(request):
   return render(request,'review.html')

def blog_page(request):
   blogs = Blog.objects.all()
   return render(request, 'blog.html', {'blogs': blogs })





