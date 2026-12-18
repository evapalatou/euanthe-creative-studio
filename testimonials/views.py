from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import TestimonialForm
from .models import Testimonial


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


@login_required
def manage_testimonials(request):
    """Allow the studio owner to manage customer testimonials."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can access this page.'
        )
        return redirect(reverse('home'))

    testimonials = Testimonial.objects.select_related(
        'user',
        'user__userprofile'
    )

    search_query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()
    sort_by = request.GET.get('sort', 'newest')

    if search_query:
        search = (
            Q(user__username__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__userprofile__default_full_name__icontains=search_query)
            | Q(message__icontains=search_query)
        )

        if search_query.isdigit():
            search |= Q(id=int(search_query))

        testimonials = testimonials.filter(search)

    valid_statuses = [
        choice[0] for choice in Testimonial.STATUS_CHOICES
    ]

    if status_filter in valid_statuses:
        testimonials = testimonials.filter(status=status_filter)
    else:
        status_filter = ''

    if sort_by == 'oldest':
        testimonials = testimonials.order_by('created_on')
    else:
        sort_by = 'newest'
        testimonials = testimonials.order_by('-created_on')

    context = {
        'testimonials': testimonials,
        'search_query': search_query,
        'status_filter': status_filter,
        'sort_by': sort_by,
        'status_choices': valid_statuses,
    }

    return render(
        request,
        'testimonials/manage_testimonials.html',
        context
    )


@login_required
@require_POST
def update_testimonial_status(request, testimonial_id):
    """Allow the studio owner to approve or reject testimonials."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can manage testimonials.'
        )
        return redirect(reverse('home'))

    testimonial = get_object_or_404(
        Testimonial,
        id=testimonial_id
    )

    new_status = request.POST.get('status')

    if new_status not in ['Approved', 'Rejected']:
        messages.error(request, 'Invalid testimonial status.')
        return redirect('manage_testimonials')

    testimonial.status = new_status
    testimonial.save()

    messages.success(
        request,
        f'Testimonial {new_status.lower()} successfully.'
    )

    return redirect('manage_testimonials')


@login_required
@require_POST
def delete_testimonial(request, testimonial_id):
    """Allow the studio owner to permanently delete testimonials."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can delete testimonials.'
        )
        return redirect(reverse('home'))

    testimonial = get_object_or_404(
        Testimonial,
        id=testimonial_id
    )

    testimonial.delete()

    messages.success(
        request,
        'Testimonial permanently deleted.'
    )

    return redirect('manage_testimonials')
