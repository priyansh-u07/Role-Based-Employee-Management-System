from django.shortcuts import render
from django.http import HttpResponse
from .models import Role,Department,Employee
from datetime import datetime
from django.db.models import Q



# Create your views here.

def index(request):
    return render(request, 'index.html')

def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps':emps
    }
    print(context)
    return render(request, 'views_all_emp.html',context)

def add_emp(request):
    if request.method == "POST":
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = int(request.POST['salary'])
        phone = int(request.POST['phone'])
        bonus = int(request.POST['bonus'])
        dept = int(request.POST['dept'])
        role = int(request.POST['role'])
        new_emp = Employee(first_name=first_name, last_name=last_name, salary=salary, phone=phone, bonus=bonus, dept_id=dept, role_id=role, hire_date=datetime.now())
        new_emp.save()
        return HttpResponse('Employee Added Successfully')
    elif request.method=='GET':
        return render(request, 'add_emp.html')
    
    else:
        return HttpResponse("An Exception Occured!")

    return render(request, 'add_emp.html')

def remove_emp(request, emp_id=0):
    if emp_id:
        try:
            emp_to_be_removed = Employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse('Employee Removed Successfully')
        except:
            return HttpResponse('Please Enter A Valid Emp ID')

    emps = Employee.objects.all()
    context = {
        'emps':emps
    }
    return render(request, 'remove_emp.html',context)

def filter_emp(request):
    emps = Employee.objects.all()  # start with all employees
    departments = Department.objects.all()
    roles = Role.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        dept_id = request.POST.get('dept')
        role_id = request.POST.get('role')

        if name:
            emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept_id:
            emps = emps.filter(dept_id=dept_id)
        if role_id:
            emps = emps.filter(role_id=role_id)

        context = {
            'emps': emps,
            'departments': departments,
            'roles': roles
        }
        return render(request, 'views_all_emp.html', context)  # show filtered results

    # GET request → show filter form
    context = {
        'departments': departments,
        'roles': roles
    }
    return render(request, 'filter_emp.html', context)


