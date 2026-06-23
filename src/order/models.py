from django.db import models
from django.conf import settings
import uuid
from products.models import Products
from django.db.models import F, Sum
# Create your models here.
class Order(models.Model):
    
    class STATUS(models.TextChoices):
        PENDING = "Pending"
        CONFIRM = "Confirm"
        CENCELLED = "Cencelled"
    
    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS.choices, default=STATUS.PENDING)
    products = models.ManyToManyField(Products, through='OrderItem', related_name="orders")
    
    @property
    def total_amount(self):
        result = self.order_items.aggregate(total=Sum(F('product__price') * F('quantity')))
        return result['total'] or 0
    
    def __str__(self):
        return f"Order: {self.order_id} by {self.user.username}"
    

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="order_items")
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    
    @property
    def item_subtotal(self):
        return self.product.price*self.quantity
    
    def __str__(self):
        return f"{self.quantity} {self.product.name} in Order {self.order.order_id}"