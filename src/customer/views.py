from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken, TokenError
from django.contrib.auth import authenticate
from .utils import get_token_for_user
from .serializers import RegisterSerializer, LoginSerializer, LogoutSerializer
from .models import Customer
# Create your views here.
class RegisterApiView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "Successfully Account Created"},
                status=status.HTTP_201_CREATED
            )
                
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginApiView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    
    def post(self, request, *args, **kargs):
        
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        
        user = serializer.validated_data["user"]
        tokens = get_token_for_user(user)
        
        return Response({
            "message":"Login Successfully.", "tokens":tokens}
                        , status=status.HTTP_200_OK)

class LogoutApiView(generics.GenericAPIView):
    serializer_class = LogoutSerializer
    permission_classes=[IsAuthenticated]
    def post(self, request):
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            refresh_token = serializer.validated_data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(
                {"message":"Logout Successfully"},
                status=status.HTTP_200_OK
            )

        except TokenError:
            return Response(
                {"error":"invalid token"},
                status=status.HTTP_400_BAD_REQUEST
            )
    
