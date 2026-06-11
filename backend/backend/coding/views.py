from rest_framework import generics, permissions
from .models import CodingQuestion, CodingSubmission
from .serializers import CodingQuestionSerializer, CodingSubmissionSerializer

class CodingQuestionListView(generics.ListAPIView):
    queryset = CodingQuestion.objects.all().order_by("id")
    serializer_class = CodingQuestionSerializer

class CodingSubmissionCreateView(generics.CreateAPIView):
    serializer_class = CodingSubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        code = self.request.data.get("code", "")
        # Demo validation: mark solved if user submitted meaningful code.
        is_solved = len(code.strip()) > 20
        feedback = "Submitted successfully. Improve edge case handling." if is_solved else "Code is too short."
        serializer.save(user=self.request.user, is_solved=is_solved, feedback=feedback)
