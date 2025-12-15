from django.db import models
from reservations.models import Reservation

class Payment(models.Model):
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    paid_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=50, choices=[('pending','Pending'),('completed','Completed')])

    def __str__(self):
        return f"{self.reservation} - {self.status}"
