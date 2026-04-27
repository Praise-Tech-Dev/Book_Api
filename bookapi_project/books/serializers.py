from rest_framework import serializers
from .models import Book
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    # manual conversion of ID to string 
    id = serializers.SerializerMethodField()
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        # extra_kwargs = {'password': {'write_only': True}}
        
    def get_id(self, obj):
        # Converts the MongoDB ObjectId into a standard string for the token
        return str(obj.id)
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )

        return user 

class BookSerializer(serializers.ModelSerializer):
    # treat id as string 
    id = serializers.CharField(read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Book
        fields = [
            'id', 'title', 'author', 'isbn', 'published_date', 'pages', 'description', 'created_by', 'created_by_username', 'created_at', 'updated_at'
        ]

        read_only_fields = ['created_by', 'created_at', 'updated_at']