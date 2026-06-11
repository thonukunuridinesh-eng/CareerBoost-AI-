from django.core.management.base import BaseCommand
from coding.models import CodingQuestion
from aptitude.models import AptitudeQuestion
from jobs.models import Job

class Command(BaseCommand):
    help = "Adds sample coding questions, aptitude questions, and jobs"

    def handle(self, *args, **kwargs):
        coding_questions = [
            {
                "title": "Reverse a String",
                "description": "Write a Python program to reverse a string.",
                "difficulty": "Easy",
                "sample_input": "hello",
                "sample_output": "olleh",
                "tags": "string,python",
            },
            {
                "title": "Two Sum",
                "description": "Find two numbers in a list that add up to target.",
                "difficulty": "Medium",
                "sample_input": "[2,7,11,15], target=9",
                "sample_output": "[0,1]",
                "tags": "array,hashmap",
            },
            {
                "title": "Valid Parentheses",
                "description": "Check whether brackets are balanced.",
                "difficulty": "Easy",
                "sample_input": "()[]{}",
                "sample_output": "True",
                "tags": "stack,string",
            },
        ]

        for item in coding_questions:
            CodingQuestion.objects.get_or_create(title=item["title"], defaults=item)

        aptitude_questions = [
            {
                "question": "If 5x = 20, what is x?",
                "option_a": "2",
                "option_b": "4",
                "option_c": "5",
                "option_d": "10",
                "correct_option": "B",
                "category": "Quantitative",
            },
            {
                "question": "Choose the synonym of 'Rapid'.",
                "option_a": "Slow",
                "option_b": "Fast",
                "option_c": "Weak",
                "option_d": "Late",
                "correct_option": "B",
                "category": "Verbal",
            },
            {
                "question": "What comes next: 2, 4, 8, 16, ?",
                "option_a": "18",
                "option_b": "24",
                "option_c": "32",
                "option_d": "64",
                "correct_option": "C",
                "category": "Reasoning",
            },
        ]

        for item in aptitude_questions:
            AptitudeQuestion.objects.get_or_create(question=item["question"], defaults=item)

        jobs = [
            {
                "title": "Python Full Stack Intern",
                "company": "TechNova",
                "location": "Hyderabad",
                "required_skills": "Python Django React REST API PostgreSQL",
                "apply_link": "https://example.com/apply/python-intern",
                "description": "Intern role for Python full stack freshers.",
            },
            {
                "title": "Django Backend Developer",
                "company": "CodeWorks",
                "location": "Bengaluru",
                "required_skills": "Python Django DRF PostgreSQL Docker",
                "apply_link": "https://example.com/apply/django",
                "description": "Backend role for API development.",
            },
            {
                "title": "React Frontend Intern",
                "company": "StartupHub",
                "location": "Remote",
                "required_skills": "React JavaScript Tailwind API Git",
                "apply_link": "https://example.com/apply/react",
                "description": "Frontend internship for React learners.",
            },
        ]

        for item in jobs:
            Job.objects.get_or_create(title=item["title"], company=item["company"], defaults=item)

        self.stdout.write(self.style.SUCCESS("Sample data added successfully."))
