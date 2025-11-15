from django import forms
from .models import CollaboratorProfile


class CollaboratorModelForm(forms.ModelForm):

    class Meta:
        model = CollaboratorProfile
        fields = ['user', 'job_title', 'department', 'start_date', 'bio']