from rest_framework import status
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from django.db import transaction
from rest_framework import generics
from rest_framework.views import APIView
from .serilizers import UserCreateSerilizer
from rest_framework.permissions import IsAuthenticated
from rest_framework.authtoken.views import ObtainAuthToken
from django.contrib.auth import authenticate


class CreateUser(generics.CreateAPIView):
        queryset = User.objects.all()
        serializer_class = UserCreateSerilizer
        def create(self, request, *args, **kwargs):
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)

            with transaction.atomic():
                data = serializer.validated_data
                user = User.objects.create_user(
                    username=data['username'],
                    password=data['password'],
                    email=data.get('email', '')
                )
                token = Token.objects.create(user=user)
                return Response({
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "token": token.key
                }, status=status.HTTP_201_CREATED)
        




class LogoutUser(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, *args, **kwargs):
        token = request.auth
        if token:
            token.delete()
        return Response({"detail": "Logged out successfully."})
    


class EmailLoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({"error": "Email and password required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"error": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)

        user = authenticate(username=user_obj.username, password=password)
        if not user:
            return Response({"error": "Invalid email or password"}, status=status.HTTP_401_UNAUTHORIZED)

        token, created = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key,
            "user_id": user.id,
            "email": user.email
        })
   

