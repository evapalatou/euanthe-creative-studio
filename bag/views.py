from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages

from products.models import Product

# Create your views here.


def view_bag(request):
    """ A view that renders the bag contents page """

    return render(request, 'bag/bag.html')


def add_to_bag(request, item_id):
    """ Add the specified product to the shopping bag """

    product = Product.objects.get(pk=item_id)

    redirect_url = request.POST.get('redirect_url')
    bag = request.session.get('bag', {})

    # Add one purchase of the product, without increasing duplicates
    bag[str(item_id)] = 1

    request.session['bag'] = bag

    messages.success(request, f'Added {product.name} to your bag')

    return redirect(redirect_url)


def remove_from_bag(request, item_id):
    """ Remove the item from the shopping bag """

    try:
        bag = request.session.get('bag', {})

        bag.pop(str(item_id), None)

        request.session['bag'] = bag

        return HttpResponse(status=200)

    except Exception:
        return HttpResponse(status=500)