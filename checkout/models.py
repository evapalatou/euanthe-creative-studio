import uuid

from django.db import models
from django.db.models import Sum
from django.conf import settings
from decimal import Decimal

from products.models import Product


class Order(models.Model):
    order_number = models.CharField(
        max_length=32,
        null=False,
        editable=False,
        unique=True
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    full_name = models.CharField(max_length=50, null=False, blank=False)
    email = models.EmailField(max_length=254, null=False, blank=False)
    date = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=False,
        default=0
    )
    paid = models.BooleanField(default=False)
    stripe_pid = models.CharField(max_length=254, blank=True, default='')
    original_bag = models.TextField(
        null=False,
        blank=False,
        default=''
    )
    promo_code = models.CharField(
        max_length=20,
        blank=True,
        default=''
    )
    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00')
    )

    def _generate_order_number(self):
        """
        Generate a random, unique order number using UUID.
        """
        return uuid.uuid4().hex.upper()

    def update_total(self):
        """
        Update the order total from its line items,
        subtracting any applied promotional discount.
        """
        subtotal = self.lineitems.aggregate(
            Sum('price')
        )['price__sum'] or Decimal('0.00')

        self.total = max(
            subtotal - self.discount_amount,
            Decimal('0.00')
        )
        self.save(update_fields=['total'])

    def save(self, *args, **kwargs):
        """
        Generate an order number if one has not been set already.
        """
        if not self.order_number:
            self.order_number = self._generate_order_number()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.order_number


class OrderLineItem(models.Model):
    order = models.ForeignKey(
        Order,
        null=False,
        blank=False,
        on_delete=models.CASCADE,
        related_name='lineitems'
    )
    product = models.ForeignKey(
        Product,
        null=False,
        blank=False,
        on_delete=models.CASCADE
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=False,
        blank=False,
        editable=False
    )

    def save(self, *args, **kwargs):
        """
        Set the line item price from the associated product.
        """
        self.price = self.product.price
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.product.name} on order {self.order.order_number}'
