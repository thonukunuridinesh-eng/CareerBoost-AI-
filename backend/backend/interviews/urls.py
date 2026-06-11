from django.urls import path
from .views import start_interview, answer_interview, interview_history

urlpatterns = [
    path("start/", start_interview),
    path("<int:pk>/answer/", answer_interview),
    path("history/", interview_history),
]
