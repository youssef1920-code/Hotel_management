from django.db import models

class Hotel(models.Model):
    name = models.CharField(max_length=200)
    address = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to='hotels/')

    def __str__(self):
        return self.name

class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    capacity = models.PositiveIntegerField()
    image = models.ImageField(upload_to='rooms/')

    def __str__(self):
        return f"{self.name} - {self.hotel.name}"
