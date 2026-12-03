from django.test import TestCase

from .forms import TeacherForm


class TeacherIDGenerationTests(TestCase):
    def test_teacher_form_generates_id_without_user_input(self):
        form = TeacherForm(
            data={
                "first_name": "Noah",
                "middle_name": "",
                "last_name": "Santos",
                "email": "noah@example.com",
                "contact_number": "555-0102",
                "department": "Information Technology",
                "specialization": "Web Development",
                "address": "456 Oak Avenue",
            }
        )

        self.assertNotIn("teacher_id", form.fields)
        self.assertTrue(form.is_valid(), form.errors)
        teacher = form.save()

        self.assertEqual(teacher.teacher_id, f"TCH-{teacher.pk:04d}")
