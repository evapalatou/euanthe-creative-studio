import os
import time
import cloudinary.utils

from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Avg, Count
from django.db.models.functions import Lower
from django.http import Http404

from .models import Product, Category
from .forms import ProductForm
from checkout.models import OrderLineItem


def all_products(request):
    """A view to show all products, including sorting and search queries."""

    if request.user.is_authenticated and request.user.is_superuser:
        products = Product.objects.all()
    else:
        products = Product.objects.filter(is_active=True)

    products = products.annotate(
        average_rating=Avg('ratings__rating'),
        rating_count=Count('ratings', distinct=True)
    )

    query = None
    categories = None
    sort = None
    direction = None

    if request.GET:
        if 'sort' in request.GET:
            sortkey = request.GET['sort']
            sort = sortkey

            if sortkey == 'category':
                sortkey = 'category__name'

            if sortkey == 'name':
                sortkey = 'lower_name'
                products = products.annotate(lower_name=Lower('name'))

            if 'direction' in request.GET:
                direction = request.GET['direction']
                if direction == 'desc':
                    sortkey = f'-{sortkey}'

            products = products.order_by(sortkey)

        if 'category' in request.GET:
            categories = request.GET['category'].split(',')
            products = products.filter(category__name__in=categories)
            categories = Category.objects.filter(name__in=categories)

        if 'q' in request.GET:
            query = request.GET['q']
            if not query:
                messages.error(
                    request,
                    "You didn't enter any search criteria!"
                )
                return redirect(reverse('products'))

            queries = (
                Q(name__icontains=query)
                | Q(description__icontains=query)
            )
            products = products.filter(queries)

    current_sorting = f'{sort}_{direction}'

    context = {
        'products': products,
        'search_term': query,
        'current_categories': categories,
        'current_sorting': current_sorting,
    }

    return render(request, 'products/products.html', context)


def product_detail(request, product_id):
    """A view to show individual product details and its rating."""

    products = Product.objects.annotate(
        average_rating=Avg('ratings__rating'),
        rating_count=Count('ratings')
    )

    if not (request.user.is_authenticated and request.user.is_superuser):
        products = products.filter(is_active=True)

    product = get_object_or_404(products, pk=product_id)

    context = {
        'product': product,
    }

    return render(request, 'products/product_detail.html', context)


@login_required
def download_product(request, product_id):
    """Allow customers to download products from paid orders only."""

    product = get_object_or_404(Product, pk=product_id)

    has_access = OrderLineItem.objects.filter(
        product=product,
        order__user=request.user,
        order__paid=True
    ).exists()

    if not has_access or not product.file:
        raise Http404

    filename = product.file.name
    extension = os.path.splitext(filename)[1].lstrip('.').lower()

    if filename.startswith(('image/', 'video/')):
        resource_type, asset_name = filename.split('/', 1)
        public_id = os.path.splitext(asset_name)[0]
    else:
        resource_type = 'video' if extension == 'mp4' else 'image'
        public_id = f'euanthe/masters/product-{product.id}'

    if extension not in ('jpg', 'jpeg', 'png', 'mp4'):
        raise Http404

    download_url = cloudinary.utils.private_download_url(
        public_id,
        extension,
        resource_type=resource_type,
        type='authenticated',
        expires_at=int(time.time()) + 600,
        attachment=True,
    )

    return redirect(download_url)


@login_required
def add_product(request):
    """Add a product to the store."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only store owners can do that.')
        return redirect(reverse('home'))

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():
            product = form.save()
            messages.success(request, 'Successfully added product!')
            return redirect(reverse('product_detail', args=[product.id]))

        else:
            for field, errors in form.errors.items():
                field_label = (
                    form.fields[field].label
                    if field != '__all__'
                    else 'Form'
                )

                for error in errors:
                    messages.error(
                        request,
                        f'{field_label}: {error}'
                    )

    else:
        form = ProductForm()

    template = 'products/add_product.html'
    context = {
        'form': form,
    }

    return render(request, template, context)


@login_required
def edit_product(request, product_id):
    """Edit a product in the store."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only store owners can do that.')
        return redirect(reverse('home'))

    product = get_object_or_404(Product, pk=product_id)

    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Successfully updated product!')
            return redirect(reverse('product_detail', args=[product.id]))

        else:
            for field, errors in form.errors.items():
                field_label = (
                    form.fields[field].label
                    if field != '__all__'
                    else 'Form'
                )

                for error in errors:
                    messages.error(
                        request,
                        f'{field_label}: {error}'
                    )

    else:
        form = ProductForm(instance=product)
        messages.info(request, f'You are editing {product.name}')

    template = 'products/edit_product.html'

    context = {
        'form': form,
        'product': product,
    }

    return render(request, template, context)


@login_required
def delete_product(request, product_id):
    """Delete a product from the store."""

    if not request.user.is_superuser:
        messages.error(request, 'Sorry, only store owners can do that.')
        return redirect(reverse('home'))

    product = get_object_or_404(Product, pk=product_id)
    product.delete()
    messages.success(request, 'Product deleted!')

    return redirect(reverse('products'))
    