from rest_framework.decorators import api_view, permission_classes
from rest_framework import permissions, status
from rest_framework.response import Response
from .models import InterviewSession
from .serializers import InterviewSessionSerializer
from careerboost.ai import ask_ai

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def start_interview(request):
    interview_type = request.data.get("interview_type", "HR")
    topic = request.data.get("topic", "Python Full Stack")
    prompt = f"Ask one {interview_type} interview question for a fresher on {topic}. Return only the question."
    question = ask_ai(prompt)

    session = InterviewSession.objects.create(
        user=request.user,
        interview_type=interview_type,
        topic=topic,
        question=question,
    )
    return Response(InterviewSessionSerializer(session).data, status=status.HTTP_201_CREATED)

@api_view(["POST"])
@permission_classes([permissions.IsAuthenticated])
def answer_interview(request, pk):
    session = InterviewSession.objects.get(pk=pk, user=request.user)
    answer = request.data.get("answer", "")
    prompt = f"Question: {session.question}\nAnswer: {answer}\nGive feedback and score out of 100."
    feedback = ask_ai(prompt)

    # Simple demo score. In production, parse AI score safely.
    session.answer = answer
    session.feedback = feedback
    session.score = 75 if len(answer.split()) > 20 else 55
    session.save()
    return Response(InterviewSessionSerializer(session).data)

@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def interview_history(request):
    sessions = InterviewSession.objects.filter(user=request.user).order_by("-created_at")
    return Response(InterviewSessionSerializer(sessions, many=True).data)
