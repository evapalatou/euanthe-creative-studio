from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib import messages

from products.models import Product


def view_bag(request):
    """A view that renders the bag contents page."""

    return render(request, 'bag/bag.html')


def add_to_bag(request, item_id):
    """Add the specified product to the shopping bag."""

    product = get_object_or_404(Product, pk=item_id)

    redirect_url = request.POST.get('redirect_url')
    bag = request.session.get('bag', {})

    if str(item_id) in bag:
        messages.info(request, f'{product.name} is already in your bag.')
    else:
        bag[str(item_id)] = 1

        request.session['bag'] = bag

        # Clear any previously applied promotional code
        request.session.pop('promo_code', None)
        request.session.pop('discount_amount', None)

        messages.success(request, f'Added {product.name} to your bag')

    return redirect(redirect_url)


def remove_from_bag(request, item_id):
    """Remove the item from the shopping bag."""

    try:
        product = get_object_or_404(Product, pk=item_id)

        bag = request.session.get('bag', {})

        bag.pop(str(item_id), None)

        request.session['bag'] = bag

        # Clear any previously applied promotional code
        request.session.pop('promo_code', None)
        request.session.pop('discount_amount', None)

        messages.success(request, f'Removed {product.name} from your bag')

        return HttpResponse(status=200)

    except Exception as e:
        messages.error(request, f'Error removing item: {e}')
        return HttpResponse(status=500)
