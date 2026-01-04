"""
ViewSets for the Learning Management System API.
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from apps.learning.models import Course, Lesson, Enrollment
from .serializers import (
    CourseSerializer,
    CourseListSerializer,
    LessonSerializer,
    EnrollmentSerializer,
    EnrollmentListSerializer
)


class CourseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Course instances.
    Provides CRUD operations and custom actions for courses.
    """
    queryset = Course.objects.all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'duration_weeks']
    search_fields = ['title', 'code', 'description']
    ordering_fields = ['created_at', 'title', 'code']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """
        Return appropriate serializer class based on action.
        """
        if self.action == 'list':
            return CourseListSerializer
        return CourseSerializer
    
    @action(detail=True, methods=['get'])
    def lessons(self, request, pk=None):
        """
        Custom action to get all lessons for a specific course.
        """
        course = self.get_object()
        lessons = course.lessons.all()
        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def enrollments(self, request, pk=None):
        """
        Custom action to get all enrollments for a specific course.
        """
        course = self.get_object()
        enrollments = course.enrollments.all()
        serializer = EnrollmentListSerializer(enrollments, many=True)
        return Response(serializer.data)


class LessonViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Lesson instances.
    Provides CRUD operations for lessons.
    """
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['course', 'is_published']
    search_fields = ['title', 'content']
    ordering_fields = ['order', 'created_at']
    ordering = ['course', 'order']


class EnrollmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing Enrollment instances.
    Provides CRUD operations and custom actions for enrollments.
    """
    queryset = Enrollment.objects.select_related('student', 'course').all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'student', 'course']
    search_fields = ['student__username', 'course__code', 'course__title']
    ordering_fields = ['enrolled_at', 'status']
    ordering = ['-enrolled_at']
    
    def get_serializer_class(self):
        """
        Return appropriate serializer class based on action.
        """
        if self.action == 'list':
            return EnrollmentListSerializer
        return EnrollmentSerializer
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """
        Custom action to mark an enrollment as completed.
        """
        enrollment = self.get_object()
        enrollment.status = 'completed'
        enrollment.progress_percentage = 100
        enrollment.save()
        
        serializer = self.get_serializer(enrollment)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def update_progress(self, request, pk=None):
        """
        Custom action to update enrollment progress.
        """
        enrollment = self.get_object()
        progress = request.data.get('progress_percentage')
        
        if progress is None:
            return Response(
                {'error': 'progress_percentage is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            progress = int(progress)
            if not 0 <= progress <= 100:
                raise ValueError
        except (ValueError, TypeError):
            return Response(
                {'error': 'progress_percentage must be an integer between 0 and 100'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        enrollment.progress_percentage = progress
        if progress == 100 and enrollment.status != 'completed':
            enrollment.status = 'completed'
        enrollment.save()
        
        serializer = self.get_serializer(enrollment)
        return Response(serializer.data)
