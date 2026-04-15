from rest_framework import viewsets
from .models import University, Course, UniversityCourse
from .serializers import (UniversitySerializer, CourseSerializer, UniversityCourseSerializer)

from rest_framework.decorators import action
from rest_framework.response import Response

from django.db.models import Avg

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from rest_framework.filters import SearchFilter

class UniversityViewSet(viewsets.ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class UniversityCourseViewSet(viewsets.ModelViewSet):
    queryset = UniversityCourse.objects.all()
    serializer_class = UniversityCourseSerializer

    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filter_fields = ['semester', 'course__title']
    ordering_fields = ['duration_weeks']
    search_fields = ['course__title', 'university__name']

    @action(detail=True, methods=['get'])
    def course(self, request, pk=None):
        university = self.get_object()
        university_courses = UniversityCourse.objects.filter(university=university)

        data = [
            {
                'course': uc.course.title,
                'semester': uc.semester,
                'duration_weeks': uc.duration_weeks
            }
            for uc in university_courses
        ]

        return Response(data)

@action(detail=True, methods=['get'])
def course_stats(self, request, pk=None):
    university = self.get_object()
    qs = UniversityCourse.objects.filter(university=university)

    total = qs.count()
    avg = qs.aggregate(avg=Avg('duration_weeks'))['avg']

    return Response({
        'total_courses': total,
        'average_duration': avg
    })