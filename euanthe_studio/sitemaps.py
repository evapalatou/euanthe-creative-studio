from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from products.models import Product
from services.models import Service


class StaticViewSitemap(Sitemap):
    protocol = 'https'
    priority = 0.7
    changefreq = 'monthly'

    def items(self):
        return [
            'home',
            'products',
            'services',
            'about',
            'contact',
            'faq',
            'privacy_policy',
        ]

    def location(self, item):
        return reverse(item)


class ProductSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Product.objects.filter(is_active=True)

    def location(self, obj):
        return reverse('product_detail', args=[obj.pk])


class ServiceSitemap(Sitemap):
    protocol = 'https'
    changefreq = 'weekly'
    priority = 0.8

    def items(self):
        return Service.objects.filter(is_active=True)

    def location(self, obj):
        return reverse('service_detail', args=[obj.pk])
