from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_payment_confirmation_email(order_id, user_email, amount):
    subject = f"Payment Confirmed - Order ID {order_id}"
    message = f"""
    Hi there!
    
    Your payment has been successfully confirmed.
    
    Order ID: {order_id}
    Amount Paid: ${amount}
    
    Thanks you for your Order!
    """
    
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[user_email],
        fail_silently=False,
    )