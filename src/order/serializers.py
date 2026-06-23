from rest_framework.exceptions import ValidationError
from django.db.models import F
from django.db import transaction
from rest_framework import serializers
from .models import Order, OrderItem
class OrderItemSerializer(serializers.ModelSerializer):
    
    product_name = serializers.CharField(source="product.name", read_only=True )
    product_price = serializers.IntegerField(source="product.price", read_only=True)
    class Meta:
        model =  OrderItem
        fields = ["product_name", "product_price", "quantity", "item_subtotal"]
        

class OrderSerializer(serializers.ModelSerializer):
    order_items = OrderItemSerializer(many=True, read_only=True)
    class Meta:
        model = Order
        fields = ["order_id", "status","user","created_at", "order_items", "total_amount"]
        
class OrderCreateSerializer(serializers.ModelSerializer):
    class OrderItemCreateSerializer(serializers.ModelSerializer):
        class Meta:
            model = OrderItem
            fields = ["product" , "quantity"]
    order_items = OrderItemCreateSerializer(many=True)
    order_id = serializers.UUIDField(read_only=True)
    

    class Meta:
        model = Order
        fields = [ "order_id","user", "status", "order_items"]
        extra_kwargs = {
            'user': {'read_only':True}
        }
        
    
    def create(self, validated_data):
        orderitem_data = validated_data.pop("order_items")
        
        with transaction.atomic():
            order = Order.objects.create(**validated_data)

            for order_item in orderitem_data:
                
                product = order_item["product"]
                quantity = order_item["quantity"]
                
                if product.quantity < quantity:
                    raise ValidationError(f"Only {product.quantity} items avaiable for {product.name}")
                product.quantity = F("quantity") - quantity
                product.save(update_fields=["quantity"])
                
                OrderItem.objects.create(order = order, **order_item)
            
        return order
        
    def update(self, instance, validated_data):
        orderitem_data = validated_data.pop("order_items", None)
        
        with transaction.atomic():
            instance =  super().update(instance, validated_data)
            

            if orderitem_data is not None:
                instance.order_items.all().delete()
                
                for item in orderitem_data:
                    OrderItem.objects.create(order=instance, **item)
        
        return instance
    