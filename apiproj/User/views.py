from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from datetime import timedelta
from django.contrib.auth.models import User
from User.serilaizers import UserSerializer,roleSerializer,LoginSerializer
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.authentication import TokenAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from User.models import CustomUser,Role
from .permissions import IsAdminPermission

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [AllowAny]

class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.all()
    serializer_class = roleSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAdminPermission]

class LoginViewSet(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data

        refresh = RefreshToken.for_user(user)
        access_token = refresh.access_token

        # If remember_me = False → shorter session
        if not request.data.get('remember_me', False):
            access_token.set_exp(lifetime=timedelta(hours=1))

        return Response({
            'refresh': str(refresh),
            'access': str(access_token),
        })