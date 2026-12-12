from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Service, Enquiry
from .forms import ServiceForm, EnquiryForm


def all_services(request):
    """Display all active services."""

    services = Service.objects.filter(is_active=True)

    context = {
        'services': services,
    }

    return render(request, 'services/services.html', context)


def service_detail(request, service_id):
    """Display an individual service and its enquiry form."""

    service = get_object_or_404(
        Service,
        pk=service_id,
        is_active=True
    )

    if request.method == 'POST':

        if not request.user.is_authenticated:
            login_url = reverse('account_login')
            return redirect(f'{login_url}?next={request.path}')

        form = EnquiryForm(request.POST)

        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.user = request.user
            enquiry.service = service
            enquiry.price = service.price
            enquiry.status = 'Pending'
            enquiry.payment_status = 'Unpaid'
            enquiry.save()

            messages.success(
                request,
                'Your enquiry has been submitted successfully!'
            )

            return redirect('my_enquiries')

        messages.error(
            request,
            'Please correct the errors in your enquiry form.'
        )

    else:
        form = EnquiryForm()

    context = {
        'service': service,
        'form': form,
    }

    return render(request, 'services/service_detail.html', context)


@login_required
def add_service(request):
    """Add a service to the studio."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only studio owners can do that.')
        return redirect(reverse('home'))

    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)

        if form.is_valid():
            service = form.save()
            messages.success(request, 'Successfully added service!')
            return redirect(
                reverse('service_detail', args=[service.id])
            )

        messages.error(
            request,
            'Failed to add service. Please ensure the form is valid.'
        )

    else:
        form = ServiceForm()

    context = {
        'form': form,
    }

    return render(request, 'services/add_service.html', context)


@login_required
def edit_service(request, service_id):
    """Edit an existing service."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only studio owners can do that.')
        return redirect(reverse('home'))

    service = get_object_or_404(Service, pk=service_id)

    if request.method == 'POST':
        form = ServiceForm(
            request.POST,
            request.FILES,
            instance=service
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Successfully updated service!')
            return redirect(reverse('services'))

        messages.error(
            request,
            'Failed to update service. Please ensure the form is valid.'
        )

    else:
        form = ServiceForm(instance=service)
        messages.info(request, f'You are editing {service.name}')

    context = {
        'form': form,
        'service': service,
    }

    return render(request, 'services/edit_service.html', context)


@login_required
def delete_service(request, service_id):
    """Delete a service or deactivate it if enquiries exist."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only studio owners can do that.')
        return redirect(reverse('home'))

    service = get_object_or_404(Service, pk=service_id)

    if service.enquiries.exists():
        service.is_active = False
        service.save(update_fields=['is_active'])

        messages.success(
            request,
            'This service has been deactivated because it has '
            'associated customer enquiries.'
        )
    else:
        service.delete()
        messages.success(request, 'Service deleted successfully!')

    return redirect(reverse('services'))


@login_required
def my_enquiries(request):
    """Display the logged-in customer's enquiries."""

    enquiries = Enquiry.objects.filter(
        user=request.user
    ).select_related('service').order_by('-created_on')

    context = {
        'enquiries': enquiries,
    }

    return render(request, 'services/my_enquiries.html', context)
