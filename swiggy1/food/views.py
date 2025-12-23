from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def swiggy1(request):
    return HttpResponse('welcome to homepage of swiggy')

def htmlpage(request):
    return render(request,'homepage.html')  
