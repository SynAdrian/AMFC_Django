from django.test import TestCase
from django.urls import reverse

from .forms import TeacherForm
from .models import Teacher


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


class TeacherDetailTests(TestCase):
    def test_teacher_detail_displays_record(self):
        teacher = Teacher.objects.create(
            first_name="Noah",
            middle_name="",
            last_name="Santos",
            email="noah-detail@example.com",
            contact_number="555-0102",
            department="Information Technology",
            specialization="Web Development",
            address="456 Oak Avenue",
        )

        response = self.client.get(reverse("teacher_detail", args=[teacher.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Noah Santos")
        self.assertContains(response, teacher.teacher_id)
        self.assertContains(response, "456 Oak Avenue")
