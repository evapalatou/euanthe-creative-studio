from django import forms

from .models import Testimonial


class TestimonialForm(forms.ModelForm):

    class Meta:
        model = Testimonial
        fields = ('message', 'rating')
        labels = {
            'message': 'Your Experience',
            'rating': 'Rating (optional)',
        }
        widgets = {
            'message': forms.Textarea(attrs={
                'rows': 5,
                'placeholder': 'Share your experience with us...',
            }),
            'rating': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
                'step': 1,
            }),
        }
