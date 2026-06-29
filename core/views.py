from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView
from core.models import Job
from core.serializers import JobSerializer
from rest_framework.response import Response
from rest_framework import status
from core.services import get_all_jobs
# Create your views here.


def home(request):
    return JsonResponse({"message": "Hello Zecpath Backend"})


class JobList(APIView):
    def get(self,request):
        j=get_all_jobs()
        jobs=JobSerializer(j,many=True)
        return Response(jobs.data)
    
class JobCreate(APIView):
    def post(self,request):
        jobs=  JobSerializer(data=request.data)
        if jobs.is_valid():
            jobs.save()
            return Response(jobs.data,status=status.HTTP_201_CREATED )
        
class UserTest(APIView):
    def get(self,request):
        return Response({"message":"working successfully"})        