from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Service, Enquiry
from .forms import EnquiryForm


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
def my_enquiries(request):
    """Display the logged-in customer's enquiries."""

    enquiries = Enquiry.objects.filter(
        user=request.user
    ).select_related('service').order_by('-created_on')

    context = {
        'enquiries': enquiries,
    }

    return render(request, 'services/my_enquiries.html', context)
