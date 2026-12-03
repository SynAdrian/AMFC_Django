# Hand-written migration: expand Student to the full required field set while
# preserving the rows that already exist in PostgreSQL.
#
# The operations are deliberately ordered:
#   1. add the new columns (one-off defaults only fill the existing rows),
#   2. split the legacy single "name" value into first/middle/last name and
#      assign a unique student_id,
#   3. drop the old "name" and "age" columns,
#   4. add the unique constraints only after the data is known to be valid.
#
# NOTE: step 3 permanently removes the "age" values. A full backup was taken at
# backups/student_information_db_backup.sql before this migration was applied.

from django.db import migrations, models
import django.utils.timezone

from student_system.validators import name_validator


def split_names_and_assign_ids(apps, schema_editor):
    """Fill the new columns from the legacy single 'name' value."""
    Student = apps.get_model("students", "Student")
    for student in Student.objects.all():
        parts = student.name.split()
        student.first_name = parts[0] if parts else ""
        # Everything between the first and last word, e.g. "Mark F." or "Dela".
        student.middle_name = " ".join(parts[1:-1]) if len(parts) > 2 else ""
        student.last_name = parts[-1] if len(parts) > 1 else ""
        student.student_id = "STU-%04d" % student.pk
        student.save(
            update_fields=["first_name", "middle_name", "last_name", "student_id"]
        )


def rebuild_names(apps, schema_editor):
    """Best-effort reverse: join the parts back into a single 'name'.

    The dropped 'age' values cannot be recovered here - restore the pg_dump
    backup instead if the whole migration must be undone.
    """
    Student = apps.get_model("students", "Student")
    for student in Student.objects.all():
        student.name = " ".join(
            part
            for part in (student.first_name, student.middle_name, student.last_name)
            if part
        )
        student.save(update_fields=["name"])


class Migration(migrations.Migration):

    dependencies = [
        ("students", "0002_alter_student_email"),
    ]

    operations = [
        # --- 1. new columns; one-off defaults only apply to existing rows ---
        migrations.AddField(
            model_name="student",
            name="student_id",
            field=models.CharField(
                default="",
                help_text="e.g. STU-0001",
                max_length=20,
                verbose_name="Student ID",
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="first_name",
            field=models.CharField(
                default="", max_length=100, validators=[name_validator]
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="middle_name",
            field=models.CharField(
                blank=True,
                default="",
                max_length=100,
                validators=[name_validator],
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="last_name",
            field=models.CharField(
                default="", max_length=100, validators=[name_validator]
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="contact_number",
            field=models.CharField(
                default="", max_length=20, verbose_name="Contact Number"
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="gender",
            field=models.CharField(
                choices=[("M", "Male"), ("F", "Female"), ("NS", "Not Specified")],
                default="NS",
                max_length=2,
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="year_level",
            field=models.PositiveSmallIntegerField(
                choices=[
                    (1, "1st Year"),
                    (2, "2nd Year"),
                    (3, "3rd Year"),
                    (4, "4th Year"),
                ],
                default=1,
                verbose_name="Year Level",
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="address",
            field=models.TextField(default=""),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="student",
            name="date_created",
            field=models.DateTimeField(
                auto_now_add=True,
                default=django.utils.timezone.now,
                verbose_name="Date Created",
            ),
            preserve_default=False,
        ),
        # --- 2. copy the legacy data into the new columns ---
        migrations.RunPython(split_names_and_assign_ids, rebuild_names),
        # --- 3. drop the old columns (age data is gone - see backup note) ---
        migrations.RemoveField(model_name="student", name="name"),
        migrations.RemoveField(model_name="student", name="age"),
        # --- 4. unique constraints, once the data is guaranteed valid ---
        migrations.AlterField(
            model_name="student",
            name="student_id",
            field=models.CharField(
                help_text="e.g. STU-0001",
                max_length=20,
                unique=True,
                verbose_name="Student ID",
            ),
        ),
        migrations.AlterField(
            model_name="student",
            name="email",
            field=models.EmailField(
                max_length=254, unique=True, verbose_name="Email Address"
            ),
        ),
        # --- 5. year level must stay between 1 and 4 (also in choices) ---
        migrations.AddConstraint(
            model_name="student",
            constraint=models.CheckConstraint(
                condition=models.Q(("year_level__gte", 1), ("year_level__lte", 4)),
                name="student_year_level_1_to_4",
            ),
        ),
        # --- 6. deterministic list order, required for stable pagination ---
        migrations.AlterModelOptions(
            name="student",
            options={"ordering": ["last_name", "first_name"]},
        ),
    ]
