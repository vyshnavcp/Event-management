from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.
class Admin(models.Model):
    user=models.CharField(max_length=200)
    email=models.EmailField(max_length=200)
    authuser=models.ForeignKey(User,on_delete=models.CASCADE)
class Student(models.Model):
    student_name=models.CharField(max_length=200)
    email=models.EmailField(max_length=200)
    place=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    authuser=models.ForeignKey(User,on_delete=models.CASCADE)
class Event(models.Model):
    event=models.CharField(max_length=200)
    description=models.TextField()
    date=models.DateField()
    time=models.TimeField()
    venue=models.CharField(max_length=200)
    status = models.BooleanField(default=True)
class Registration(models.Model):
    roll_no = models.AutoField(primary_key=True)
    student_name=models.CharField(max_length=200)
    student_email=models.CharField(max_length=200)
    student_phone=models.CharField(max_length=15)
    EVENT=models.ForeignKey(Event,on_delete=models.CASCADE)
    authuser = models.ForeignKey(User, on_delete=models.CASCADE)
class Mark(models.Model):
    REGISTRATION=models.ForeignKey(Registration,on_delete=models.CASCADE)
    position=models.CharField(max_length=200)
    mark=models.CharField(max_length=200)
    authuser = models.ForeignKey(User, on_delete=models.CASCADE)

class Appeal(models.Model):
    MARK=models.ForeignKey(Mark,on_delete=models.CASCADE)
    appeal=models.CharField(max_length=200)
    date = models.DateField(default=timezone.now)
    reply=models.CharField(max_length=200)
class Complaint(models.Model):
    MARK=models.ForeignKey(Mark,on_delete=models.CASCADE)
    complaint=models.CharField(max_length=200)
    date = models.DateField(default=timezone.now)
    reply=models.CharField(max_length=200)


    