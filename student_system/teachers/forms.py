from django import forms

from student_system.forms import SHARED_LABELS, SHARED_WIDGETS

from .models import Teacher


class TeacherForm(forms.ModelForm):
    """Add or edit a teacher record."""

    class Meta:
        model = Teacher
        fields = [
            "teacher_id",
            "first_name",
            "middle_name",
            "last_name",
            "email",
            "contact_number",
            "department",
            "specialization",
            "address",
        ]
        labels = {
            **SHARED_LABELS,
            "teacher_id": "Teacher ID",
            "department": "Department",
            "specialization": "Specialization",
        }
        widgets = {
            **SHARED_WIDGETS,
            "teacher_id": forms.TextInput(attrs={"placeholder": "TCH-0001"}),
            "department": forms.TextInput(
                attrs={"placeholder": "e.g. Information Technology"}
            ),
            "specialization": forms.TextInput(
                attrs={"placeholder": "e.g. Web Development"}
            ),
        }
