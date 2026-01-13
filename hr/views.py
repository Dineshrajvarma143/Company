from django.shortcuts import render, redirect, get_object_or_404
from accounts.decorators import role_required
from .models import Recruitment

@role_required('HR')
def hr_dashboard(request):
    return render(request, 'hr/dashboard.html')


@role_required('HR')
def add_candidate(request):
    if request.method == 'POST':
        Recruitment.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            position_applied=request.POST.get('position'),
        )
        return redirect('candidate_list')

    return render(request, 'hr/add_candidate.html')


@role_required('HR')
def candidate_list(request):
    candidates = Recruitment.objects.all()
    return render(request, 'hr/candidate_list.html', {
        'candidates': candidates
    })


@role_required('HR')
def update_candidate(request, id):
    candidate = get_object_or_404(Recruitment, id=id)

    if request.method == 'POST':
        candidate.status = request.POST.get('status')
        candidate.interview_date = request.POST.get('interview_date')
        candidate.remarks = request.POST.get('remarks')
        candidate.save()
        return redirect('candidate_list')

    return render(request, 'hr/update_candidate.html', {
        'candidate': candidate
    })
