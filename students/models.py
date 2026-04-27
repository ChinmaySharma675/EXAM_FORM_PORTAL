from django.db import models
from django.contrib.auth.models import User


class ExamForm(models.Model):
    YEAR_CHOICES = [
        ('1', 'First Year'),
        ('2', 'Second Year'),
        ('3', 'Third Year'),
        ('4', 'Fourth Year'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=200)
    course = models.CharField(max_length=200)
    year = models.CharField(max_length=1, choices=YEAR_CHOICES)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.course} ({self.year} Year)"

    class Meta:
        verbose_name = "Exam Form"
        verbose_name_plural = "Exam Forms"
        ordering = ['-submitted_at']
