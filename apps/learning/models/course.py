"""
Course model for the Learning Management System.
"""
from django.db import models
from apps.core.models import TimeStampedModel


class Course(TimeStampedModel):
    """
    Course model representing an educational course.
    """
    title = models.CharField(max_length=255, unique=True)
    description = models.TextField()
    code = models.CharField(max_length=50, unique=True, help_text="Course code (e.g., CS101)")
    duration_weeks = models.PositiveIntegerField(help_text="Duration in weeks")
    is_active = models.BooleanField(default=True)
    max_students = models.PositiveIntegerField(default=30)
    
    # Many-to-Many relationship with User through Enrollment
    students = models.ManyToManyField(
        'auth.User',
        through='learning.Enrollment',
        related_name='enrolled_courses',
        blank=True
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'

    def __str__(self):
        return f"{self.code} - {self.title}"

    @property
    def enrolled_count(self):
        """Return the number of enrolled students."""
        return self.students.count()
