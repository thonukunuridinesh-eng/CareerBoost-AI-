from django.conf import settings
from django.db import models

class AptitudeQuestion(models.Model):
    question = models.TextField()
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    correct_option = models.CharField(max_length=1, choices=[("A","A"),("B","B"),("C","C"),("D","D")])
    category = models.CharField(max_length=100, default="General")

    def __str__(self):
        return self.question[:50]

class AptitudeResult(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total_questions = models.PositiveIntegerField()
    correct_answers = models.PositiveIntegerField()
    score_percentage = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
