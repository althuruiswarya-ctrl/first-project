from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def chocolate(request):
    return HttpResponse('diary milk chocolate')
