from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from hostels.models import HostelBlock, Room
from accounts.models import User
from bookings.models import Booking
from .models import Notification

def index(request):
    return render(request, 'core/index.html')

@login_required
def dashboard(request):
    if request.user.is_admin():
        return render(request, 'dashboard/admin_dashboard.html')
    elif request.user.is_manager():
        return render(request, 'dashboard/manager_dashboard.html')
    else:
        # Get student's latest approved booking and allocation
        try:
            booking = Booking.objects.filter(
                student=request.user, 
                status='APPROVED'
            ).select_related('room', 'room__block', 'allocation').first()
            
            context = {
                'booking': booking,
                'has_student_profile': hasattr(request.user, 'student_profile'),
            }
            if hasattr(request.user, 'student_profile'):
                context['student_profile'] = request.user.student_profile
                
        except Exception as e:
            context = {
                'booking': None,
                'has_student_profile': hasattr(request.user, 'student_profile'),
            }
            if hasattr(request.user, 'student_profile'):
                context['student_profile'] = request.user.student_profile
                
        return render(request, 'dashboard/student_dashboard.html', context)

@login_required
def add_room(request):
    if not (request.user.is_admin() or request.user.is_manager()):
        return redirect('dashboard')
    
    blocks = HostelBlock.objects.all()
    if request.method == 'POST':
        block_id = request.POST.get('block')
        room_number = request.POST.get('room_number')
        room_type = request.POST.get('room_type')
        capacity = request.POST.get('capacity')
        price = request.POST.get('price')
        
        block = HostelBlock.objects.get(id=block_id)
        Room.objects.create(
            block=block,
            room_number=room_number,
            room_type=room_type,
            capacity=capacity,
            price_per_semester=price
        )
        messages.success(request, f'Room {room_number} added successfully!')
        return redirect('hostel_list')
        
    return render(request, 'core/add_room.html', {'blocks': blocks})

@login_required
def add_staff(request):
    if not request.user.is_admin():
        return redirect('dashboard')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')
        
        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )
        messages.success(request, f'Staff member {username} created successfully!')
        return redirect('student_list')
        
    return render(request, 'core/add_staff.html')

@login_required
def notifications(request):
    """Display notifications for the current user (admin/manager)."""
    if not (request.user.is_admin() or request.user.is_manager()):
        return redirect('dashboard')
    
    user_notifications = request.user.notifications.all().order_by('-created_at')
    unread_count = request.user.notifications.filter(is_read=False).count()
    
    return render(request, 'core/notifications.html', {
        'notifications': user_notifications,
        'unread_count': unread_count
    })

@login_required
def mark_notification_as_read(request, notification_id):
    """Mark a single notification as read."""
    notification = Notification.objects.get(id=notification_id, user=request.user)
    notification.is_read = True
    notification.save()
    
    return redirect('notifications')

@login_required
def mark_all_notifications_as_read(request):
    """Mark all notifications as read."""
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return redirect('notifications')
