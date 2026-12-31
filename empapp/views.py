from django.shortcuts import render, redirect
from .models import Employee

# Create your views here.

def GetEmpPage(request):
    return render(request, 'emp.html')

def EmployeeInfo(request):
    EmpID = request.GET['empID']
    Name = request.GET['empname']
    Department = request.GET['Depa']
    Salary = request.GET['salary']
    City = request.GET['city']

    Employee.objects.create(
        EmpID = EmpID,
        Name = Name,
        Department = Department,
        Salary = Salary,
        City = City,
        )
    return redirect('GetShowAllPage')


def GetShowAllPage(request):
    empdb = Employee.objects.all().order_by('EmpID')
    return render(request, 'showallemp.html', {'empdb': empdb}) 

def GetSearchPage(request):
    empdb = Employee.objects.all()
    empID = request.GET['empID']
    empdb = Employee.objects.filter(EmpID = empID)
    return render(request, 'showallemp.html', {'empdb': empdb})

def GetUpdatePage(request):
    return render(request, 'updatepage.html')

def GetShowUpdatePage(request):
    empID = request.POST['empID']
    if empID:
        try:
            empdb = Employee.objects.get(EmpID = empID)
        except ValueError:
            return render(request, 'updatepage.html', {'msg': 'Enter Emp ID First'})
        except Employee.MultipleObjectsReturned:
            return render(request, 'updatepage.html', {'msg': 'Enter Valid ID'})
        except Employee.DoesNotExist:
            return render(request, 'updatepage.html', {'msg': 'Employee Not Found'})
    return render(request, 'updatepage.html', {'empdb': empdb}) 


def UpdatePage(request):
    if request.method == 'POST':
        empID = request.POST['empID']
        empdb = Employee.objects.get(EmpID=empID)
        empdb.EmpID = request.POST['empID']
        empdb.Name = request.POST['empname']
        empdb.Department = request.POST['Depa']
        empdb.Salary = request.POST['salary']
        empdb.City = request.POST['city']

        empdb.save()
        return redirect('GetShowAllPage')

def DeletePage(request, empID):
    Employee.objects.filter(EmpID = empID).delete()

    empdb = Employee.objects.all()
    return render(request, 'showallemp.html', {'empdb': empdb})

