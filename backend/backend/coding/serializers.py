from rest_framework import serializers
from .models import CodingQuestion, CodingSubmission

class CodingQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = CodingQuestion
        fields = "__all__"

class CodingSubmissionSerializer(serializers.ModelSerializer):
    question_title = serializers.CharField(source="question.title", read_only=True)

    class Meta:
        model = CodingSubmission
        fields = "__all__"
        read_only_fields = ["user", "is_solved", "feedback", "submitted_at"]
