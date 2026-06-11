from django.urls import path
from .views import CodingQuestionListView, CodingSubmissionCreateView

urlpatterns = [
    path("questions/", CodingQuestionListView.as_view()),
    path("submissions/", CodingSubmissionCreateView.as_view()),
]
