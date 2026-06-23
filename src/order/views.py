from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from django.views.decorators.vary import vary_on_cookie, vary_on_headers
from django.shortcuts import render
from rest_framework import generics, viewsets
from .serializers import OrderSerializer, OrderCreateSerializer
from .models import Order
# Create your views here.

class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    queryset = Order.objects.prefetch_related("order_items__product").select_related("user").all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        
        if self.action == "create" or self.action == "update" or self.action == "partial_update":
            return OrderCreateSerializer
        return super().get_serializer_class()
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user) 
    
    def get_queryset(self):
        import time
        time.sleep(3)
        
        qs = super().get_queryset()
        if not self.request.user.is_staff:
            qs = qs.filter(user=self.request.user)
            
        return qs
    
    @method_decorator(cache_page(60 * 2 , key_prefix="order_list"))
    @method_decorator(vary_on_cookie)
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
