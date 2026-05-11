from django.db import models
from django.conf import settings
from hostels.models import Room

class Booking(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('CANCELLED', 'Cancelled'),
    )
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    application_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    academic_year = models.CharField(max_length=20) # e.g. 2025/2026
    semester = models.CharField(max_length=10) # e.g. Semester 1

    def __str__(self):
        return f"{self.student.username} - {self.room.room_number} ({self.status})"

class Allocation(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='allocation')
    allocated_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    check_in = models.DateTimeField(null=True, blank=True)
    check_out = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Allocation for {self.booking.student.username}"
