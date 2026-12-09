from django import forms
from .models import Product, Category


class PrivateFileInput(forms.ClearableFileInput):
    template_name = 'django/forms/widgets/file.html'


class ProductForm(forms.ModelForm):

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
        self.fields['image'].label = 'Preview Image'
        self.fields['file'].label = 'Original File'
        self.fields['file'].widget = PrivateFileInput()

        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'border-black rounded-0'