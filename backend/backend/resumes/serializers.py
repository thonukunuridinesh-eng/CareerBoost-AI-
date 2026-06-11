from rest_framework import serializers
from .models import Resume, ATSCheck

class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = "__all__"
        read_only_fields = ["user", "created_at"]

class ATSCheckSerializer(serializers.ModelSerializer):
    class Meta:
        model = ATSCheck
        fields = "__all__"
        read_only_fields = ["user", "score", "missing_skills", "suggestions", "created_at"]
