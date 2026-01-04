"""
Admin configuration for the Learning Management System.
"""
from django.contrib import admin
from apps.learning.models import Course, Lesson, Enrollment


class LessonInline(admin.TabularInline):
    """
    Inline admin for Lessons within Course admin.
    """
    model = Lesson
    extra = 1
    fields = ['title', 'order', 'duration_minutes', 'is_published']
    ordering = ['order']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """
    Custom admin for Course model with inline Lessons.
    """
    list_display = [
        'code',
        'title',
        'duration_weeks',
        'is_active',
        'max_students',
        'enrolled_count',
        'created_at'
    ]
    list_filter = ['is_active', 'duration_weeks', 'created_at']
    search_fields = ['title', 'code', 'description']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at', 'enrolled_count']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'code', 'description')
        }),
        ('Configuration', {
            'fields': ('duration_weeks', 'max_students', 'is_active')
        }),
        ('Metadata', {
            'fields': ('enrolled_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    """
    Admin for Lesson model.
    """
    list_display = [
        'title',
        'course',
        'order',
        'duration_minutes',
        'is_published',
        'created_at'
    ]
    list_filter = ['is_published', 'course', 'created_at']
    search_fields = ['title', 'content', 'course__title']
    ordering = ['course', 'order']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Lesson Information', {
            'fields': ('course', 'title', 'content')
        }),
        ('Configuration', {
            'fields': ('order', 'duration_minutes', 'is_published')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """
    Admin for Enrollment model.
    """
    list_display = [
        'student',
        'course',
        'status',
        'progress_percentage',
        'grade',
        'enrolled_at'
    ]
    list_filter = ['status', 'enrolled_at', 'course']
    search_fields = [
        'student__username',
        'student__email',
        'course__title',
        'course__code'
    ]
    ordering = ['-enrolled_at']
    readonly_fields = ['enrolled_at', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Enrollment Information', {
            'fields': ('student', 'course', 'status')
        }),
        ('Progress', {
            'fields': ('progress_percentage', 'grade', 'completed_at')
        }),
        ('Metadata', {
            'fields': ('enrolled_at', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
