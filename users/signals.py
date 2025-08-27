from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Permission
from django.contrib.contenttypes.models import ContentType
from .models import Profile
from blogs.models import Blogs


@receiver(post_save, sender=User)
def create_user_profile_and_permissions(sender, instance, created, **kwargs):
    """
    Automatically create a Profile, make user staff,
    and assign permissions for Blogs model.
    """
    if created:
        # Make user staff to allow admin login
        instance.is_staff = True
        instance.save()

        # Create profile if it does not exist
        Profile.objects.get_or_create(user=instance)

        # Assign add/change/delete permissions for Blogs model
        blog_content_type = ContentType.objects.get_for_model(Blogs)
        permissions = Permission.objects.filter(content_type=blog_content_type)
        instance.user_permissions.set(permissions)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save profile whenever the user object is saved."""
    if hasattr(instance, 'profile'):
        instance.profile.save()
