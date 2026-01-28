from django.shortcuts import render
from app1.models import Employee
from django.contrib import admin


def homeview(request):
    data=Employee.objects.all()
    return render(request, 'app1/home.html',{'data':data})



