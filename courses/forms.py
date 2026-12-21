from django import forms
from .models import Course
class Courseform(forms.ModelForm):
    class Meta:
        model=Course
        fields=['title','description']
    def clean_title(self):
        title=self.cleaned_data['title']
        if len(title)<5:
            raise forms.ValidationError("course title mist contain atleast 5 characters")
        return title