"""
Serializers for the Learning Management System API.
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.learning.models import Course, Lesson, Enrollment

User = get_user_model()


class LessonSerializer(serializers.ModelSerializer):
    """
    Serializer for Lesson model.
    """
    class Meta:
        model = Lesson
        fields = [
            'id',
            'course',
            'title',
            'content',
            'order',
            'duration_minutes',
            'is_published',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class CourseSerializer(serializers.ModelSerializer):
    """
    Serializer for Course model with nested lessons.
    """
    lessons = LessonSerializer(many=True, read_only=True)
    enrolled_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Course
        fields = [
            'id',
            'title',
            'description',
            'code',
            'duration_weeks',
            'is_active',
            'max_students',
            'enrolled_count',
            'lessons',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class CourseListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for Course list views.
    """
    enrolled_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Course
        fields = [
            'id',
            'title',
            'code',
            'duration_weeks',
            'is_active',
            'enrolled_count',
            'created_at'
        ]


class StudentSerializer(serializers.ModelSerializer):
    """
    Serializer for User model (as Student).
    """
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class EnrollmentSerializer(serializers.ModelSerializer):
    """
    Serializer for Enrollment model with nested relationships.
    """
    student = StudentSerializer(read_only=True)
    course = CourseListSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        source='student',
        write_only=True
    )
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='course',
        write_only=True
    )
    
    class Meta:
        model = Enrollment
        fields = [
            'id',
            'student',
            'course',
            'student_id',
            'course_id',
            'status',
            'enrolled_at',
            'completed_at',
            'grade',
            'progress_percentage',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['enrolled_at', 'created_at', 'updated_at']
    
    def validate(self, attrs):
        """
        Validate that the course has available slots.
        """
        course = attrs.get('course')
        if course and course.enrolled_count >= course.max_students:
            raise serializers.ValidationError(
                "This course has reached maximum enrollment capacity."
            )
        return attrs


class EnrollmentListSerializer(serializers.ModelSerializer):
    """
    Lightweight serializer for Enrollment list views.
    """
    student_name = serializers.CharField(source='student.username', read_only=True)
    course_code = serializers.CharField(source='course.code', read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)
    
    class Meta:
        model = Enrollment
        fields = [
            'id',
            'student_name',
            'course_code',
            'course_title',
            'status',
            'enrolled_at',
            'progress_percentage'
        ]
