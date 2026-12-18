from django import forms
from django.core.validators import FileExtensionValidator

from products.widgets import CustomClearableFileInput
from .models import Service, Enquiry


class ServiceForm(forms.ModelForm):

    image = forms.ImageField(
        label='Service Image',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG.',
        widget=CustomClearableFileInput
    )

    example_image_1 = forms.ImageField(
        label='Portfolio Example 1',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG.',
        widget=CustomClearableFileInput
    )

    example_image_2 = forms.ImageField(
        label='Portfolio Example 2',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG.',
        widget=CustomClearableFileInput
    )

    example_image_3 = forms.ImageField(
        label='Portfolio Example 3',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG.',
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

    completed_file = forms.FileField(
        label='Completed deliverable',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=[
                    'jpg', 'jpeg', 'png', 'mp4', 'mov', 'zip'
                ]
            )
        ],
        help_text=(
            'Accepted formats: JPG, JPEG, PNG, MP4, MOV, ZIP. '
            'Maximum file size: 50 MB.'
        ),
        widget=forms.FileInput()
    )

    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        label='Enquiry status'
    )

    class Meta:
        model = Enquiry
        fields = (
            'status',
            'progress_note',
            'completed_file_display_name',
            'completed_file',
        )

        widgets = {
            'progress_note': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Add a project progress update...',
            }),
            'completed_file_display_name': forms.TextInput(attrs={
                'placeholder': 'e.g. Final Logo Design',
            }),
        }

        labels = {
            'progress_note': 'Project progress',
            'completed_file_display_name': 'Completed file display name',
        }

        help_texts = {
            'completed_file_display_name': (
                'Enter a recognisable name for the completed work.'
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'

    def clean_completed_file(self):
        completed_file = self.cleaned_data.get('completed_file')

        # Only check the size of a newly uploaded file.
        uploaded_file = self.files.get(
            self.add_prefix('completed_file')
        )

        if uploaded_file and uploaded_file.size > 50 * 1024 * 1024:
            raise forms.ValidationError(
                'The completed file must not exceed 50 MB.'
            )

        return completed_file
        