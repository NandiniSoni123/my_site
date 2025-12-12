from django.contrib import admin

# Register your models here.
from myapp.models import MyApp
class AdminApp(admin.ModelAdmin):
    list_display=('myapp_title','myapp_desc','myapp_img')
admin.site.register(MyApp,AdminApp)

