from django.shortcuts import render, redirect, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import OrderForm


@login_required
def checkout(request):
    bag = request.session.get('bag', {})

    if not bag:
        messages.error(request, "There's nothing in your bag at the moment")
        return redirect(reverse('products'))

    order_form = OrderForm()
    template = 'checkout/checkout.html'
    context = {
        'order_form': order_form,
        'stripe_public_key': 'pk_test_51UWAxp2Z4eDBomDKBBWyQsQ9tUh3LCseOhRFeaTLA0Mqm91Fm5bI4UUnSLLyYpcxXHjva2hLWg8c2KGoplsrLtkE00PCVL3EuL',
        'client_secret': 'test client secret',
    }

    return render(request, template, context)
