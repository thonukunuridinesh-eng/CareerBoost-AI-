from django.conf import settings
from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=120)
    location = models.CharField(max_length=120)
    required_skills = models.CharField(max_length=300)
    apply_link = models.URLField(blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} - {self.company}"

class AppliedJob(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default="Applied")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "job")
