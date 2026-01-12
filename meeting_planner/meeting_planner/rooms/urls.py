from django.urls import path
from . import views

urlpatterns = [
    path('', views.room_list, name='room_list'),
    path('<int:room_id>/', views.room_detail, name='room_detail'),
    path('admin/rooms/', views.admin_room_list, name='admin_room_list'),
    path('admin/rooms/create/', views.admin_room_create, name='admin_room_create'),
    path('admin/rooms/<int:room_id>/edit/', views.admin_room_update, name='admin_room_update'),
    path('admin/rooms/<int:room_id>/delete/', views.admin_room_delete, name='admin_room_delete'),
]
