from django.conf import settings
from django.db import models

class CodingQuestion(models.Model):
    DIFFICULTIES = [("Easy", "Easy"), ("Medium", "Medium"), ("Hard", "Hard")]
    title = models.CharField(max_length=150)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=DIFFICULTIES)
    sample_input = models.TextField(blank=True)
    sample_output = models.TextField(blank=True)
    tags = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title

class CodingSubmission(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    question = models.ForeignKey(CodingQuestion, on_delete=models.CASCADE)
    code = models.TextField()
    language = models.CharField(max_length=50, default="Python")
    is_solved = models.BooleanField(default=False)
    feedback = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
