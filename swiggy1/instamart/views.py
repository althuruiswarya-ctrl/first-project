from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def swiggy1(request):
    return HttpResponse('welcome to homepage of instamart')

def htmlpage(request):
    return render(request,'instamart.html')
