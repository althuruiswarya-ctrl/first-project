from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('captain of csk ms dhoni ')

def vicecaption(request):
    return HttpResponse('vicecaptain of csk sanju')

