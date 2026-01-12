from django.db import models


class Equipment(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Equipment"


class Room(models.Model):
    CAPACITY_CHOICES = [
        (2, '2 people'),
        (4, '4 people'),
        (6, '6 people'),
        (8, '8 people'),
        (10, '10 people'),
        (15, '15 people'),
        (20, '20+ people'),
    ]

    name = models.CharField(max_length=100)
    capacity = models.IntegerField(choices=CAPACITY_CHOICES)
    description = models.TextField()
    equipment = models.ManyToManyField(Equipment, blank=True)
    location = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} (Capacity: {self.capacity})"

    class Meta:
        ordering = ['name']
