from django.urls import path

from . import views


urlpatterns = [
    path('submit/', views.submit_testimonial, name='submit_testimonial'),
]