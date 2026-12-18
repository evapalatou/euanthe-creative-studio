import os
import time
import cloudinary.utils

from urllib.parse import urlencode

from django.conf import settings
from django.core.mail import send_mail
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Service, Enquiry
from .forms import (
    ServiceForm,
    EnquiryForm,
    EnquiryManagementForm,
)


def all_services(request):
    """Display services to customers and studio owners."""

    if request.user.is_authenticated and request.user.is_superuser:
        services = Service.objects.all()
    else:
        services = Service.objects.filter(is_active=True)

    context = {
        'services': services,
    }

    return render(request, 'services/services.html', context)


@login_required
def service_management(request):
    """Display the Service Management landing page."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can access this page.'
        )
        return redirect(reverse('home'))

    return render(request, 'services/service_management.html')


@login_required
def manage_enquiries(request):
    """Allow the studio owner to manage customer enquiries."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can access this page.'
        )
        return redirect(reverse('home'))

    enquiries = Enquiry.objects.select_related(
        'user',
        'service'
    )

    search_query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()
    service_filter = request.GET.get('service', '').strip()
    sort_by = request.GET.get('sort', 'newest')

    if search_query:
        search = (
            Q(service__name__icontains=search_query)
            | Q(user__username__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(description__icontains=search_query)
        )

        if search_query.isdigit():
            search |= Q(id=int(search_query))

        enquiries = enquiries.filter(search)

    if status_filter:
        enquiries = enquiries.filter(status=status_filter)

    if service_filter:
        enquiries = enquiries.filter(service_id=service_filter)

    if sort_by == 'oldest':
        enquiries = enquiries.order_by('created_on')
    else:
        sort_by = 'newest'
        enquiries = enquiries.order_by('-created_on')

    services = Service.objects.all().order_by('name')

    context = {
        'enquiries': enquiries,
        'services': services,
        'search_query': search_query,
        'status_filter': status_filter,
        'service_filter': service_filter,
        'sort_by': sort_by,
        'status_choices': [
            'Pending',
            'Approved',
            'Declined',
            'In Progress',
            'Delivered',
            'Withdrawn',
        ],
    }

    return render(request, 'services/manage_enquiries.html', context)


@login_required
def manage_enquiry_detail(request, enquiry_id):
    """Allow the studio owner to update an individual enquiry."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can access this page.'
        )
        return redirect(reverse('home'))

    enquiry = get_object_or_404(
        Enquiry.objects.select_related('user', 'service'),
        pk=enquiry_id
    )

    if request.method == 'POST':
        previous_status = enquiry.status

        form = EnquiryManagementForm(
            request.POST,
            request.FILES,
            instance=enquiry
        )

        if form.is_valid():
            updated_status = form.cleaned_data['status']

            if request.FILES.get('completed_file') and (
                enquiry.payment_status != 'Paid'
                or enquiry.status in [
                    'Declined',
                    'Withdrawn',
                    'Delivered',
                ]
                or updated_status in [
                    'Declined',
                    'Withdrawn',
                ]
            ):
                form.add_error(
                    'completed_file',
                    'Completed work can only be uploaded to paid '
                    'enquiries that have not been declined, '
                    'withdrawn or delivered.'
                )

            elif (
                updated_status == 'Declined'
                and enquiry.payment_status == 'Paid'
            ):
                form.add_error(
                    'status',
                    'A paid enquiry cannot be declined.'
                )

            elif (
                updated_status == 'In Progress'
                and enquiry.payment_status != 'Paid'
            ):
                form.add_error(
                    'status',
                    'Work cannot begin until the customer '
                    'has completed payment.'
                )

            elif (
                updated_status == 'Delivered'
                and not (
                    request.FILES.get('completed_file')
                    or enquiry.completed_file
                )
            ):
                form.add_error(
                    'completed_file',
                    'Upload the completed deliverable before '
                    'marking this enquiry as delivered.'
                )

            if not form.errors:
                enquiry = form.save()

                # Send an email only when the status changes.
                if updated_status != previous_status:
                    customer_name = (
                        enquiry.user.get_full_name()
                        or enquiry.user.username
                    )

                    enquiry_url = (
                        request.build_absolute_uri(
                            reverse('my_enquiries')
                        )
                        + f'#enquiry-{enquiry.id}'
                    )

                    subject = None
                    email_message = None

                    if updated_status == 'Approved':
                        subject = (
                            'Your service enquiry has been approved '
                            '- EUANTHE Creative Studio'
                        )

                        email_message = (
                            f'Hello {customer_name},\n\n'
                            'Good news! Your service enquiry has been '
                            'approved by EUANTHE Creative Studio.\n\n'
                            f'Enquiry reference: #{enquiry.id}\n'
                            f'Service: {enquiry.service.name}\n'
                            f'Agreed price: €{enquiry.price}\n\n'
                            'Next step: Please visit My Enquiries and '
                            'complete your payment so we can begin '
                            'working on your project.\n\n'
                            f'View your enquiry: {enquiry_url}\n\n'
                            'Thank you,\n'
                            'EUANTHE Creative Studio'
                        )

                    elif updated_status == 'Declined':
                        subject = (
                            'Update on your service enquiry '
                            '- EUANTHE Creative Studio'
                        )

                        email_message = (
                            f'Hello {customer_name},\n\n'
                            'Thank you for your interest in working '
                            'with EUANTHE Creative Studio.\n\n'
                            'Unfortunately, your service enquiry '
                            'has been declined.\n\n'
                            f'Enquiry reference: #{enquiry.id}\n'
                            f'Service: {enquiry.service.name}\n'
                        )

                        if enquiry.progress_note:
                            email_message += (
                                '\nReason from the studio:\n'
                                f'{enquiry.progress_note}\n'
                            )

                        email_message += (
                            f'\nView your enquiry: {enquiry_url}\n\n'
                            'Thank you,\n'
                            'EUANTHE Creative Studio'
                        )

                    elif updated_status == 'Delivered':
                        subject = (
                            'Your project is ready for download '
                            '- EUANTHE Creative Studio'
                        )

                        email_message = (
                            f'Hello {customer_name},\n\n'
                            'Your project has been completed and is '
                            'ready for download!\n\n'
                            f'Enquiry reference: #{enquiry.id}\n'
                            f'Service: {enquiry.service.name}\n\n'
                            'You can download your completed work '
                            'by visiting My Enquiries:\n'
                            f'{enquiry_url}\n\n'
                            'Thank you for choosing '
                            'EUANTHE Creative Studio.'
                        )

                    if subject and email_message:
                        try:
                            email_sent = send_mail(
                                subject,
                                email_message,
                                settings.DEFAULT_FROM_EMAIL,
                                [enquiry.user.email],
                                fail_silently=False,
                            )

                            if email_sent:
                                messages.success(
                                    request,
                                    'Enquiry updated and notification '
                                    'email sent.'
                                )
                            else:
                                messages.warning(
                                    request,
                                    'Enquiry updated, but the notification '
                                    'email could not be sent.'
                                )

                        except Exception:
                            messages.warning(
                                request,
                                'Enquiry updated, but the notification '
                                'email could not be sent.'
                            )
                    else:
                        messages.success(
                            request,
                            'Enquiry successfully updated.'
                        )

                else:
                    messages.success(
                        request,
                        'Enquiry successfully updated.'
                    )

                return redirect(
                    'manage_enquiry_detail',
                    enquiry_id=enquiry.id
                )

        for field, errors in form.errors.items():
            field_label = (
                form.fields[field].label
                if field != '__all__'
                else 'Form'
            )

            for error in errors:
                messages.error(
                    request,
                    f'{field_label}: {error}'
                )

    else:
        form = EnquiryManagementForm(instance=enquiry)
        messages.info(
            request,
            f'You are editing {enquiry.service.name}'
        )

    context = {
        'enquiry': enquiry,
        'form': form,
    }

    return render(
        request,
        'services/manage_enquiry_detail.html',
        context
    )


def service_detail(request, service_id):
    """Display an individual service and its enquiry form."""

    services = Service.objects.all()

    if not (request.user.is_authenticated and request.user.is_superuser):
        services = services.filter(is_active=True)

    service = get_object_or_404(services, pk=service_id)

    if request.method == 'POST':

        if not request.user.is_authenticated:
            login_url = reverse('account_login')
            next_url = f'{request.path}#enquiry-form'
            return redirect(
                f'{login_url}?{urlencode({"next": next_url})}'
            )

        form = EnquiryForm(request.POST)

        if form.is_valid():
            enquiry = form.save(commit=False)
            enquiry.user = request.user
            enquiry.service = service
            enquiry.price = service.price
            enquiry.status = 'Pending'
            enquiry.payment_status = 'Unpaid'
            enquiry.save()

            customer_name = (
                request.user.get_full_name()
                or request.user.username
            )

            subject = (
                'We’ve received your service enquiry '
                '- EUANTHE Creative Studio'
            )

            email_message = (
                f'Hello {customer_name},\n\n'
                'Thank you for submitting a service enquiry '
                'to EUANTHE Creative Studio.\n\n'
                f'Enquiry reference: #{enquiry.id}\n'
                f'Service: {service.name}\n'
                f'Status: {enquiry.status}\n\n'
                'Your enquiry has been received and is awaiting '
                'review by our studio. We will update you once '
                'a decision has been made.\n\n'
                'Thank you,\n'
                'EUANTHE Creative Studio'
            )

            try:
                email_sent = send_mail(
                    subject,
                    email_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [request.user.email],
                    fail_silently=False,
                )

                if email_sent:
                    messages.success(
                        request,
                        'Your enquiry has been submitted successfully!'
                    )
                else:
                    messages.warning(
                        request,
                        'Your enquiry was saved, but the confirmation '
                        'email could not be sent.'
                    )

            except Exception:
                messages.warning(
                    request,
                    'Your enquiry was saved, but the confirmation '
                    'email could not be sent.'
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
        messages.error(request, 'Sorry, only store owners can do that.')
        return redirect(reverse('home'))

    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)

        if form.is_valid():
            service = form.save()
            messages.success(request, 'Successfully added service!')
            return redirect(
                reverse('service_detail', args=[service.id])
            )

        for field, errors in form.errors.items():
            field_label = (
                form.fields[field].label
                if field != '__all__'
                else 'Form'
            )

            for error in errors:
                messages.error(request, f'{field_label}: {error}')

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
        messages.error(request, 'Sorry, only store owners can do that.')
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

        for field, errors in form.errors.items():
            field_label = (
                form.fields[field].label
                if field != '__all__'
                else 'Form'
            )

            for error in errors:
                messages.error(request, f'{field_label}: {error}')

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
        messages.error(request, 'Sorry, only store owners can do that.')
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


@login_required
def service_payment(request, enquiry_id):
    """Display the payment interface for an approved service enquiry."""

    enquiry = get_object_or_404(
        Enquiry.objects.select_related('service'),
        pk=enquiry_id,
        user=request.user
    )

    if enquiry.status != 'Approved' or enquiry.payment_status != 'Unpaid':
        messages.error(
            request,
            'This enquiry is not currently available for payment.'
        )
        return redirect('my_enquiries')

    return render(
        request,
        'services/service_payment.html',
        {'enquiry': enquiry}
    )


@login_required
def edit_enquiry(request, enquiry_id):
    """Allow customers to edit their own pending enquiries."""

    enquiry = get_object_or_404(
        Enquiry,
        pk=enquiry_id,
        user=request.user,
        status='Pending'
    )

    if request.method == 'POST':
        form = EnquiryForm(request.POST, instance=enquiry)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your enquiry has been updated successfully!'
            )
            return redirect('my_enquiries')

        messages.error(
            request,
            'Please correct the errors in your enquiry form.'
        )

    else:
        form = EnquiryForm(instance=enquiry)

    return render(
        request,
        'services/edit_enquiry.html',
        {
            'form': form,
            'enquiry': enquiry,
        }
    )


@login_required
def withdraw_enquiry(request, enquiry_id):
    """Allow customers to withdraw their own pending enquiries."""

    enquiry = get_object_or_404(
        Enquiry,
        pk=enquiry_id,
        user=request.user,
        status='Pending'
    )

    if request.method == 'POST':
        enquiry.status = 'Withdrawn'
        enquiry.save(update_fields=['status', 'updated_on'])

        messages.success(
            request,
            'Your enquiry has been withdrawn successfully.'
        )

        return redirect('my_enquiries')

    return render(
        request,
        'services/confirm_withdraw_enquiry.html',
        {'enquiry': enquiry}
    )


@login_required
def download_completed_work(request, enquiry_id):
    """Allow customers to securely download their completed work."""

    enquiry = get_object_or_404(
        Enquiry.objects.select_related('service'),
        pk=enquiry_id,
        user=request.user,
        status='Delivered',
        payment_status='Paid'
    )

    if not enquiry.completed_file:
        messages.error(
            request,
            'No completed file is available for this enquiry.'
        )
        return redirect('my_enquiries')

    resource_type, asset_name = enquiry.completed_file.name.split('/', 1)
    public_id, extension = os.path.splitext(asset_name)

    if resource_type == 'raw':
        public_id = f'{public_id}{extension}'

    download_url = cloudinary.utils.private_download_url(
        public_id,
        extension.lstrip('.'),
        resource_type=resource_type,
        type='authenticated',
        expires_at=int(time.time()) + 600,
        attachment=True,
    )

    return redirect(download_url)
