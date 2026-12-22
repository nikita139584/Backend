import logging

from azure.core.exceptions import AzureError
from django.db import DatabaseError
from rest_framework import status
from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .blob_storage import BlobStorageNotConfigured, delete_file, upload_file
from .content import get_site_content
from .models import UploadedFile
from .serializers import (
    ContactMessageSerializer,
    FileUploadSerializer,
    TextSubmissionSerializer,
)
from .text_storage import save_text_submission

logger = logging.getLogger(__name__)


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


@api_view(["POST"])
@permission_classes([AllowAny])
@parser_classes([MultiPartParser])
def upload_file_view(request):
    """Upload a file to Azure Blob Storage and save its path to the database."""
    serializer = FileUploadSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    file = serializer.validated_data["file"]

    try:
        blob_name, blob_url = upload_file(file)
    except (AzureError, BlobStorageNotConfigured, ValueError):
        logger.exception("Blob upload failed")
        return Response(
            {"detail": "Не удалось загрузить файл в хранилище."},
            status=status.HTTP_502_BAD_GATEWAY,
        )

    try:
        record = UploadedFile.objects.create(original_name=file.name, blob_url=blob_url)
    except DatabaseError:
        logger.exception("Saving the file path failed")
        try:
            delete_file(blob_name)
        except AzureError:
            logger.exception("Could not remove orphaned blob %s", blob_name)
        return Response(
            {"detail": "Не удалось сохранить путь к файлу."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    return Response(
        {
            "detail": "Файл загружен.",
            "id": record.id,
            "name": record.original_name,
            "url": record.blob_url,
        },
        status=status.HTTP_201_CREATED,
    )
