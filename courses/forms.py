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
    def clean(self):
        cleaned_data=super().clean()
        title=cleaned_data.get('title')
        description=cleaned_data.get('description')
        if title and description:
            if title.lower()==description.lower():
                raise forms.ValidationError(
                    "course title and description cannot be the same."
                )
            return cleaned_data
    def clean_description(self):
        description=self.cleaned_data['description']
        if len(description)<20:
            raise forms.ValidationError(
                "description must contain at least 20 characters."
            )
        return description