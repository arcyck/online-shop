from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import generics, status
from django.contrib.auth.models import User as AuthUser
from users.serializer import AuthUserSerializer
from rest_framework.authtoken.models import Token

class UserRegistration(generics.CreateAPIView):
    queryset = AuthUser.objects.all()
    serializer_class = AuthUserSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data['email']
        user_bool = self.queryset.filter(email=email).exists()
        if user_bool:
            return Response({'error': 'account already exists'}, status=status.HTTP_400_BAD_REQUEST)
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        content = {
            'token': token.key
        }
        return Response(content)
