from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

@api_view(["GET"])
@permission_classes([AllowAny])
def health_check(request):
    return Response({"message": "CareerBoost AI backend is running"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/health/", health_check),
    path("api/auth/", include("accounts.urls")),
    path("api/resumes/", include("resumes.urls")),
    path("api/interviews/", include("interviews.urls")),
    path("api/coding/", include("coding.urls")),
    path("api/aptitude/", include("aptitude.urls")),
    path("api/jobs/", include("jobs.urls")),
    path("api/dashboard/", include("dashboard.urls")),
    path("api/certificates/", include("certificates.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
