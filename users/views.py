from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny

from users.models import User
from users.serializers import (
    UserRegisterSerializer,
    AdminCreateUserSerializer
)
from registrations.permissions import IsAdminUserType
from rest_framework.views import APIView
from rest_framework.response import Response

from users.serializers import MeSerializer


class RegisterUserView(generics.CreateAPIView):

    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny]
    authentication_classes = []


class AdminCreateUserView(generics.CreateAPIView):

    queryset = User.objects.all()
    serializer_class = AdminCreateUserSerializer
    permission_classes = [IsAuthenticated, IsAdminUserType]

class MeView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        serializer = MeSerializer(request.user)

        return Response(serializer.data)