from django.db import models

#One to many relationship example
# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100 , default = 'Admin')
    category = models.CharField(max_length=100)
    date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='blog_images/')
    short_description = models.TextField(max_length=300)
    content = models.TextField()
    
    def __str__(self):
        return self.title








































# class Category(models.Model):
#     catname = models.CharField(max_length=250)
    
#     def __str__(self):
#         return self.catname
    
# class Post(models.Model):
#    title=models.CharField(max_length=500)
#    content=models.TextField()
#    datetime_post=models.DateTimeField(default=None)
#    category_name=models.ForeignKey(Category, on_delete=models.CASCADE,null=True)
   
#    def __str__(self):
#        return self.title
   
    