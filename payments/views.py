from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Payment
from bookings.models import Booking
import uuid

@login_required
def payment_history(request):
    if request.user.is_student():
        payments = Payment.objects.filter(student=request.user).order_by('-timestamp')
    else:
        payments = Payment.objects.all().order_by('-timestamp')
    return render(request, 'payments/payment_list.html', {'payments': payments})

@login_required
def process_payment(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    if request.method == 'POST':
        amount = request.POST.get('amount')
        method = request.POST.get('method')
        
        Payment.objects.create(
            booking=booking,
            student=request.user,
            amount=amount,
            transaction_id=str(uuid.uuid4())[:8].upper(),
            payment_method=method,
            status='COMPLETED'
        )
        messages.success(request, 'Payment processed successfully!')
        return redirect('payment_history')
        
    return render(request, 'payments/process_payment.html', {'booking': booking})
