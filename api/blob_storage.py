from pathlib import Path
from uuid import uuid4

from azure.storage.blob import BlobServiceClient, ContentSettings
from django.conf import settings


class BlobStorageNotConfigured(Exception):
    """AZURE_STORAGE_CONNECTION_STRING or AZURE_STORAGE_CONTAINER is missing."""


def _get_blob_client(blob_name):
    if not settings.AZURE_STORAGE_CONNECTION_STRING or not settings.AZURE_STORAGE_CONTAINER:
        raise BlobStorageNotConfigured
    service = BlobServiceClient.from_connection_string(
        settings.AZURE_STORAGE_CONNECTION_STRING
    )
    return service.get_blob_client(settings.AZURE_STORAGE_CONTAINER, blob_name)


def upload_file(file):
    """Upload a Django file to Azure Blob Storage and return (blob name, URL)."""
    blob_name = f"{uuid4()}{Path(file.name).suffix.lower()}"
    client = _get_blob_client(blob_name)
    client.upload_blob(
        file,
        length=file.size,
        content_settings=ContentSettings(
            content_type=file.content_type or "application/octet-stream"
        ),
    )
    return blob_name, client.url


def delete_file(blob_name):
    _get_blob_client(blob_name).delete_blob()
