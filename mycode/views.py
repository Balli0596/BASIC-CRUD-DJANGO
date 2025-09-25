from django.shortcuts import render
from employees.models import Employee
from django.http import HttpResponse

def home(request):
    employees = Employee.objects.all() 
    context={
        'employees':employees
    } # fetch all records
    return render(request, 'Home.html',context)
