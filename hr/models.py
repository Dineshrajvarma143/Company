from django.db import models

class Recruitment(models.Model):
    STATUS_CHOICES = [
        ('APPLIED', 'Applied'),
        ('SCREENING', 'Screening'),
        ('INTERVIEW_1', 'Interview Round 1'),
        ('INTERVIEW_2', 'Interview Round 2'),
        ('HR_ROUND', 'HR Round'),
        ('SELECTED', 'Selected'),
        ('REJECTED', 'Rejected'),
        ('ON_HOLD', 'On Hold'),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    position_applied = models.CharField(max_length=100)
    interview_date = models.DateField(null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='APPLIED'
    )
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.full_name} - {self.status}"
