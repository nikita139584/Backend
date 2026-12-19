from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .content import get_site_content
from .serializers import ContactMessageSerializer


@api_view(["GET"])
@permission_classes([AllowAny])
def site_content(request):
    """Return the landing page content as a stable JSON contract."""
    return Response(get_site_content())


@api_view(["POST"])
@permission_classes([AllowAny])
def create_contact_message(request):
    serializer = ContactMessageSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            {"detail": "Спасибо! Сообщение отправлено."},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
