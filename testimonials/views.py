from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from .forms import TestimonialForm


@login_required
def submit_testimonial(request):
    """Allow logged-in customers to submit a testimonial."""

    if request.method == 'POST':
        form = TestimonialForm(request.POST)

        if form.is_valid():
            testimonial = form.save(commit=False)
            testimonial.user = request.user
            testimonial.save()

            messages.success(
                request,
                'Thank you! Your testimonial has been submitted for review.'
            )
            return redirect('home')

    else:
        form = TestimonialForm()

    return render(
        request,
        'testimonials/submit_testimonial.html',
        {'form': form}
    )