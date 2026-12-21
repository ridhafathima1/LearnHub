from django.db import models
from django.conf import settings

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='enrollments.Enrollment',
        related_name='enrolled_courses'
    )

    def __str__(self):
        return self.title

    class Meta:
        permissions = [
            ('can_publish_course', 'Can publish course'),
            ('can_manage_enrollments', 'Can manage enrollments'),
        ]