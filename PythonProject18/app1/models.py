
from django.db import models

# Create your models here.
class users(models.Model):
    nnc=models.CharField(max_length=10,default='未命名')
    user_name=models.CharField(max_length=20,unique=True)
    email=models.EmailField(max_length=50,unique=True)
    password=models.CharField(max_length=20)
class blogs(models.Model):
    title=models.CharField(max_length=10,default='')
    cate=models.CharField(max_length=20,default='')
    content=models.TextField(default='')
    name=models.CharField(max_length=20,default='')
    time1=models.DateTimeField()
class comments(models.Model):
    title = models.CharField(max_length=10, default='')
    cate = models.CharField(max_length=20, default='')
    content = models.TextField(default='')
    name = models.CharField(max_length=20, default='')
    comm=models.TextField(default='')
    time=models.DateTimeField()
    del1=models.CharField(max_length=20,default='')