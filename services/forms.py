from django import forms
from .models import Enquiry


class EnquiryForm(forms.ModelForm):

    class Meta:
        model = Enquiry
        fields = ('description',)

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'What would you like us to create?',
                'class': 'form-control',
                'style': 'width: 65%; margin: 0 auto;',
            }),
        }

        labels = {
            'description': 'Tell us about your project',
        }