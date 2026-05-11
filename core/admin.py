from django.contrib import admin
from hostels.models import HostelBlock, Room
from bookings.models import Booking, Allocation
from payments.models import Payment
from complaints.models import Complaint
from core.models import Announcement, Visitor, Notification

admin.site.register(HostelBlock)
admin.site.register(Room)
admin.site.register(Booking)
admin.site.register(Allocation)
admin.site.register(Payment)
admin.site.register(Complaint)
admin.site.register(Announcement)
admin.site.register(Visitor)
admin.site.register(Notification)
