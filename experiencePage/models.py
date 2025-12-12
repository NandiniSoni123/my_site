from django.db import models

# Create your models here.


class Experience(models.Model):
    role = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)
    location = models.CharField(max_length=200, blank=True)
    # start_year = models.CharField(max_length=10,blank=True)
    # end_year = models.CharField(max_length=10,blank=True)
    description = models.TextField()
    
    def __str__(self):
        return self.role
