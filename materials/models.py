from django.db import models
class Learningmaterials(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    course=models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='materials'
    )
    file=models.FileField(upload_to='course_materials/')
    uploaded_at=models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
    