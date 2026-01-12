from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from rooms.models import Room
from datetime import datetime


class Booking(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    purpose = models.CharField(max_length=255)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date', '-start_time']
        unique_together = ['room', 'date', 'start_time', 'status']

    def __str__(self):
        return f"{self.room.name} - {self.date} {self.start_time} to {self.end_time}"

    def clean(self):
        if self.start_time >= self.end_time:
            raise ValidationError("End time must be after start time.")

        conflicting_bookings = Booking.objects.filter(
            room=self.room,
            date=self.date,
            status='confirmed'
        ).exclude(pk=self.pk)

        for booking in conflicting_bookings:
            if not (self.end_time <= booking.start_time or self.start_time >= booking.end_time):
                raise ValidationError(
                    f"Room is already booked from {booking.start_time} to {booking.end_time} on {booking.date}."
                )

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    @staticmethod
    def check_conflict(room, date, start_time, end_time, exclude_id=None):
        conflicting_bookings = Booking.objects.filter(
            room=room,
            date=date,
            status='confirmed'
        )

        if exclude_id:
            conflicting_bookings = conflicting_bookings.exclude(pk=exclude_id)

        for booking in conflicting_bookings:
            if not (end_time <= booking.start_time or start_time >= booking.end_time):
                return True, booking
        return False, None
