from django.db import models
from django.contrib.auth.models import User
from .core.utilsmodel import BaseModel
import uuid
# Create your models here.

class Student(models.Model):
     name=models.CharField(max_length=250,null=True,blank=True)
     roll=models.IntegerField(max_length=150,default=0)
     user = models.ForeignKey(User, on_delete=models.CASCADE,null=True,blank=True,db_index=True)



class Post(BaseModel):
        name=models.CharField(max_length=500,null=True,blank=True)
        text=models.TextField()


class Profile(BaseModel):
       name=models.CharField(max_length=100,null=True,blank=True)
       roll=models.IntegerField(default=0)



class Product(BaseModel):
      
       name=models.CharField(max_length=100,null=True,blank=True)
       price=models.IntegerField(default=0)

class Category(BaseModel):
       name=models.CharField(max_length=100,null=True,blank=True)
       img = models.ImageField(upload_to="categories/",null=True,blank=True)
       products = models.ManyToManyField(Product, related_name="categories", blank=True)