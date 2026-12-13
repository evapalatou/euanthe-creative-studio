from django import forms

from .models import ContactMessage, ContactReply


class ContactForm(forms.ModelForm):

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
