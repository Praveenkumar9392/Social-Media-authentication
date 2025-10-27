from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .serializers import GoogleAuthSerializer, UserSerializer
from .google import GoogleAuth
from .models import User
from django.contrib.auth import get_user_model

class GoogleLoginView(APIView):
    permission_classes = [AllowAny]
    serializer_class = GoogleAuthSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        auth_token = serializer.validated_data['auth_token']
        user_data = GoogleAuth.verify_token(auth_token)
        
        # Get or create user
        user, created = User.objects.get_or_create(
            email=user_data['email'],
            defaults={
                'username': user_data['email'],
                'first_name': user_data.get('given_name', ''),
                'last_name': user_data.get('family_name', ''),
                'auth_provider': 'google'
            }
        )
        
        serializer = UserSerializer(user)
        return Response(serializer.data)
