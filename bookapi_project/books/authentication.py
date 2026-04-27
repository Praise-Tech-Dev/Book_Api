from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.exceptions import AuthenticationFailed
from bson import ObjectId
from django.contrib.auth import get_user_model

User = get_user_model()

class MongoJWTAuthentication(JWTAuthentication):
    def get_user(self, validated_token):
        user_id = validated_token.get('user_id')

        if user_id is None:
            raise AuthenticationFailed('Token contained no user_id')

        try:
            return User.objects.get(id=ObjectId(user_id))
        except Exception:
            raise AuthenticationFailed('User not found')