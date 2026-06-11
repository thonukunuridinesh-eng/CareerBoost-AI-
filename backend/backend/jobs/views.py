from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Job, AppliedJob
from .serializers import JobSerializer, AppliedJobSerializer

class JobListView(generics.ListAPIView):
    queryset = Job.objects.all().order_by("id")
    serializer_class = JobSerializer

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def recommended_jobs(request):
    user_skills = set(request.user.profile.skills.lower().replace(",", " ").split())
    jobs = Job.objects.all()
    scored_jobs = []

    for job in jobs:
        job_skills = set(job.required_skills.lower().replace(",", " ").split())
        match_count = len(user_skills.intersection(job_skills))
        if match_count > 0:
            scored_jobs.append((match_count, job))

    scored_jobs.sort(key=lambda item: item[0], reverse=True)
    recommended = [job for _, job in scored_jobs] or list(jobs[:5])
    return Response(JobSerializer(recommended, many=True).data)

class ApplyJobView(generics.CreateAPIView):
    serializer_class = AppliedJobSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
