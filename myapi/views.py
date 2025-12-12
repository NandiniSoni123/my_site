from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import MyApi
from .serializers import MyApiSerializer

# Create your views here.
@api_view(['GET'])
def home_page(request):
    return Response({"message":"Welcome to Job API!"})

@api_view(['GET'])
def get_jobs(request):
    jobs = MyApi.objects.all()
    serializer = MyApiSerializer(jobs, many=True)
    return Response(serializer.data)
    

@api_view(['POST'])
def add_job(request):
    serializer = MyApiSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message":"Job profile added!", "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_job(request, id):
    job = get_object_or_404(MyApi, id=id)
    serializer = MyApiSerializer(job)
    return Response(serializer.data)

