from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('register/',views.register,name='register'),
    path('employers/',views.employers,name='employers'),
    path('businesses/',views.businesses,name='businesses'),
    
]
