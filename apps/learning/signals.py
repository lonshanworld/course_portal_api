"""
Signals for the Learning Management System.
"""
import logging
from django.db.models.signals import post_save
from django.dispatch import receiver
from apps.learning.models import Enrollment

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Enrollment)
def enrollment_post_save(sender, instance, created, **kwargs):
    """
    Signal handler that logs enrollment events.
    Triggers when an Enrollment record is saved (created or updated).
    """
    if created:
        logger.info(
            f"NEW ENROLLMENT: Student '{instance.student.username}' "
            f"enrolled in course '{instance.course.code}' "
            f"with status '{instance.status}'"
        )
    else:
        logger.info(
            f"ENROLLMENT UPDATE: Student '{instance.student.username}' "
            f"enrollment in course '{instance.course.code}' "
            f"updated to status '{instance.status}' "
            f"with progress {instance.progress_percentage}%"
        )
