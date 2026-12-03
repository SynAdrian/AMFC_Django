from django.test import TestCase

from .forms import StudentForm


class StudentIDGenerationTests(TestCase):
    def test_student_form_generates_id_without_user_input(self):
        form = StudentForm(
            data={
                "first_name": "Ava",
                "middle_name": "",
                "last_name": "Reyes",
                "email": "ava@example.com",
                "contact_number": "555-0101",
                "gender": "F",
                "course": "BSIT",
                "year_level": 1,
                "address": "123 Main Street",
            }
        )

        self.assertNotIn("student_id", form.fields)
        self.assertTrue(form.is_valid(), form.errors)
        student = form.save()

        self.assertEqual(student.student_id, f"STU-{student.pk:04d}")
