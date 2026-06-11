from rest_framework import serializers
from .models import Job, AppliedJob

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = "__all__"

class AppliedJobSerializer(serializers.ModelSerializer):
    job_detail = JobSerializer(source="job", read_only=True)

    class Meta:
        model = AppliedJob
        fields = "__all__"
        read_only_fields = ["user", "applied_at"]
