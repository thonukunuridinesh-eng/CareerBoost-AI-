from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ResumeViewSet, download_resume, ats_check

router = DefaultRouter()
router.register("", ResumeViewSet, basename="resumes")

urlpatterns = [
    path("ats-check/", ats_check),
    path("<int:pk>/download/", download_resume),
    path("", include(router.urls)),
]
