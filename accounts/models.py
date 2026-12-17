from django.db import models
from django.conf import settings

class Userprofile(models.Model):
    ROLE_CHOICES=[
        ('student','student'),
        ('instructor','instructor'),
    ]
    user=models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    role=models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='student'
    )
    bio=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.user.username