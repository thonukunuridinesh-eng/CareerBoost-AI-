from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions
from rest_framework.response import Response
from resumes.models import ATSCheck
from interviews.models import InterviewSession
from coding.models import CodingSubmission
from aptitude.models import AptitudeResult
from jobs.models import AppliedJob

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def summary(request):
    user = request.user
    latest_ats = ATSCheck.objects.filter(user=user).order_by("-created_at").first()
    latest_interview = InterviewSession.objects.filter(user=user).order_by("-created_at").first()

    return Response({
        "tests_attempted": AptitudeResult.objects.filter(user=user).count(),
        "coding_solved": CodingSubmission.objects.filter(user=user, is_solved=True).count(),
        "latest_ats_score": latest_ats.score if latest_ats else 0,
        "latest_interview_score": latest_interview.score if latest_interview else 0,
        "jobs_applied": AppliedJob.objects.filter(user=user).count(),
        "ats_history": list(ATSCheck.objects.filter(user=user).values("score", "created_at")),
        "aptitude_history": list(AptitudeResult.objects.filter(user=user).values("score_percentage", "created_at")),
    })
