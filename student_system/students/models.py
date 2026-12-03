from django.db import models

from student_system.validators import name_validator


class Student(models.Model):
    """A student enrolled in the school."""

    GENDER_CHOICES = [
        ("M", "Male"),
        ("F", "Female"),
        ("NS", "Not Specified"),
    ]
    YEAR_LEVEL_CHOICES = [
        (1, "1st Year"),
        (2, "2nd Year"),
        (3, "3rd Year"),
        (4, "4th Year"),
    ]

    student_id = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="Student ID",
        help_text="e.g. STU-0001",
    )
    first_name = models.CharField(max_length=100, validators=[name_validator])
    middle_name = models.CharField(
        max_length=100, blank=True, validators=[name_validator]
    )
    last_name = models.CharField(max_length=100, validators=[name_validator])
    email = models.EmailField(unique=True, verbose_name="Email Address")
    contact_number = models.CharField(max_length=20, verbose_name="Contact Number")
    gender = models.CharField(max_length=2, choices=GENDER_CHOICES)
    course = models.CharField(max_length=100)
    year_level = models.PositiveSmallIntegerField(
        choices=YEAR_LEVEL_CHOICES, verbose_name="Year Level"
    )
    address = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True, verbose_name="Date Created")

    class Meta:
        ordering = ["last_name", "first_name"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(year_level__gte=1, year_level__lte=4),
                name="student_year_level_1_to_4",
            ),
        ]

    def __str__(self):
        # Full name, skipping the middle name when it is blank.
        return " ".join(
            part for part in (self.first_name, self.middle_name, self.last_name) if part
        )
