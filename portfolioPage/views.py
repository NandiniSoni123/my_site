from django.shortcuts import render
from portfolioPage import Portfolio

# Create your views here.
def portfolio_page(request):
    portfolios = Portfolio.objects.all()
    return render(request,'portfolio.html',{'portfolios': portfolios})
    
