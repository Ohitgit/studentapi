
from django.urls import path
from .views import *

urlpatterns = [
    path('student/', StudentAPIView.as_view(),name='student'),
    path('register/',StudentRegisterView.as_view(),name='studentregister'),
    path('post/',POstAPIView.as_view(),name='post'),
    path('profilecreate/',ProfileCreate.as_view(),name='profilecreate'),
    path('productcreate/',ProductCreate.as_view(),name='productcreate'),
    path('categorycreate/',CategoryCreate.as_view(),name='categorycreate'),


]
