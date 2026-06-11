from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "college", "branch", "graduation_year")
    search_fields = ("user__username", "college", "skills")
