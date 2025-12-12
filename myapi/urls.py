from django.urls import path
from .import views

urlpatterns = [
     path('',views.get_jobs,name='get_jobs'),
     path('add/',views.add_job,name='add_job'),
     path('<int:id>/', views.get_job,name='get_job'),
]
