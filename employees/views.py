from accounts.decorators import role_required
from django.shortcuts import render, redirect, get_object_or_404
from hr.models import Recruitment
from .models import Employee
from datetime import date

@role_required('CEO')
def hire_employee(request, id):
    candidate = get_object_or_404(Recruitment, id=id)

    
    if candidate.status != 'SELECTED':
        return redirect('ceo_dashboard')

    if request.method == 'POST':
        Employee.objects.create(
            first_name=candidate.full_name.split()[0],
            last_name=' '.join(candidate.full_name.split()[1:]),
            email=candidate.email,
            position=candidate.position_applied,
            hire_date=date.today(),
            salary=request.POST.get('salary')
        )

        return redirect('ceo_dashboard')

    return render(request, 'employees/hire_employee.html', {
        'candidate': candidate
    })


@role_required('EMP')
def emp_dashboard(request):
    return render(request, 'employees/dashboard.html')
