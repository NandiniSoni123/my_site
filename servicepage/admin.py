from django.contrib import admin
# from django.utils.html import format_html

# Register your models here.

from servicepage.models import Service

class AdminService(admin.ModelAdmin):
    list_display = ('title','short_description','detailed_description','icon','category','technologies')
    
# def icon_display(self,obj):
#     return format_html(f'<i class="{obj.icon}" style="font-size:24px;"></i>')
    
admin.site.register(Service,AdminService)