from django.db import models
from django.conf import settings

class Entrollment(models.Model)
    student=models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    course=models.ForeignKey(
        'course.Course',
        on_delete=models.CASCADE
    )
    entrolled_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.student}-{self.course}"