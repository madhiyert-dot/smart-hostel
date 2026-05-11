from django.db import models

class HostelBlock(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    gender_choice = (
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('MIXED', 'Mixed'),
    )
    gender = models.CharField(max_length=10, choices=gender_choice, default='MIXED')
    total_rooms = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

class Room(models.Model):
    block = models.ForeignKey(HostelBlock, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=20)
    capacity = models.PositiveIntegerField(default=2)
    occupancy = models.PositiveIntegerField(default=0)
    price_per_semester = models.DecimalField(max_digits=10, decimal_places=2)
    is_available = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.occupancy >= self.capacity:
            self.is_available = False
        else:
            self.is_available = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.block.name} - Room {self.room_number}"
