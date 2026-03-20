from django.core.management.base import BaseCommand
from api.models import Student


class Command(BaseCommand):
    help = "Load sample student data into the database"

    def handle(self, *args, **kwargs):
        # Clear existing data
        Student.objects.all().delete()

        students = [
            {
                "roll": 1,
                "name": "Aarav Sharma",
                "city": "Delhi",
                "course": "Computer Science",
                "subjects": {
                    "python": 85,
                    "java": 78,
                    "maths": 92,
                    "english": 70,
                    "dbms": 88,
                },
            },
            {
                "roll": 2,
                "name": "Priya Patel",
                "city": "Mumbai",
                "course": "Information Technology",
                "subjects": {
                    "python": 90,
                    "java": 85,
                    "maths": 75,
                    "english": 80,
                },
            },
            {
                "roll": 3,
                "name": "Rahul Verma",
                "city": "Delhi",
                "course": "Computer Science",
                "subjects": {
                    "python": 55,
                    "java": 60,
                    "maths": 50,
                    "english": 45,
                    "dbms": 58,
                },
            },
            {
                "roll": 4,
                "name": "Sneha Gupta",
                "city": "Bangalore",
                "course": "Electronics",
                "subjects": {
                    "physics": 88,
                    "maths": 95,
                    "circuits": 82,
                },
            },
            {
                "roll": 5,
                "name": "Amit Kumar",
                "city": "Chennai",
                "course": "Information Technology",
                "subjects": {
                    "python": 35,
                    "java": 40,
                    "maths": 38,
                    "english": 30,
                },
            },
            {
                "roll": 6,
                "name": "Neha Singh",
                "city": "Mumbai",
                "course": "Computer Science",
                "subjects": {
                    "python": 92,
                    "java": 88,
                    "maths": 96,
                    "english": 85,
                    "dbms": 90,
                },
            },
            {
                "roll": 7,
                "name": "Vikram Joshi",
                "city": "Pune",
                "course": "Electronics",
                "subjects": {
                    "physics": 65,
                    "maths": 70,
                },
            },
            {
                "roll": 8,
                "name": "Ananya Reddy",
                "city": "Bangalore",
                "course": "Computer Science",
                "subjects": {
                    "python": 75,
                    "java": 72,
                    "maths": 80,
                    "english": 68,
                    "dbms": 74,
                },
            },
        ]

        for data in students:
            Student.objects.create(**data)

        self.stdout.write(self.style.SUCCESS(f"Successfully loaded {len(students)} students!"))
