from django.contrib import admin
from .models import Room, Equipment


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'capacity', 'location', 'created_at']
    list_filter = ['capacity', 'created_at']
    search_fields = ['name', 'location']
    filter_horizontal = ['equipment']
    readonly_fields = ['created_at', 'updated_at']
