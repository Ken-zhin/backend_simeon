from django.urls import path, include
from . import views   
from rest_framework.routers import DefaultRouter
from .views import StudentAPIView

router = DefaultRouter()
router.register(r'students', views.StudentViewSet, basename='student')

urlpatterns = [
    path('', include(router.urls)),
    path('student-api/', StudentAPIView.as_view(), name='student-api'),
]
