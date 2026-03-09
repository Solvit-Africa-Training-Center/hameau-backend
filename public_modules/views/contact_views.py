from rest_framework import generics
from rest_framework.permissions import BasePermission,AllowAny
from drf_spectacular.utils import extend_schema

from public_modules.serializers.contact_serializers import ContactMessageSerializer


@extend_schema(tags=["Public Modules"])
class ContactMessageCreateView(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer
    permission_classes = [BasePermission]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return super().get_permissions()
