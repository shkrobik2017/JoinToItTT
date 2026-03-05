from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class UserRegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):

        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
            type="user"
        )

class AdminCreateUserSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password", "type"]

    def create(self, validated_data):

        return User.objects.create_user(**validated_data)


class MeSerializer(serializers.ModelSerializer):

    class Meta:
        from users.models import User

        model = User
        fields = [
            "username",
            "email",
            "type"
        ]