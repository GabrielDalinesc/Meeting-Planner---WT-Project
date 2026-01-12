from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'user', 'status', 'date', 'start_time', 'end_time']
    list_filter = ['status', 'date', 'room']
    search_fields = ['room__name', 'user__username', 'purpose']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Booking Information', {
            'fields': ('room', 'user', 'purpose', 'status')
        }),
        ('Time Details', {
            'fields': ('date', 'start_time', 'end_time')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
