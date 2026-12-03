from uuid import uuid4

from django.db import models, router, transaction

from student_system.validators import name_validator


class Teacher(models.Model):
    """A teacher employed by the school."""

    teacher_id = models.CharField(
        max_length=20,
        unique=True,
        blank=True,
        editable=False,
        verbose_name="Teacher ID",
        help_text="e.g. TCH-0001",
    )
    first_name = models.CharField(max_length=100, validators=[name_validator])
    middle_name = models.CharField(
        max_length=100, blank=True, validators=[name_validator]
    )
    last_name = models.CharField(max_length=100, validators=[name_validator])
    email = models.EmailField(unique=True, verbose_name="Email Address")
    contact_number = models.CharField(max_length=20, verbose_name="Contact Number")
    department = models.CharField(max_length=100, verbose_name="Department")
    specialization = models.CharField(
        max_length=100, verbose_name="Specialization"
    )
    address = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True, verbose_name="Date Created")

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        # Full name, skipping the middle name when it is blank.
        return " ".join(
            part for part in (self.first_name, self.middle_name, self.last_name) if part
        )

    def save(self, *args, **kwargs):
        if not self._state.adding or self.teacher_id:
            return super().save(*args, **kwargs)

        using = kwargs.get("using") or router.db_for_write(type(self), instance=self)
        with transaction.atomic(using=using):
            self.teacher_id = f"TCH-{uuid4().hex[:16]}"
            super().save(*args, **kwargs)
            self.teacher_id = f"TCH-{self.pk:04d}"
            super().save(using=using, update_fields=["teacher_id"])
