from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('booking/create/', views.create_booking, name='create_booking'),
    path('booking/<int:booking_id>/edit/', views.edit_booking, name='edit_booking'),
    path('booking/<int:booking_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('admin/bookings/', views.admin_bookings, name='admin_bookings'),
    path('admin/booking/<int:booking_id>/delete/', views.admin_delete_booking, name='admin_delete_booking'),
]
