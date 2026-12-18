from django.urls import path
from . import views


urlpatterns = [
    path('submit/', views.submit_testimonial, name='submit_testimonial'),
    path('management/', views.manage_testimonials, name='manage_testimonials'),
    path(
        'management/<int:testimonial_id>/status/',
        views.update_testimonial_status,
        name='update_testimonial_status'
    ),
    path(
        'management/<int:testimonial_id>/delete/',
        views.delete_testimonial,
        name='delete_testimonial'
    ),
]
