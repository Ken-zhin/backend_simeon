from rest_framework import generics
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer


class StudentAPIView(generics.ListCreateAPIView):
    """Simple ListCreate API view for Student objects.

    This matches the import in the project-level `urls.py` which expects
    a `StudentAPIView` with an `as_view()` method.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    """A simple ModelViewSet for Student used by the DefaultRouter.

    This matches the `router.register(...)` usage in `studentapi/url.py`.
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
