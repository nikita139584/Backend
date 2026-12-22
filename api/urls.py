from django.urls import path
from .views import (
    create_contact_message,
    create_text_submission,
    site_content,
    upload_file_view,
)

urlpatterns = [
    path("content/", site_content, name="site-content"),
    path("contact/", create_contact_message, name="create-contact-message"),
    path("text/", create_text_submission, name="create-text-submission"),
    path("files/", upload_file_view, name="upload-file"),
]
