from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions
from rest_framework.response import Response
from .models import AptitudeQuestion, AptitudeResult
from .serializers import AptitudeQuestionSerializer, AptitudeResultSerializer

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def aptitude_questions(request):
    questions = AptitudeQuestion.objects.all().order_by("?")[:10]
    return Response(AptitudeQuestionSerializer(questions, many=True).data)

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def submit_aptitude(request):
    # Expected format: {"answers": [{"question_id": 1, "selected": "A"}]}
    answers = request.data.get("answers", [])
    correct = 0

    for item in answers:
        try:
            question = AptitudeQuestion.objects.get(id=item["question_id"])
            if question.correct_option == item.get("selected"):
                correct += 1
        except AptitudeQuestion.DoesNotExist:
            pass

    total = len(answers)
    percentage = (correct / total * 100) if total else 0

    result = AptitudeResult.objects.create(
        user=request.user,
        total_questions=total,
        correct_answers=correct,
        score_percentage=percentage,
    )
    return Response(AptitudeResultSerializer(result).data)
