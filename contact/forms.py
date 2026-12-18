from django import forms
from django.core.exceptions import ValidationError

from .models import ContactMessage, ContactReply


class ContactForm(forms.ModelForm):

    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'tabindex': '-1',
            'autocomplete': 'off',
            'aria-hidden': 'true',
            'style': 'position: absolute; left: -9999px;',
        })
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your name',
                'class': 'form-control',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'name@company.com',
                'class': 'form-control',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'How can we help?',
                'class': 'form-control',
                'rows': 5,
            }),
        }

        labels = {
            'name': 'Name',
            'email': 'Email address',
            'message': 'Message',
        }

    def clean_website(self):
        website = self.cleaned_data.get('website')

        if website:
            raise ValidationError(
                'Spam detected. Please try again.'
            )

        return website


class ContactReplyForm(forms.ModelForm):

    class Meta:
        model = ContactReply
        fields = ['message']

        widgets = {
            'message': forms.Textarea(attrs={
                'placeholder': 'Write your reply...',
                'class': 'form-control rounded-0',
                'rows': 4,
            }),
        }

        labels = {
            'message': 'Your reply',
        }
