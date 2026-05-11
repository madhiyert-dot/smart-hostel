from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Booking, Allocation
from hostels.models import Room

@login_required
def apply_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    
    if not room.is_available:
        messages.error(request, 'Sorry, this room is already full.')
        return redirect('room_list', block_id=room.block.id)
    
    # Check if student already has a pending or approved booking
    existing_booking = Booking.objects.filter(student=request.user, status__in=['PENDING', 'APPROVED']).exists()
    if existing_booking:
        messages.warning(request, 'You already have an active or pending booking.')
        return redirect('dashboard')

    if request.method == 'POST':
        academic_year = request.POST.get('academic_year')
        semester = request.POST.get('semester')
        
        Booking.objects.create(
            student=request.user,
            room=room,
            academic_year=academic_year,
            semester=semester
        )
        messages.success(request, f'Application for Room {room.room_number} submitted successfully!')
        return redirect('dashboard')
        
    return render(request, 'bookings/apply_room.html', {'room': room})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(student=request.user).order_by('-application_date')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})

@login_required
def admin_booking_list(request):
    if not (request.user.is_admin() or request.user.is_manager()):
        return redirect('dashboard')
    bookings = Booking.objects.all().order_by('-application_date').select_related('student', 'room', 'room__block')
    return render(request, 'bookings/admin_booking_list.html', {'bookings': bookings})

@login_required
def approve_booking(request, booking_id):
    """Approve a booking and update its status."""
    if not (request.user.is_admin() or request.user.is_manager()):
        return redirect('dashboard')
    
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'APPROVED'
    booking.save()
    
    # Create an allocation record
    Allocation.objects.get_or_create(booking=booking)
    
    messages.success(request, f'Booking for {booking.student.username} approved successfully!')
    return redirect('admin_booking_list')

@login_required
def reject_booking(request, booking_id):
    """Reject a booking."""
    if not (request.user.is_admin() or request.user.is_manager()):
        return redirect('dashboard')
    
    booking = get_object_or_404(Booking, id=booking_id)
    booking.status = 'REJECTED'
    booking.save()
    
    messages.success(request, f'Booking for {booking.student.username} rejected.')
    return redirect('admin_booking_list')
