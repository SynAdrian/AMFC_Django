from django.urls import path

from .views import (
    teacher_add,
    teacher_confirm_delete,
    teacher_delete,
    teacher_detail,
    teacher_edit,
    teacher_list,
)

# Mounted at "teachers/" in the project URLconf, so every path here is
# relative to /teachers/.
urlpatterns = [
    path("", teacher_list, name="teacher_list"),
    path("add/", teacher_add, name="teacher_add"),
    path("<int:pk>/", teacher_detail, name="teacher_detail"),
    path("<int:pk>/edit/", teacher_edit, name="teacher_edit"),
    path(
        "<int:pk>/delete/",
        teacher_confirm_delete,
        name="teacher_confirm_delete",
    ),
    path(
        "<int:pk>/delete/confirm/",
        teacher_delete,
        name="teacher_delete",
    ),
]
