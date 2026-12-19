from django.urls import path
from .views import create_contact_message, site_content

urlpatterns = [
    path("content/", site_content, name="site-content"),
    path("contact/", create_contact_message, name="create-contact-message"),
]
