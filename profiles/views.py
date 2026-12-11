from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch, Avg, Count

from .models import UserProfile
from .forms import UserProfileForm
from checkout.models import Order, OrderLineItem
from products.models import Product, Rating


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
    """ Display each purchased product once, with its ratings. """

    user_ratings = Rating.objects.filter(user=request.user)

    user_purchases = OrderLineItem.objects.filter(
        order__user=request.user,
        order__paid=True
    ).select_related(
        'order'
    ).order_by('-order__date')

    downloads = Product.objects.filter(
        orderlineitem__order__user=request.user,
        orderlineitem__order__paid=True
    ).distinct().annotate(
        average_rating=Avg('ratings__rating'),
        rating_count=Count('ratings', distinct=True)
    ).prefetch_related(
        Prefetch(
            'ratings',
            queryset=user_ratings,
            to_attr='user_ratings'
        ),
        Prefetch(
            'orderlineitem_set',
            queryset=user_purchases,
            to_attr='user_purchases'
        )
    )

    template = 'profiles/downloads.html'
    context = {
        'downloads': downloads,
    }

    return render(request, template, context)


@login_required
def add_rating(request, product_id):
    """ Allow a customer to rate a product they have purchased. """

    if request.method != 'POST':
        return redirect('downloads')

    product = get_object_or_404(Product, pk=product_id)

    purchased = OrderLineItem.objects.filter(
        order__user=request.user,
        order__paid=True,
        product=product
    ).exists()

    if not purchased:
        messages.error(
            request,
            'You can only rate products you have purchased.'
        )
        return redirect('downloads')

    rating_value = request.POST.get('rating')

    try:
        rating_value = int(rating_value)
    except (TypeError, ValueError):
        messages.error(request, 'Please select a valid rating.')
        return redirect('downloads')

    if rating_value not in range(1, 6):
        messages.error(
            request,
            'Please select a rating between 1 and 5.'
        )
        return redirect('downloads')

    rating, created = Rating.objects.get_or_create(
        product=product,
        user=request.user,
        defaults={'rating': rating_value}
    )

    if created:
        messages.success(
            request,
            f'Thank you for rating {product.name}!'
        )
    else:
        messages.info(
            request,
            'You have already rated this product.'
        )

    return redirect('downloads')