from django import forms

from student_system.forms import SHARED_LABELS, SHARED_WIDGETS

from .models import Student


class StudentForm(forms.ModelForm):
    """Add or edit a student record."""

    class Meta:
        model = Student
        fields = [
            "first_name",
            "middle_name",
            "last_name",
            "email",
            "contact_number",
            "gender",
            "course",
            "year_level",
            "address",
        ]
        labels = {
            **SHARED_LABELS,
            "gender": "Gender",
            "course": "Course",
            "year_level": "Year Level",
        }
        widgets = {
            **SHARED_WIDGETS,
            "course": forms.TextInput(attrs={"placeholder": "e.g. BSIT"}),
            # Radio buttons suit the short Male / Female / Not Specified list.
            "gender": forms.RadioSelect(),
            "year_level": forms.Select(),
        }
