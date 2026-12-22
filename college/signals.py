from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import *

@receiver(post_save, sender=Student)
@receiver(post_save, sender=Teacher)
@receiver(post_save, sender=Department)
@receiver(post_save, sender=Course)
@receiver(post_save, sender=Subject)
@receiver(post_save, sender=Enrollment)

def log_create_update(sender, instance, created, **kwargs):
    model_name = sender.__name__
    if created:
        activity_type = f"New {model_name}"
        description = f"{model_name} record created successfully"
    else:
        activity_type = f"Updated {model_name}"
        description = f"{model_name} record updated successfully"
    ActivityLog.objects.create(activity_type=activity_type,description=description,status="Completed")

@receiver(post_delete, sender=Student)
@receiver(post_delete, sender=Teacher)
@receiver(post_delete, sender=Department)
@receiver(post_delete, sender=Course)
@receiver(post_delete, sender=Subject)
@receiver(post_delete, sender=Enrollment)

def log_delete(sender, instance, **kwargs):
    model_name = sender.__name__
    ActivityLog.objects.create(activity_type=f"Deleted {model_name}",description=f"{model_name} record deleted successfully",status="Completed")