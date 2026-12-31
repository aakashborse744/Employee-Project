from django.db import models

# Create your models here.


class Employee(models.Model):
    EmpID = models.CharField(max_length=100, unique=True)
    Name  = models.CharField(max_length=100)
    Department = models.CharField(max_length=100)
    Salary = models.CharField(max_length=100)
    City  = models.CharField(max_length=100)
    Createdat = models.DateTimeField(auto_now_add=True)
    updatedat = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'employee'