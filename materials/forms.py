from django import forms
from django.forms import inlineformset_factory
from courses.models import Course
from .models import Learningmaterials
materialFormset=inlineformset_factory(
    Course,
    Learningmaterials,
    fields=['title','description','file'],
    extra=3,
    can_delete=True
)