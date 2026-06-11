from django.urls import path
from .views import aptitude_questions, submit_aptitude

urlpatterns = [
    path("questions/", aptitude_questions),
    path("submit/", submit_aptitude),
]
