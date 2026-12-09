from django import forms
from .models import UserProfile


class UserProfileForm(forms.ModelForm):
    email = forms.EmailField(
        required=True,
        label=False,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email Address',
            'class': 'border-black rounded-0 profile-form-input',
        })
    )

    class Meta:
        model = UserProfile
        exclude = ('user',)

    def __init__(self, *args, **kwargs):
        """
        Add placeholders and classes, remove auto-generated
        labels and set autofocus on the first field.
        """
        super().__init__(*args, **kwargs)

        self.fields['email'].initial = self.instance.user.email

        placeholders = {
            'default_full_name': 'Full Name',
            'email': 'Email Address',
        }

        self.fields['default_full_name'].widget.attrs['autofocus'] = True

        for field in self.fields:
            placeholder = placeholders[field]

            if self.fields[field].required:
                placeholder = f'{placeholder} *'

            self.fields[field].widget.attrs['placeholder'] = placeholder
            self.fields[field].widget.attrs['class'] = (
                'border-black rounded-0 profile-form-input'
            )
            self.fields[field].label = False

    def save(self, commit=True):
        """Save the profile and update the user's email address."""
        profile = super().save(commit=False)

        if commit:
            profile.save()
            profile.user.email = self.cleaned_data['email']
            profile.user.save(update_fields=['email'])

        return profile