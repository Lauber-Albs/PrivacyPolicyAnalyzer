from django import forms

from .models import PrivacyPolicy

class SubmitForm(forms.ModelForm):
    """The form for submitting the Privacy Policy."""
    class Meta:
        model = PrivacyPolicy
        fields = ('policy',)