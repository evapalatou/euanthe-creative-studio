import json
import time
import stripe

from decimal import Decimal
from django.http import HttpResponse
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings

from .models import Order, OrderLineItem
from products.models import Product


class StripeWH_Handler:
    """Handle Stripe webhooks"""

    def __init__(self, request):
        self.request = request

    def _send_confirmation_email(self, order):
        """Send the customer a confirmation email."""

        subject = render_to_string(
            'checkout/confirmation_emails/confirmation_email_subject.txt',
            {'order': order}
        ).strip()

        body = render_to_string(
            'checkout/confirmation_emails/confirmation_email_body.txt',
            {
                'order': order,
                'contact_email': settings.DEFAULT_FROM_EMAIL,
            }
        )

        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [order.email]
        )

    def handle_event(self, event):
        """
        Handle a generic/unknown/unexpected webhook event.
        """
        return HttpResponse(
            content=f'Unhandled webhook received: {event["type"]}',
            status=200
        )

    def handle_payment_intent_succeeded(self, event):
        """
        Handle the payment_intent.succeeded webhook from Stripe.
        """
        intent = event.data.object
        pid = intent.id
        metadata = intent.metadata.to_dict()

        bag = metadata.get('bag', '')
        user_id = metadata.get('user_id', '')
        promo_code = metadata.get('promo_code', '')
        discount_amount = Decimal(
            metadata.get('discount_amount', '0.00')
        )

        stripe_charge = stripe.Charge.retrieve(
            intent.latest_charge
        )

        billing_details = stripe_charge.billing_details
        grand_total = round(stripe_charge.amount / 100, 2)

        order_exists = False
        attempt = 1

        # Try to find the order up to five times.
        while attempt <= 5:
            try:
                order = Order.objects.get(
                    user_id=user_id,
                    full_name__iexact=billing_details.name,
                    email__iexact=billing_details.email,
                    total=grand_total,
                    original_bag=bag,
                    stripe_pid=pid,
                    promo_code=promo_code,
                    discount_amount=discount_amount,
                )

                order_exists = True
                break

            except Order.DoesNotExist:
                attempt += 1
                time.sleep(1)

        if order_exists:
            if not order.paid:
                order.paid = True
                order.save(update_fields=['paid'])
                self._send_confirmation_email(order)

            return HttpResponse(
                content=(
                    f'Webhook received: {event["type"]} | '
                    'SUCCESS: Verified order already in database'
                ),
                status=200
            )

        order = None

        try:
            order = Order.objects.create(
                user_id=user_id,
                full_name=billing_details.name,
                email=billing_details.email,
                total=grand_total,
                original_bag=bag,
                stripe_pid=pid,
                promo_code=promo_code,
                discount_amount=discount_amount,
                paid=True,
            )

            # Create order line items from the original bag.
            for item_id, item_data in json.loads(bag).items():
                product = Product.objects.get(id=item_id)

                if isinstance(item_data, int):
                    OrderLineItem.objects.create(
                        order=order,
                        product=product,
                    )

        except Exception as e:
            if order:
                order.delete()

            return HttpResponse(
                content=(
                    f'Webhook received: {event["type"]} | '
                    f'ERROR: {e}'
                ),
                status=500
            )

        self._send_confirmation_email(order)

        return HttpResponse(
            content=(
                f'Webhook received: {event["type"]} | '
                'SUCCESS: Created order in webhook'
            ),
            status=200
        )

    def handle_payment_intent_payment_failed(self, event):
        """
        Handle the payment_intent.payment_failed webhook from Stripe.
        """
        return HttpResponse(
            content=f'Webhook received: {event["type"]}',
            status=200
        )