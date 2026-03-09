from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Employee(models.Model):
    employee_ID = models.CharField(max_length=20, null=True, blank=True)
    user = models.OneToOneField(to=User, on_delete=models.SET_NULL, null=True, blank=True)
    first_name = models.CharField(max_length=35)
    last_name = models.CharField(max_length=35)
    phone = models.BigIntegerField(null=True, blank=True)
    email = models.CharField(max_length=120)
    dob = models.DateField(null=True, blank=True)
    doj = models.DateField(auto_now_add=True)
    department = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    designation = models.CharField(max_length=50, null=True, blank=True)

    def __str__(self):
        return f"{self.employee_ID} | {self.first_name} {self.last_name} ({self.department})"


class Leave(models.Model):
    LEAVE_TYPES = (
        ('cl', 'Casual leave'),
        ('pl', 'Paid leave'),
        ('sl', 'Sick leave'),
        ('fl', 'Floater leave')
    )

    LEAVE_STATUS = (
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
        ('Pending', 'Pending'),
    )

    employee = models.ForeignKey(to=Employee, on_delete=models.SET_NULL, null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField()
    num_leaves = models.IntegerField()
    leave_type = models.CharField(max_length=30, choices=LEAVE_TYPES)
    status = models.CharField(max_length=10, choices=LEAVE_STATUS)
    note = models.TextField()

    def __str__(self):
        return f"{self.employee.employee_ID} | {self.employee.first_name} {self.employee.last_name} | {self.start_date} | {self.end_date} | {self.leave_type} | {self.note}"

# Form 
# Project -> E-Commerce Website