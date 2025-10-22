from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    
    YEAR_LEVEL_CHOICES = [
        (1, 'First Year'),
        (2, 'Second Year'),
        (3, 'Third Year'),
        (4, 'Fourth Year'),
    ]
    year_level = models.IntegerField(choices=YEAR_LEVEL_CHOICES)

    def __str__(self):
        return f"{self.full_name} ({self.student_id})"
