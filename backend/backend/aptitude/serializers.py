from rest_framework import serializers
from .models import AptitudeQuestion, AptitudeResult

class AptitudeQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AptitudeQuestion
        exclude = ["correct_option"]

class AptitudeResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AptitudeResult
        fields = "__all__"
        read_only_fields = ["user", "total_questions", "correct_answers", "score_percentage", "created_at"]
