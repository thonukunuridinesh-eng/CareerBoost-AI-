from django.http import FileResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions
from rest_framework.response import Response
from .models import Certificate
from .serializers import CertificateSerializer
from careerboost.pdf_utils import simple_pdf

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def generate_certificate(request):
    title = request.data.get("title", "CareerBoost AI Completion Certificate")
    description = request.data.get("description", "Successfully completed placement preparation activities.")
    cert = Certificate.objects.create(user=request.user, title=title, description=description)
    return Response(CertificateSerializer(cert).data)

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def download_certificate(request, pk):
    cert = Certificate.objects.get(pk=pk, user=request.user)
    lines = [
        "Certificate of Completion",
        f"This is awarded to {request.user.get_full_name() or request.user.username}",
        cert.description,
        f"Issued on: {cert.issued_at.strftime('%d %B %Y')}",
        "CareerBoost AI",
    ]
    buffer = simple_pdf(cert.title, lines)
    return FileResponse(buffer, as_attachment=True, filename="careerboost_certificate.pdf")
