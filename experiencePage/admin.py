from django.contrib import admin

# Register your models here.
from experiencePage.models import Experience


class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company_name','description')
    
admin.site.register(Experience,ExperienceAdmin)
