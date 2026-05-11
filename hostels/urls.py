from django.urls import path
from . import views

urlpatterns = [
    path('', views.hostel_list, name='hostel_list'),
    path('block/<int:block_id>/', views.room_list, name='room_list'),
]
