from django.core.management.base import BaseCommand
from exam_portal.models import Student
import random

class Command(BaseCommand):
    help = 'Update existing students with year_of_study values'

    def handle(self, *args, **kwargs):
        students = Student.objects.filter(year_of_study__isnull=True)
        years = ['1', '2', '3', '4' ,'5']
        
        count = 0
        for student in students:
            student.year_of_study = random.choice(years)
            student.save()
            count += 1
        
        self.stdout.write(self.style.SUCCESS(f'✅ Updated {count} students with year_of_study'))