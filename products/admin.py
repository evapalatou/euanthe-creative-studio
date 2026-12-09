from django.contrib import admin
from django import forms

from .models import Product, Category


class PrivateFileInput(forms.ClearableFileInput):
    template_name = 'django/forms/widgets/file.html'


class ProductAdminForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['file'].widget = PrivateFileInput()


class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm

    list_display = (
        'name',
        'category',
        'price',
        'is_active',
        'image',
    )

    ordering = ('name',)


class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'friendly_name',
        'name',
    )


admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)