import stripe 
from django.conf import settings
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render
from order.models import Order
from .models import Payment
from .serializers import PaymentSerializer
from .tasks import send_payment_confirmation_email

# Create your views here.

stripe.api_key = settings.STRIPE_SECRET_KEY

class CreatePaymentView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self, request, order_id):
        try:
            order = Order.objects.get(order_id=order_id, user=request.user)
            
        except Order.DoesNotExist:
            return Response({"error": "Order not found"}, status=status.HTTP_404_NOT_FOUND)
        if hasattr(order, "payment") and order.payment.status == Payment.STATUS.SUCCESS:
            return Response({"error": "Order already paid"}, status=status.HTTP_400_BAD_REQUEST)
        amount_in_cents = int(order.total_amount * 100)
        
        try:
            intent = stripe.PaymentIntent.create(
                amount = amount_in_cents,
                currency = "usd", 
                automatic_payment_methods={
                    "enabled": True,
                    "allow_redirects": "never", 
                },
                metadata={
                    "order_id": str(order.order_id),
                    "user_id": str(request.user.id),
                },
            )
        except stripe.error.StripeError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        
        payment, _ = Payment.objects.update_or_create(
            order = order,
            defaults = {
                "stripe_payment_intent_id": intent["id"],
                "amount": order.total_amount,
                "status": Payment.STATUS.PENDING
            },
        )
        
        serializer = PaymentSerializer(payment)
        return Response({
            "payment": serializer.data,
            "client_secret": intent["client_secret"],
        })
        
class StripeWebhookView(APIView):
    authentication_classes = []
    permission_classes = []   
    
    def post(self, request):
        payload = request.body
        sig_header =  request.META.get("HTTP_STRIPE_SIGNATURE")
        
        try:
            event = stripe.Webhook.construct_event(
                payload, sig_header, settings.STRIPE_WEBHOOK_SECRET
            )
        except (ValueError, stripe.error.SignatureVerificationError):
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        if event["type"] == "payment_intent.succeeded":
            self._handle_success(event["data"]["object"])
            
        elif event["type"] == "payment_intent.payment_failed":
            self._handle_failure(event["data"]["object"])
        
        return Response({"status": "ok"})
    
    def _handle_success(self, intent):
        try:
            with transaction.atomic():
                payment = Payment.objects.get(stripe_payment_intent_id=intent["id"])
                payment.status = Payment.STATUS.SUCCESS
                payment.save()
                payment.order.status = Order.STATUS.CONFIRM
                payment.order.save()
            send_payment_confirmation_email.delay(
                order_id=str(payment.order.order_id),
                user_email=payment.order.user.email,
                amount=payment.amount
            )
        except Payment.DoesNotExist:
            pass
        
    def _handle_failure(self, intent):
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=intent["id"])
            payment.status = Payment.STATUS.FAILED
            payment.save()
        except Payment.DoesNotExist:
            pass