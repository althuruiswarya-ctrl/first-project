from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def mahesh(request):
    return HttpResponse('mahesh is a innocent boy') 
def priya(request):
    return HttpResponse('<marquee><h1>priya is a good girl</h1></marquee>')