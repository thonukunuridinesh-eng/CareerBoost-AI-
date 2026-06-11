from django.urls import path
from .views import generate_certificate, download_certificate

urlpatterns = [
    path("generate/", generate_certificate),
    path("<int:pk>/download/", download_certificate),
]
