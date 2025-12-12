from django.db import models

# Create your models here.
class MyApi(models.Model):
    JOB_TYPE_CHOICES = (
        ('full_time', 'Full Time'),
        ('part_time', 'Part Time'),
        ('internship', 'Internship'),
        ('freelance', 'Freelance'),
        ('remote', 'Remote'),
    )
    
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True) 
    course = models.CharField(max_length=100, blank=True, null=True)
    job_title = models.CharField(max_length=150, blank=True, null=True)
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, blank=True, null=True)
    skills = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    location = models.CharField(max_length=150, blank=True, null=True) 
   
    
    
    def __str__(self):
        return self.name
    
    

    