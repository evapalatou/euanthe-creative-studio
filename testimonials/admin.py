from django.contrib import admin
from .models import Testimonial


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'rating',
        'status',
        'created_on',
    )
    list_filter = ('status', 'rating', 'created_on')
    search_fields = (
        'user__email',
        'message',
    )
    ordering = ('-created_on',)
    readonly_fields = ('created_on', 'updated_on')
