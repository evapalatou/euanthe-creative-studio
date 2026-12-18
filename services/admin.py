from django.contrib import admin
from django import forms
from django.db import models

from .models import Service, Enquiry


class ServiceAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Service Details', {
            'fields': (
                'name',
                'description',
                'deliverables',
                'price',
                'delivery_time',
                'image',
                'is_active',
            ),
        }),
        ('Portfolio Examples', {
            'fields': (
                'example_image_1',
                'example_image_2',
                'example_image_3',
            ),
        }),
    )

    list_display = (
        'name',
        'price',
        'delivery_time',
        'is_active',
    )
    list_filter = ('is_active',)
    search_fields = ('name', 'description')


class EnquiryAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.FileField: {
            'widget': forms.FileInput,
        },
    }

    list_display = (
        'id',
        'user',
        'service',
        'price',
        'status',
        'payment_status',
        'created_on',
    )
    list_filter = ('status', 'payment_status', 'created_on')
    search_fields = (
        'user__email',
        'service__name',
        'description',
    )
    readonly_fields = ('created_on', 'updated_on', 'stripe_pid')


admin.site.register(Service, ServiceAdmin)
admin.site.register(Enquiry, EnquiryAdmin)
