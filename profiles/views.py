from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import UserProfile
from .forms import UserProfileForm
from checkout.models import Order, OrderLineItem


@login_required
def profile(request):
    """ Display and update the user's profile. """

    profile = get_object_or_404(UserProfile, user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('profile')

        else:
            messages.error(
                request,
                'Please correct the errors in the form.'
            )

    else:
        form = UserProfileForm(instance=profile)

    template = 'profiles/profile.html'
    context = {
        'form': form,
        'on_profile_page': True,
    }

    return render(request, template, context)


@login_required
def orders(request):
    """ Display the user's order history. """

    orders = request.user.orders.all().order_by('-date')

    template = 'profiles/orders.html'
    context = {
        'orders': orders,
    }

    return render(request, template, context)


@login_required
def order_history(request, order_number):
    """ Display a past order confirmation. """

    order = get_object_or_404(
        Order,
        order_number=order_number,
        user=request.user
    )

    subtotal = order.total + order.discount_amount

    messages.info(
        request,
        f'This is a past confirmation for order number {order_number}. '
        'A confirmation email was sent on the order date.'
    )

    template = 'checkout/checkout_success.html'
    context = {
        'order': order,
        'subtotal': subtotal,
        'from_orders': True,
    }

    return render(request, template, context)


@login_required
def downloads(request):
    """ Display products the user can download from paid orders. """

    downloads = OrderLineItem.objects.filter(
        order__user=request.user,
        order__paid=True
    ).select_related('product').distinct()

    template = 'profiles/downloads.html'
    context = {
        'downloads': downloads,
    }

    return render(request, template, context)