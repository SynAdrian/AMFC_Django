from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TeacherForm
from .models import Teacher

# Records shown on each page of the list view.
TEACHERS_PER_PAGE = 10


def teacher_list(request):
    """List teachers, with search, department filter and pagination."""
    teachers = Teacher.objects.all()

    # Search: match the teacher ID, any part of the name, or the email.
    query = request.GET.get("q", "").strip()
    if query:
        teachers = teachers.filter(
            Q(teacher_id__icontains=query)
            | Q(first_name__icontains=query)
            | Q(middle_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
        )

    # Filter by department (exact match, case-insensitive).
    department = request.GET.get("department", "").strip()
    if department:
        teachers = teachers.filter(department__iexact=department)

    # 10 records per page. An invalid or missing page falls back to page 1.
    paginator = Paginator(teachers, TEACHERS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get("page"))

    # Options for the filter dropdown: only departments present in the data.
    departments = (
        Teacher.objects.order_by("department")
        .values_list("department", flat=True)
        .distinct()
    )

    # Current search/filter string without "page", so pagination links keep it.
    querystring = request.GET.copy()
    querystring.pop("page", None)

    context = {
        "page_obj": page_obj,
        "departments": departments,
        "query": query,
        "selected_department": department,
        "querystring": querystring.urlencode(),
    }
    return render(request, "teachers/teacher_list.html", context)


def teacher_detail(request, pk):
    """Display all information for one teacher."""
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(
        request, "teachers/teacher_detail.html", {"teacher": teacher}
    )


def teacher_add(request):
    """Display and process the 'add teacher' form."""
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save()
            messages.success(request, f"Teacher {teacher} was added successfully.")
            return redirect("teacher_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = TeacherForm()

    return render(
        request, "teachers/teacher_form.html", {"form": form, "title": "Add Teacher"}
    )


def teacher_edit(request, pk):
    """Display and process the edit form for one teacher."""
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, f"Teacher {teacher} was updated successfully.")
            return redirect("teacher_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = TeacherForm(instance=teacher)

    return render(
        request, "teachers/teacher_form.html", {"form": form, "title": "Edit Teacher"}
    )


def teacher_confirm_delete(request, pk):
    """Show the confirmation page before a teacher is removed."""
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(
        request, "teachers/teacher_confirm_delete.html", {"teacher": teacher}
    )


def teacher_delete(request, pk):
    """Delete a teacher.

    Only POST may delete. A GET request is sent to the confirmation page
    instead, so no destructive action can happen through a link or prefetch.
    """
    teacher = get_object_or_404(Teacher, pk=pk)

    if request.method == "POST":
        name = str(teacher)
        teacher.delete()
        messages.success(request, f"Teacher {name} was deleted successfully.")
        return redirect("teacher_list")

    return redirect("teacher_confirm_delete", pk=pk)
