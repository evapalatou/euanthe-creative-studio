from django import forms

from .widgets import CustomClearableFileInput
from .models import Product, Category


class PrivateFileInput(forms.FileInput):
    template_name = 'django/forms/widgets/file.html'


class ProductForm(forms.ModelForm):

    image = forms.ImageField(
        label='Preview Image',
        required=False,
        widget=CustomClearableFileInput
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
        self.fields['file'].label = 'Original File'
        self.fields['file'].widget = PrivateFileInput()

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'