from django.urls import path

from .views import (
    student_add,
    student_confirm_delete,
    student_delete,
    student_detail,
    student_edit,
    student_list,
)

urlpatterns = [
    path("", student_list, name="student_list"),
    path("students/add/", student_add, name="student_add"),
    path("students/<int:pk>/", student_detail, name="student_detail"),
    path("students/<int:pk>/edit/", student_edit, name="student_edit"),
    path(
        "students/<int:pk>/delete/",
        student_confirm_delete,
        name="student_confirm_delete",
    ),
    path(
        "students/<int:pk>/delete/confirm/",
        student_delete,
        name="student_delete",
    ),
]
