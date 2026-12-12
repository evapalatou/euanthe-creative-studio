from django import forms

from products.widgets import CustomClearableFileInput
from .models import Service, Enquiry


class ServiceForm(forms.ModelForm):

    image = forms.ImageField(
        label='Service Image',
        required=False,
        widget=CustomClearableFileInput
    )

    example_image_1 = forms.ImageField(
        label='Portfolio Example 1',
        required=False,
        widget=CustomClearableFileInput
    )

    example_image_2 = forms.ImageField(
        label='Portfolio Example 2',
        required=False,
        widget=CustomClearableFileInput
    )

    example_image_3 = forms.ImageField(
        label='Portfolio Example 3',
        required=False,
        widget=CustomClearableFileInput
    )

    class Meta:
        model = Service
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'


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


class EnquiryManagementForm(forms.ModelForm):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
        ('In Progress', 'In Progress'),
        ('Delivered', 'Delivered'),
    ]

    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        label='Enquiry status'
    )

    class Meta:
        model = Enquiry
        fields = (
            'status',
            'progress_note',
            'completed_file',
        )

        widgets = {
            'progress_note': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Add a project progress update...',
            }),
            'completed_file': forms.FileInput(),
        }

        labels = {
            'progress_note': 'Project progress',
            'completed_file': 'Completed deliverable',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'
