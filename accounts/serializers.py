from rest_framework import serializers
from . models import User
from django.contrib.auth import password_validation


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(max_length=68, min_length=6, write_only=True)
    confirm_password = serializers.CharField(max_length=68, min_length=6, write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password', 'confirm_password']

    def validate(self, attrs):
        email = attrs.get('email')
        phone = attrs.get('phone')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError('Email already exists')
        
        if User.objects.filter(phone=phone).exists():
            raise serializers.ValidationError('Phone number already exists')
        
        if password is None:
            raise serializers.ValidationError('Password is required')
        
        if confirm_password is None:
            raise serializers.ValidationError('Confirm password is required')
        
        if password != confirm_password:
            raise serializers.ValidationError('Passwords do not match')
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')

        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        user.save()
        return user
    

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'is_customer', 'is_staff_member']


class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_new_password = serializers.CharField(required=True)

    def validate(self, data):
        if data['new_password'] != data['confirm_new_password']:
            raise serializers.ValidationError({"new_password": "New passwords must match."})
        password_validation.validate_password(data['new_password'], self.context['request'].user)
        return data
    