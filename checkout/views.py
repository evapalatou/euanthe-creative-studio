from decimal import Decimal
import json
import stripe

from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.conf import settings

from .forms import OrderForm
from .models import Order, OrderLineItem
from products.models import Product
from profiles.models import UserProfile
from bag.contexts import bag_contents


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
                'promo_code': request.session.get('promo_code', ''),
                'discount_amount': request.session.get(
                    'discount_amount', '0.00'
                ),
            }
        )

        return HttpResponse(status=200)

    except Exception:
        messages.error(
            request,
            'Sorry, your payment cannot be processed right now. Please try again later.'
        )
        return HttpResponse(status=400)


@require_POST
@login_required
def apply_promo_code(request):
    bag = request.session.get('bag', {})

    if not bag:
        messages.error(request, "There's nothing in your bag.")
        return redirect(reverse('products'))

    promo_code = request.POST.get('promo_code', '').strip().upper()

    if promo_code != 'WELCOME10':
        messages.error(request, 'Invalid promotional code.')
        return redirect(reverse('checkout'))

    already_redeemed = Order.objects.filter(
        user=request.user,
        promo_code__iexact='WELCOME10',
        paid=True
    ).exists()

    if already_redeemed:
        request.session.pop('promo_code', None)
        request.session.pop('discount_amount', None)
        messages.error(
            request,
            'You have already redeemed this promotional code.'
        )
        return redirect(reverse('checkout'))

    current_bag = bag_contents(request)
    subtotal = Decimal(str(current_bag['grand_total']))
    discount = (subtotal * Decimal('0.10')).quantize(
        Decimal('0.01')
    )

    request.session['promo_code'] = promo_code
    request.session['discount_amount'] = str(discount)

    messages.success(
        request,
        f'WELCOME10 applied! You saved €{discount:.2f}.'
    )

    return redirect(reverse('checkout'))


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

        current_bag = bag_contents(request)
        subtotal = Decimal(str(current_bag['grand_total']))
        promo_code = request.session.get('promo_code', '')

        if promo_code:
            already_redeemed = Order.objects.filter(
                user=request.user,
                promo_code__iexact=promo_code,
                paid=True
            ).exists()

            if promo_code != 'WELCOME10' or already_redeemed:
                request.session.pop('promo_code', None)
                request.session.pop('discount_amount', None)
                messages.error(
                    request,
                    'Your promotional code is no longer valid. Please try again.'
                )
                return redirect(reverse('checkout'))

            discount = (subtotal * Decimal('0.10')).quantize(
                Decimal('0.01')
            )
        else:
            discount = Decimal('0.00')

        discounted_total = subtotal - discount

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
                    'Your payment could not be verified. Please try again.'
                )
                return redirect(reverse('checkout'))

            # Save the customer's full name to their profile.
            profile, created = UserProfile.objects.get_or_create(
                user=request.user
            )
            profile.default_full_name = order_form.cleaned_data['full_name']
            profile.save(update_fields=['default_full_name'])

            order = order_form.save(commit=False)
            order.user = request.user
            order.stripe_pid = pid
            order.original_bag = json.dumps(bag)
            order.promo_code = promo_code
            order.discount_amount = discount
            order.save()

            for item_id, item_data in bag.items():
                try:
                    product = Product.objects.get(id=item_id)
                    OrderLineItem(
                        order=order,
                        product=product
                    ).save()

                except Product.DoesNotExist:
                    messages.error(
                        request,
                        "One of the products in your bag wasn't found in our database. Please try again."
                    )
                    order.delete()
                    return redirect(reverse('view_bag'))

            # Calculate and save the order total.
            order.update_total()

            return redirect(
                reverse('checkout_success', args=[order.order_number])
            )

        else:
            messages.error(
                request,
                'There was an error with your form. Please double-check your information.'
            )
            return redirect(reverse('checkout'))

    else:
        bag = request.session.get('bag', {})

        if not bag:
            messages.error(
                request,
                "There's nothing in your bag at the moment."
            )
            return redirect(reverse('products'))

        current_bag = bag_contents(request)
        subtotal = Decimal(str(current_bag['grand_total']))
        promo_code = request.session.get('promo_code', '')

        if promo_code:
            already_redeemed = Order.objects.filter(
                user=request.user,
                promo_code__iexact=promo_code,
                paid=True
            ).exists()

            if promo_code != 'WELCOME10' or already_redeemed:
                request.session.pop('promo_code', None)
                request.session.pop('discount_amount', None)
                promo_code = ''

        if promo_code:
            discount = (subtotal * Decimal('0.10')).quantize(
                Decimal('0.01')
            )
            request.session['discount_amount'] = str(discount)
        else:
            discount = Decimal('0.00')
            request.session.pop('discount_amount', None)

        discounted_total = subtotal - discount
        stripe_total = int(discounted_total * 100)

        stripe.api_key = stripe_secret_key

        intent = stripe.PaymentIntent.create(
            amount=stripe_total,
            currency=settings.STRIPE_CURRENCY,
        )

        try:
            profile = UserProfile.objects.get(user=request.user)

            order_form = OrderForm(initial={
                'full_name': profile.default_full_name,
                'email': request.user.email,
            })

        except UserProfile.DoesNotExist:
            order_form = OrderForm()

        if not stripe_public_key:
            messages.warning(
                request,
                'Stripe public key is missing. Did you forget to set it in your environment?'
            )

        template = 'checkout/checkout.html'

        context = {
            'order_form': order_form,
            'stripe_public_key': stripe_public_key,
            'client_secret': intent.client_secret,
            'promo_code': promo_code,
            'discount_amount': discount,
            'discounted_total': discounted_total,
            **current_bag,
        }

        return render(request, template, context)


@login_required
def checkout_success(request, order_number):
    order = get_object_or_404(
        Order,
        order_number=order_number,
        user=request.user
    )

    subtotal = order.total + order.discount_amount

    messages.success(
        request,
        f'Order successfully processed! Your order number is {order_number}. A confirmation email will be sent to {order.email}.'
    )

    request.session.pop('bag', None)
    request.session.pop('promo_code', None)
    request.session.pop('discount_amount', None)

    return render(
        request,
        'checkout/checkout_success.html',
        {
            'order': order,
            'subtotal': subtotal,
        }
    )
