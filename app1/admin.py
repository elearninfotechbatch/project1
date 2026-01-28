from django.contrib import admin
from app1.models import Employee

class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'address', 'salary']

admin.site.register(Employee, EmployeeAdmin)

