from django.contrib import admin

from .models import Order, OrderLineItem


class OrderLineItemAdminInline(admin.TabularInline):
    model = OrderLineItem
    readonly_fields = ('price',)


class OrderAdmin(admin.ModelAdmin):
    inlines = (OrderLineItemAdminInline,)

    readonly_fields = (
        'order_number',
        'date',
        'total',
        'paid',
        'promo_code',
        'discount_amount',
        'original_bag',
        'stripe_pid',
    )

    fields = (
        'order_number',
        'user',
        'date',
        'full_name',
        'email',
        'total',
        'paid',
        'promo_code',
        'discount_amount',
        'original_bag',
        'stripe_pid',
    )

    list_display = (
        'order_number',
        'date',
        'full_name',
        'total',
        'paid',
        'promo_code',
        'discount_amount',
    )

    ordering = ('-date',)


admin.site.register(Order, OrderAdmin)
