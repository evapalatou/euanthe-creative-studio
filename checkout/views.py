from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.conf import settings

from .forms import OrderForm
from .models import Order, OrderLineItem
from products.models import Product
from bag.contexts import bag_contents

import stripe
import json


@require_POST
@login_required
def cache_checkout_data(request):
    try:
        client_secret = request.POST.get('client_secret', '')
        pid = client_secret.split('_secret')[0]

        if not client_secret or not pid:
            return HttpResponse(status=400)

        stripe.api_key = settings.STRIPE_SECRET_KEY

        stripe.PaymentIntent.modify(
            pid,
            metadata={
                'bag': json.dumps(request.session.get('bag', {})),
                'user_id': str(request.user.id),
            }
        )

        return HttpResponse(status=200)

    except Exception:
        messages.error(
            request,
            'Sorry, your payment cannot be processed right now. '
            'Please try again later.'
        )
        return HttpResponse(status=400)


@login_required
def checkout(request):
    stripe_public_key = settings.STRIPE_PUBLIC_KEY
    stripe_secret_key = settings.STRIPE_SECRET_KEY

    if request.method == 'POST':
        bag = request.session.get('bag', {})

        if not bag:
            messages.error(
                request,
                "There's nothing in your bag at the moment."
            )
            return redirect(reverse('products'))

        form_data = {
            'full_name': request.POST.get('full_name'),
            'email': request.POST.get('email'),
        }

        order_form = OrderForm(form_data)

        if order_form.is_valid():
            client_secret = request.POST.get('client_secret', '')
            pid = client_secret.split('_secret')[0]

            if not client_secret or not pid:
                messages.error(
                    request,
                    'Your payment could not be verified. '
                    'Please try again.'
                )
                return redirect(reverse('checkout'))

            order = order_form.save(commit=False)
            order.user = request.user
            order.stripe_pid = pid
            order.original_bag = json.dumps(bag)
            order.save()

            for item_id, item_data in bag.items():
                try:
                    product = Product.objects.get(id=item_id)

                    order_line_item = OrderLineItem(
                        order=order,
                        product=product,
                    )
                    order_line_item.save()

                except Product.DoesNotExist:
                    messages.error(
                        request,
                        "One of the products in your bag wasn't found "
                        "in our database. Please try again."
                    )
                    order.delete()
                    return redirect(reverse('view_bag'))

            return redirect(
                reverse(
                    'checkout_success',
                    args=[order.order_number]
                )
            )

        else:
            messages.error(
                request,
                'There was an error with your form. '
                'Please double-check your information.'
            )

            return redirect(reverse('checkout'))

    else:
        bag = request.session.get('bag', {})

        if not bag:
            messages.error(
                request,
                "There's nothing in your bag at the moment"
            )
            return redirect(reverse('products'))

        current_bag = bag_contents(request)
        total = current_bag['grand_total']
        stripe_total = round(total * 100)

        stripe.api_key = stripe_secret_key

        intent = stripe.PaymentIntent.create(
            amount=stripe_total,
            currency=settings.STRIPE_CURRENCY,
        )

        order_form = OrderForm()

        if not stripe_public_key:
            messages.warning(
                request,
                'Stripe public key is missing. '
                'Did you forget to set it in your environment?'
            )

        template = 'checkout/checkout.html'
        context = {
            'order_form': order_form,
            'stripe_public_key': stripe_public_key,
            'client_secret': intent.client_secret,
            **current_bag,
        }

        return render(request, template, context)


@login_required
def checkout_success(request, order_number):
    """
    Handle successful checkouts
    """
    order = get_object_or_404(
        Order,
        order_number=order_number,
        user=request.user,
    )

    messages.success(
        request,
        f'Order successfully processed! '
        f'Your order number is {order_number}. '
        f'A confirmation email will be sent to {order.email}.'
    )

    if 'bag' in request.session:
        del request.session['bag']

    template = 'checkout/checkout_success.html'
    context = {
        'order': order,
    }

    return render(request, template, context)