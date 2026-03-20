from django.urls import path
from . import views

urlpatterns = [
    path("result/<int:roll>/", views.student_result, name="student-result"),
    path("performance/", views.student_performance, name="student-performance"),
    path("subjects/<int:roll>/", views.student_subjects, name="student-subjects"),
    path("students/search/", views.student_search, name="student-search"),
]
