from django.urls import path
from instamart.views import*
app_name='something'

urlpatterns=[
    path('swiggy1/',swiggy1,name='swiggy1'),
    path('htmlpage/',htmlpage,name='htmlpage'),
]
