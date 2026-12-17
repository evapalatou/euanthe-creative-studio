from django.conf import settings
from django.db import models

from storage_backends import PublicMediaStorage, PrivateMediaStorage


class Service(models.Model):
    name = models.CharField(max_length=254)
    description = models.TextField()
    deliverables = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    delivery_time = models.CharField(max_length=254)
    image = models.ImageField(
        storage=PublicMediaStorage(),
        null=True,
        blank=True
    )
    example_image_1 = models.ImageField(
        storage=PublicMediaStorage(),
        null=True,
        blank=True
    )
    example_image_2 = models.ImageField(
        storage=PublicMediaStorage(),
        null=True,
        blank=True
    )
    example_image_3 = models.ImageField(
        storage=PublicMediaStorage(),
        null=True,
        blank=True
    )
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Enquiry(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Declined', 'Declined'),
        ('In Progress', 'In Progress'),
        ('Delivered', 'Delivered'),
        ('Withdrawn', 'Withdrawn'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('Unpaid', 'Unpaid'),
        ('Paid', 'Paid'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='enquiries'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='enquiries'
    )
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    payment_status = models.CharField(
        max_length=50,
        choices=PAYMENT_STATUS_CHOICES,
        default='Unpaid'
    )
    progress_note = models.TextField(blank=True)
    completed_file = models.FileField(
        storage=PrivateMediaStorage(),
        null=True,
        blank=True
    )
    completed_file_display_name = models.CharField(
        max_length=254,
        blank=True,
        default=''
    )
    
    stripe_pid = models.CharField(max_length=254, blank=True, default='')
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Enquiries'

    def __str__(self):
        return f'Enquiry {self.id} - {self.service.name}'