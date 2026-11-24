from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver, Signal

from .models import  Profile

@receiver(post_save, sender=User)
def log_profile_created(sender: Signal, instance: Profile, **kwargs)->None:
    instance.user.username = instance.user.username.upper()
    instance.user.save()
    print(f'Created profile for user {instance.user.first_name} ')
