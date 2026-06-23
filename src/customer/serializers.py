from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from .models import Customer
class RegisterSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)
    
    class Meta:
        model = Customer
        fields = ["username", "password1", "password2", "email"]
        
        
    def validate(self, data):
        if data["password1"] != data["password2"]:
            raise serializers.ValidationError("Password is not match")
        return data
    
    def create(self, validated_data):
        return Customer.objects.create_user(
            username = validated_data["username"],
            email = validated_data["email"],
            password = validated_data["password1"]
        )
    
class LoginSerializer(serializers.Serializer):
    username= serializers.CharField()
    password = serializers.CharField(write_only=True)
    
    def validate(self, data):
        user = authenticate(username=data["username"], password=data["password"])
        if not user:
            raise AuthenticationFailed("Invalid credentials")
        
        data["user"] = user
        return data

class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField(write_only=True)