import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_system"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")
django.setup()

from students.forms import StudentForm
from teachers.forms import TeacherForm


def show(title, form):
    print(f"--- {title} ---")
    for name, field in form.fields.items():
        label = field.label
        widget = type(field.widget).__name__
        required = "REQUIRED" if field.required else "optional"
        print(f"  {name:<18} label={label!r:<24} widget={widget:<14} {required}")
    print()


show("StudentForm (empty)", StudentForm())
show("TeacherForm (empty)", TeacherForm())

# --- validation tests against the real PostgreSQL-backed models ---

print("=== VALIDATION TESTS ===")

# 1. valid student should be fully valid
valid_student = {
    "student_id": "STU-9999",
    "first_name": "Test",
    "middle_name": "",
    "last_name": "Student",
    "email": "test9999@example.com",
    "contact_number": "09171234567",
    "gender": "M",
    "course": "BSIT",
    "year_level": "2",
    "address": "Test address",
}
form = StudentForm(data=valid_student)
print("valid student ->", "VALID" if form.is_valid() else f"INVALID {form.errors}")

# 2. empty submission
form = StudentForm(data={})
print("empty submit  ->", "INVALID (errors: %d)" % len(form.errors) if not form.is_valid() else "VALID (unexpected)")

# 3. invalid email
bad = dict(valid_student, email="not-an-email")
form = StudentForm(data=bad)
print("bad email     ->", "INVALID" if not form.is_valid() and "email" in form.errors else "MISSING ERROR")

# 4. duplicate student id (STU-0001 exists in the database)
dup_id = dict(valid_student, student_id="STU-0001")
form = StudentForm(data=dup_id)
print("dup student_id->", "INVALID" if not form.is_valid() and "student_id" in form.errors else "MISSING ERROR")

# 5. duplicate email (ian25@gmail.com exists)
dup_email = dict(valid_student, email="ian25@gmail.com")
form = StudentForm(data=dup_email)
print("dup email     ->", "INVALID" if not form.is_valid() and "email" in form.errors else "MISSING ERROR")

# 6. year level out of range
bad_year = dict(valid_student, year_level="5")
form = StudentForm(data=bad_year)
print("year level=5  ->", "INVALID" if not form.is_valid() and "year_level" in form.errors else "MISSING ERROR")

# 7. invalid name characters
bad_name = dict(valid_student, first_name="Robert123!")
form = StudentForm(data=bad_name)
print("bad name      ->", "INVALID" if not form.is_valid() and "first_name" in form.errors else "MISSING ERROR")

# 8. duplicate teacher id check on TeacherForm (empty table -> no dup yet)
t = {
    "teacher_id": "TCH-0001",
    "first_name": "Ana",
    "middle_name": "",
    "last_name": "Santos",
    "email": "ana@example.com",
    "contact_number": "09170000000",
    "department": "Information Technology",
    "specialization": "Web Development",
    "address": "Manila",
}
form = TeacherForm(data=t)
print("valid teacher ->", "VALID" if form.is_valid() else f"INVALID {form.errors}")
