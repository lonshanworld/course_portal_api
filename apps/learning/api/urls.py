"""
URL routing for the Learning Management System API.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .viewsets import CourseViewSet, LessonViewSet, EnrollmentViewSet

# Create a router and register our viewsets with it
router = DefaultRouter()
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')

# The API URLs are determined automatically by the router
urlpatterns = [
    path('', include(router.urls)),
]
