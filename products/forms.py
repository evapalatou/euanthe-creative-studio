from django import forms
from django.core.validators import FileExtensionValidator

from .widgets import CustomClearableFileInput
from .models import Product, Category


class PrivateFileInput(forms.FileInput):
    template_name = 'django/forms/widgets/file.html'


class ProductForm(forms.ModelForm):

    image = forms.ImageField(
        label='Preview Image',
        required=False,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG.',
        widget=CustomClearableFileInput
    )

    file = forms.FileField(
        label='Original File',
        required=True,
        validators=[
            FileExtensionValidator(
                allowed_extensions=['jpg', 'jpeg', 'png', 'mp4', 'mov']
            )
        ],
        help_text='Accepted formats: JPG, JPEG, PNG, MP4, MOV.',
        widget=PrivateFileInput()
    )

    class Meta:
        model = Product
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        categories = Category.objects.all()
        friendly_names = [
            (c.id, c.friendly_name) for c in categories
        ]

        self.fields['category'].choices = friendly_names

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'
            