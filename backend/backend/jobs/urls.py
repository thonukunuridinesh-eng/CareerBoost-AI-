from django.urls import path
from .views import JobListView, recommended_jobs, ApplyJobView

urlpatterns = [
    path("", JobListView.as_view()),
    path("recommended/", recommended_jobs),
    path("apply/", ApplyJobView.as_view()),
]
