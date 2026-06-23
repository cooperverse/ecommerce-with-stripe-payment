from django.db import models
from order.models import Order
# Create your models here.

class Payment(models.Model):
    class STATUS(models.TextChoices):
        PENDING = "Pending"
        SUCCESS = "Success"
        FAILED = "Failed"

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="payment")
    stripe_payment_intent_id = models.CharField(max_length=255, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS.choices, default=STATUS.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    