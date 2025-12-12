from django.db import models

# Create your models here.


#One to many relationship example
# Create your models here.

class Service(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.TextField()
    detailed_description = models.TextField(blank=True)
    icon = models.ImageField(upload_to='icons/', null=True, blank=True)
    category = models.CharField(max_length=200)
    technologies = models.CharField(max_length=255)
    
    def __str__(self):
       return self.title
    
    