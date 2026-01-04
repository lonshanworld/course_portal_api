"""
Lesson model for the Learning Management System.
"""
from django.db import models
from apps.core.models import TimeStampedModel


class Lesson(TimeStampedModel):
    """
    Lesson model representing a lesson within a course.
    """
    course = models.ForeignKey(
        'learning.Course',
        on_delete=models.CASCADE,
        related_name='lessons'
    )
    title = models.CharField(max_length=255)
    content = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text="Lesson order within the course")
    duration_minutes = models.PositiveIntegerField(help_text="Duration in minutes")
    is_published = models.BooleanField(default=False)

    class Meta:
        ordering = ['course', 'order']
        verbose_name = 'Lesson'
        verbose_name_plural = 'Lessons'
        unique_together = [['course', 'order']]

    def __str__(self):
        return f"{self.course.code} - Lesson {self.order}: {self.title}"
