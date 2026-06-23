from django.core.signals import request_finished
from django.db.models.signals import post_delete, post_save
from django.core.cache import cache 
from django.dispatch import receiver
from .models import Order


@receiver([post_save, post_delete], sender=Order)
def my_callback(sender, **kwargs):
    print("Request finished!")
    
    cache.delete_pattern('*order_list*')