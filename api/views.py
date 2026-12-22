from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .content import get_site_content
from .serializers import ContactMessageSerializer, TextSubmissionSerializer
from .text_storage import save_text_submission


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


@api_view(["POST"])
@permission_classes([AllowAny])
def create_text_submission(request):
    """Save plain text submitted by the frontend to a JSON file."""
    serializer = TextSubmissionSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    try:
        submission = save_text_submission(serializer.validated_data["text"])
    except (OSError, ValueError):
        return Response(
            {"detail": "Не удалось сохранить текст на сервере."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    return Response(
        {
            "detail": "Текст сохранён в JSON-файл.",
            "id": submission["id"],
        },
        status=status.HTTP_201_CREATED,
    )
