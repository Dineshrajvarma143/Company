from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import profile
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login
from accounts.decorators import role_required
from hr.models import Recruitment

@role_required('CEO')
def ceo_dashboard(request):
    selected_candidates = Recruitment.objects.filter(status='SELECTED')
    return render(request, 'accounts/ceo_dashboard.html', {
        'candidates': selected_candidates
    })


def registeracc(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        if User.objects.filter(username=username).exists():
            return render(request, 'accounts/register.html', {
                'error': 'Username already exists'
            })

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Assign role to profile
        user.profile.role = role
        user.profile.save()

        return redirect('login')

    return render(request, 'accounts/register.html')


from django.contrib.auth import authenticate, login




def loginacc(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            role = user.profile.role

            if role == 'CEO':
                return redirect('ceo_dashboard')
            elif role == 'HR':
                return redirect('hr_dashboard')
            else:
                return redirect('emp_dashboard')

        else:
            return render(request, 'accounts/login.html', {
                'error': 'Invalid credentials'
            })

    return render(request, 'accounts/login.html')

@role_required('CEO')
def ceo_dashboard(request):
    return render(request, 'accounts/ceo_dashboard.html')



def logoutacc(request):
    logout(request)
    return redirect('login')
