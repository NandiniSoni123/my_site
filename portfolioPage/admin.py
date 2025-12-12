from django.contrib import admin
from portfolioPage.models import Portfolio

# Register your models here.
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ('title','category','image')
    
admin.site.register(Portfolio,PortfolioAdmin)
