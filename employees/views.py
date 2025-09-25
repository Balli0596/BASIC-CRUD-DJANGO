from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from employees.models import Employee  # ✅ Correct capitalization

def employee_detail(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    context={
        'employee': emp
    }
    return render(request, 'employee_detail.html',context)  # ✅ Pass the correct context variable
