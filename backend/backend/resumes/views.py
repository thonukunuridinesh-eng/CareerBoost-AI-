from django.http import FileResponse
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from PyPDF2 import PdfReader
from .models import Resume, ATSCheck
from .serializers import ResumeSerializer, ATSCheckSerializer
from careerboost.pdf_utils import simple_pdf
from careerboost.ai import ask_ai

class ResumeViewSet(viewsets.ModelViewSet):
    serializer_class = ResumeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Resume.objects.filter(user=self.request.user).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def download_resume(request, pk):
    resume = Resume.objects.get(pk=pk, user=request.user)
    lines = [
        f"Name: {resume.full_name}",
        f"Email: {resume.email}",
        f"Phone: {resume.phone}",
        "",
        "Summary:",
        resume.summary,
        "",
        f"Skills: {', '.join(resume.skills)}",
        "",
        "Education:",
        *[str(item) for item in resume.education],
        "",
        "Projects:",
        *[str(item) for item in resume.projects],
        "",
        "Experience:",
        *[str(item) for item in resume.experience],
    ]
    pdf_buffer = simple_pdf(f"{resume.full_name} - Resume", lines)
    return FileResponse(pdf_buffer, as_attachment=True, filename="careerboost_resume.pdf")

def extract_pdf_text(uploaded_file):
    try:
        reader = PdfReader(uploaded_file)
        return " ".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        return ""

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def ats_check(request):
    serializer = ATSCheckSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    job_description = serializer.validated_data["job_description"]
    resume_file = serializer.validated_data.get("resume_file")
    resume_text = extract_pdf_text(resume_file) if resume_file else ""

    jd_words = set(job_description.lower().replace(",", " ").split())
    resume_words = set(resume_text.lower().replace(",", " ").split())
    important_words = {w for w in jd_words if len(w) > 3}

    matched = important_words.intersection(resume_words)
    missing = list(important_words - resume_words)[:20]
    score = int((len(matched) / max(len(important_words), 1)) * 100)

    prompt = f"Resume text: {resume_text[:2000]}\nJob description: {job_description[:2000]}\nGive ATS improvement suggestions."
    suggestions = ask_ai(prompt)

    ats = serializer.save(
        user=request.user,
        score=min(score, 100),
        missing_skills=missing,
        suggestions=suggestions,
    )
    return Response(ATSCheckSerializer(ats).data, status=status.HTTP_201_CREATED)
