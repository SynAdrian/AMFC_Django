from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student

# Records shown on each page of the list view.
STUDENTS_PER_PAGE = 10


def student_list(request):
    """List students, with search, course/year filters and pagination."""
    students = Student.objects.all()

    # Search: match the student ID, any part of the name, or the email.
    query = request.GET.get("q", "").strip()
    if query:
        students = students.filter(
            Q(student_id__icontains=query)
            | Q(first_name__icontains=query)
            | Q(middle_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(email__icontains=query)
        )

    # Filter by course (exact match, case-insensitive).
    course = request.GET.get("course", "").strip()
    if course:
        students = students.filter(course__iexact=course)

    # Filter by year level; only the valid values 1-4 are accepted.
    year_level = request.GET.get("year_level", "").strip()
    if year_level in {"1", "2", "3", "4"}:
        students = students.filter(year_level=year_level)

    # 10 records per page. An invalid or missing page falls back to page 1.
    paginator = Paginator(students, STUDENTS_PER_PAGE)
    page_obj = paginator.get_page(request.GET.get("page"))

    # Options for the filter dropdown: only courses present in the data.
    courses = (
        Student.objects.order_by("course").values_list("course", flat=True).distinct()
    )

    # Current search/filter string without "page", so pagination links keep it.
    querystring = request.GET.copy()
    querystring.pop("page", None)

    context = {
        "page_obj": page_obj,
        # Alias so the current template keeps working until Part 8 rebuilds it.
        "students": page_obj,
        "courses": courses,
        "year_levels": Student.YEAR_LEVEL_CHOICES,
        "query": query,
        "selected_course": course,
        "selected_year_level": year_level,
        "querystring": querystring.urlencode(),
    }
    return render(request, "students/student_list.html", context)


def student_detail(request, pk):
    """Display all information for one student."""
    student = get_object_or_404(Student, pk=pk)
    return render(
        request, "students/student_detail.html", {"student": student}
    )


def student_add(request):
    """Display and process the 'add student' form."""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student {student} was added successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm()

    return render(
        request, "students/student_form.html", {"form": form, "title": "Add Student"}
    )


def student_edit(request, pk):
    """Display and process the edit form for one student."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, f"Student {student} was updated successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm(instance=student)

    return render(
        request, "students/student_form.html", {"form": form, "title": "Edit Student"}
    )


def student_confirm_delete(request, pk):
    """Show the confirmation page before a student is removed."""
    student = get_object_or_404(Student, pk=pk)
    return render(
        request, "students/student_confirm_delete.html", {"student": student}
    )


def student_delete(request, pk):
    """Delete a student.

    Only POST may delete. A GET request is sent to the confirmation page
    instead, so no destructive action can happen through a link or prefetch.
    """
    student = get_object_or_404(Student, pk=pk)

    if request.method == "POST":
        name = str(student)
        student.delete()
        messages.success(request, f"Student {name} was deleted successfully.")
        return redirect("student_list")

    return redirect("student_confirm_delete", pk=pk)
