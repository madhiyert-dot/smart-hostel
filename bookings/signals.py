from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Booking
from core.models import Notification
from accounts.models import User

@receiver(post_save, sender=Booking)
def notify_admin_on_booking(sender, instance, created, **kwargs):
    """Send notifications to admin and managers when a new booking is created."""
    if not created:
        return
    
    # Get all admins and managers
    admins_and_managers = User.objects.filter(
        role__in=['ADMIN', 'MANAGER']
    ) | User.objects.filter(is_superuser=True)
    
    # Create notification for each admin and manager
    for admin in admins_and_managers:
        notification_title = "New Room Booking Application"
        notification_message = (
            f"Student '{instance.student.get_full_name()}' "
            f"(Username: {instance.student.username}) "
            f"has applied for {instance.room.block.name} - Room {instance.room.room_number} "
            f"for {instance.academic_year}, {instance.semester}."
        )
        
        Notification.objects.create(
            user=admin,
            title=notification_title,
            message=notification_message
        )
