from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Students
from .serializers import RestApiSerializer

# Create your views here.
@api_view(['GET'])
def home_page(request):
    return Response({"message":"Welcome to Students API!"})

@api_view(['GET'])
def get_students(request):
    students = Students.objects.all()
    serializer = RestApiSerializer(students, many=True)
    return Response(serializer.data)
    

@api_view(['POST'])
def add_student(request):
    serializer = RestApiSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message":"Student added!", "data": serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_student(request, id):
    student = get_object_or_404(Students, id=id)
    serializer = RestApiSerializer(student)
    return Response(serializer.data)
