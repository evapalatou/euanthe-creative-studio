from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """
    A user profile model for maintaining default
    customer information.
    """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='userprofile'
    )

    default_full_name = models.CharField(
        max_length=50,
        blank=True,
        default=''
    )

    def __str__(self):
        return self.user.username


@receiver(post_save, sender=get_user_model())
def create_or_update_user_profile(sender, instance, created, **kwargs):
    """
    Create or update the user profile.
    """

    UserProfile.objects.get_or_create(user=instance)