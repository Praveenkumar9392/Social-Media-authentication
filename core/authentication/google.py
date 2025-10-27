from google.oauth2 import id_token
from google.auth.transport import requests
from django.conf import settings
from rest_framework.exceptions import AuthenticationFailed

class GoogleAuth:
    @staticmethod
    def verify_token(token):
        try:
            idinfo = id_token.verify_oauth2_token(
                token, requests.Request(), settings.GOOGLE_CLIENT_ID)
            
            if 'accounts.google.com' in idinfo['iss']:
                return idinfo
                
            raise AuthenticationFailed('Invalid issuer')
            
        except ValueError:
            raise AuthenticationFailed('Invalid token')
