"""Form configuration shared by the students and teachers apps.

Six fields appear on both the Student and Teacher forms with the same
wording and input style. Defining them once here keeps StudentForm and
TeacherForm free of repeated label/widget blocks.
"""

from django import forms

# Labels shown above each input. Shared across both forms.
SHARED_LABELS = {
    "first_name": "First Name",
    "middle_name": "Middle Name",
    "last_name": "Last Name",
    "email": "Email Address",
    "contact_number": "Contact Number",
    "address": "Address",
}

# Input style for those same fields. Placeholders act as inline examples.
SHARED_WIDGETS = {
    "first_name": forms.TextInput(attrs={"placeholder": "e.g. Adrian"}),
    "middle_name": forms.TextInput(attrs={"placeholder": "e.g. Mark F."}),
    "last_name": forms.TextInput(attrs={"placeholder": "e.g. Cabic"}),
    "email": forms.EmailInput(attrs={"placeholder": "example@gmail.com"}),
    "contact_number": forms.TextInput(attrs={"placeholder": "0917 123 4567"}),
    "address": forms.Textarea(attrs={"rows": 3, "placeholder": "House no., street, city"}),
}
