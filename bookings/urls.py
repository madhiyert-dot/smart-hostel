from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:room_id>/', views.apply_room, name='apply_room'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('admin-list/', views.admin_booking_list, name='admin_booking_list'),
    path('approve/<int:booking_id>/', views.approve_booking, name='approve_booking'),
    path('reject/<int:booking_id>/', views.reject_booking, name='reject_booking'),
]
