
from django.db import models


class Admission(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, default="Not Provided")
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=20, default="Not Specified")
    course = models.CharField(max_length=100)
    address = models.TextField(default="Not Provided")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.course}"
