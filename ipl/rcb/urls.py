from django.urls import path
from rcb.views import *
app_name='somthing'
urlpatterns=[
    path('captain/',captain,name='captain'),
]