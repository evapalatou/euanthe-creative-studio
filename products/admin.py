from django.contrib import admin
from django import forms

from .models import Product, Category, Rating


class PrivateFileInput(forms.FileInput):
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


class RatingAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'user',
        'rating',
        'created_on',
    )

    ordering = ('-created_on',)


admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Rating, RatingAdmin)
