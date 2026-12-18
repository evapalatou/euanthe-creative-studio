from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import EmailMessage
from django.db.models import Q
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import ContactForm, ContactReplyForm
from .models import ContactMessage, ContactReply


def contact(request):
    """Display the contact form and process submissions."""

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            contact_message = form.save()

            email = EmailMessage(
                subject=f"New Contact Message from {contact_message.name}",
                body=(
                    f"Name: {contact_message.name}\n"
                    f"Email: {contact_message.email}\n\n"
                    f"Message:\n{contact_message.message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[settings.DEFAULT_FROM_EMAIL],
                reply_to=[contact_message.email],
            )
            email.send(fail_silently=False)

            confirmation_email = EmailMessage(
                subject='We received your message – EUANTHE Creative Studio',
                body=(
                    'Hello,\n\n'
                    'Thank you for contacting EUANTHE Creative Studio.\n\n'
                    'We have received your message successfully and will '
                    'review your enquiry. We will get back to you as soon '
                    'as possible.\n\n'
                    'Thank you for your interest in our studio!\n\n'
                    'Kind regards,\n'
                    'EUANTHE Creative Studio'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[contact_message.email],
            )
            confirmation_email.send(fail_silently=False)

            messages.success(
                request,
                'Your message has been sent successfully. '
                'We will get back to you soon!'
            )

            return redirect('contact')

    else:
        form = ContactForm()

    return render(request, 'contact/contact.html', {'form': form})


@login_required
def manage_contact_messages(request):
    """Allow the studio owner to manage customer contact messages."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can access this page.'
        )
        return redirect(reverse('home'))

    contact_messages = ContactMessage.objects.all()

    search_query = request.GET.get('q', '').strip()
    status_filter = request.GET.get('status', '').strip()
    sort_by = request.GET.get('sort', 'newest')

    if search_query:
        search = (
            Q(name__icontains=search_query)
            | Q(email__icontains=search_query)
            | Q(message__icontains=search_query)
        )

        if search_query.isdigit():
            search |= Q(id=int(search_query))

        contact_messages = contact_messages.filter(search)

    valid_statuses = [
        choice[0] for choice in ContactMessage.STATUS_CHOICES
    ]

    if status_filter in valid_statuses:
        contact_messages = contact_messages.filter(status=status_filter)
    else:
        status_filter = ''

    if sort_by == 'oldest':
        contact_messages = contact_messages.order_by('created_on')
    else:
        sort_by = 'newest'
        contact_messages = contact_messages.order_by('-created_on')

    context = {
        'contact_messages': contact_messages,
        'search_query': search_query,
        'status_filter': status_filter,
        'sort_by': sort_by,
        'status_choices': valid_statuses,
    }

    return render(
        request,
        'contact/manage_contact_messages.html',
        context
    )


@login_required
@require_POST
def update_contact_message_status(request, message_id):
    """Allow the studio owner to update a contact message status."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can manage contact messages.'
        )
        return redirect(reverse('home'))

    contact_message = get_object_or_404(
        ContactMessage,
        id=message_id
    )

    new_status = request.POST.get('status')

    if new_status not in ['Read', 'Archived']:
        messages.error(request, 'Invalid contact message status.')
        return redirect('manage_contact_messages')

    contact_message.status = new_status
    contact_message.save()

    messages.success(
        request,
        f'Contact message marked as {new_status.lower()}.'
    )

    return redirect('manage_contact_messages')


@login_required
@require_POST
def reply_to_contact_message(request, message_id):
    """Allow the studio owner to reply to a customer by email."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can reply to contact messages.'
        )
        return redirect(reverse('home'))

    contact_message = get_object_or_404(
        ContactMessage,
        id=message_id
    )

    form = ContactReplyForm(request.POST)

    if form.is_valid():
        reply = form.save(commit=False)
        reply.contact_message = contact_message

        email = EmailMessage(
            subject='Reply from EUANTHE Creative Studio',
            body=reply.message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[contact_message.email],
        )
        email.send(fail_silently=False)

        reply.save()

        contact_message.status = 'Replied'
        contact_message.save()

        messages.success(
            request,
            f'Your reply to {contact_message.name} has been sent.'
        )
    else:
        messages.error(request, 'Please enter a valid reply.')

    return redirect('manage_contact_messages')


@login_required
@require_POST
def delete_contact_message(request, message_id):
    """Allow the studio owner to delete a contact message."""

    if not request.user.is_superuser:
        messages.error(
            request,
            'Sorry, only studio owners can delete contact messages.'
        )
        return redirect(reverse('home'))

    contact_message = get_object_or_404(
        ContactMessage,
        id=message_id
    )

    contact_message.delete()

    messages.success(
        request,
        'Contact message deleted successfully.'
    )

    return redirect('manage_contact_messages')
