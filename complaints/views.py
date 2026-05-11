from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Complaint

@login_required
def complaint_list(request):
    if request.user.is_student():
        complaints = Complaint.objects.filter(student=request.user).order_by('-created_at')
    else:
        complaints = Complaint.objects.all().order_by('-created_at')
    return render(request, 'complaints/complaint_list.html', {'complaints': complaints})

@login_required
def submit_complaint(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        subject = request.POST.get('subject')
        description = request.POST.get('description')
        
        Complaint.objects.create(
            student=request.user,
            category=category,
            subject=subject,
            description=description
        )
        messages.success(request, 'Complaint submitted successfully!')
        return redirect('complaint_list')
        
    return render(request, 'complaints/submit_complaint.html')
