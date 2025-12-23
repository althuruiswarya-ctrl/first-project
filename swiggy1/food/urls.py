from django.urls import path
from food.views import *
app_name='anything'

urlpatterns=[
    path('swiggy1/',swiggy1,name='swiggy1'),
    path('htmlpage/',htmlpage,name='htmlpage'),
]
