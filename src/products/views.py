from django.shortcuts import render
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .serializers import ProductSerializer
from .models import Products
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
# Create your views here.

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Products.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    
    @method_decorator(cache_page(60*5))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    def get_queryset(self):
        import time
        time.sleep(3)
        qs = super().get_queryset()
        
        if not self.request.user.is_staff:
            qs = qs.filter(user=self.request.user)
            
        return qs