from django.shortcuts import render

from testimonials.models import Testimonial


def index(request):
    """Display the homepage and approved customer testimonials."""

    testimonials = Testimonial.objects.filter(
        status='Approved'
    ).select_related('user')

    return render(
        request,
        'home/index.html',
        {'testimonials': testimonials}
    )


def about(request):
    """Display the About EUANTHE page."""

    return render(request, 'home/about.html')


def faq(request):
    """Display frequently asked questions."""

    return render(request, 'home/faq.html')


def privacy_policy(request):
    """Display the Privacy Policy."""

    return render(request, 'home/privacy_policy.html')
