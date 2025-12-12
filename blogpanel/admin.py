from django.contrib import admin
from blogpanel.models import Blog

# Register your models here.

class BlogAdmin(admin.ModelAdmin):
    list_display=('title','author','category','date','image','short_description','content')

admin.site.register(Blog,BlogAdmin)

























# from blogpanel.models import Category,Post

# class AdminCategory(admin.ModelAdmin):
#     list_display=('id','catname')
    
# class AdminPost(admin.ModelAdmin):
#     list_display=('id','title','content','datetime_post','category_name')

# admin.site.register(Category,AdminCategory)
# admin.site.register(Post,AdminPost)
