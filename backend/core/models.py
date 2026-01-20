from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=20,unique=True)
    email= models.CharField(max_length=40,unique=True)
    created_at= models.DateTimeField(auto_now_add=True)


class Courses(models.Model):
    Subject_name = models.CharField(max_length=20,unique=True)
    code = models.CharField(max_length=10, unique=True)
    discription = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
def __str__(self):
    return f"{self.roll_number}-{self.name}"