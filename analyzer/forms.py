from django import forms

from .models import PrivacyPolicy, Feedback

class SubmitForm(forms.ModelForm):
    """The form for submitting the Privacy Policy."""
    policy = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = PrivacyPolicy
        fields = ('policy',)
    
    def __init__(self, *args, **kwargs):
        super(SubmitForm, self).__init__(*args, **kwargs)
        # Set element attributes.
        self.fields['policy'].widget.attrs.update({'name': 'comment', 'class': 'privacy-input',
            'form': 'privacy-form', 'placeholder': 'Enter a Privacy Policy'})

class FeedbackForm(forms.ModelForm):
    """A feedback form.""" 

    class Meta:
        model = Feedback
        fields = ('name', 'email', 'subject', 'feedback',)

    def __init__(self, *args, **kwargs):
        super(FeedbackForm, self).__init__(*args, **kwargs)
        # Set element attributes.
        self.fields['feedback'].widget.attrs.update({'class': 'feedback'})
