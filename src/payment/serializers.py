from rest_framework import serializers
from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):
    order_id = serializers.UUIDField(source='order.order_id')
    
    class Meta:
        model = Payment
        fields = ["order_id", "stripe_payment_intent_id", "amount", "status", "created_at"]
        read_only_fields = fields