from django.db import models

# Create your models here.
class MyApp(models.Model):
    myapp_title=models.CharField(max_length=500)
    # myapp_img=models.CharField(max_length=500)
    myapp_desc=models.TextField()
    myapp_img=models.FileField(upload_to="media")
    