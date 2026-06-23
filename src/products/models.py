from django.db import models
# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    quantity = models.PositiveIntegerField()
    description = models.TextField()
    
    @property
    def is_stock(self):
        return self.quantity>0
    def __str__(self):
        return self.name