from django.conf import settings
from rest_framework import serializers
from .models import ContactMessage


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["id", "name", "email", "message", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Укажи имя не короче 2 символов.")
        return value

    def validate_message(self, value):
        value = value.strip()
        if len(value) < 10:
            raise serializers.ValidationError("Сообщение должно содержать минимум 10 символов.")
        return value


class TextSubmissionSerializer(serializers.Serializer):
    text = serializers.CharField(
        max_length=10000,
        allow_blank=False,
        trim_whitespace=True,
    )


class FileUploadSerializer(serializers.Serializer):
    file = serializers.FileField(max_length=255)

    def validate_file(self, value):
        if value.size > settings.MAX_UPLOAD_SIZE:
            limit_mb = settings.MAX_UPLOAD_SIZE // (1024 * 1024)
            raise serializers.ValidationError(f"Файл больше {limit_mb} МБ.")
        return value
