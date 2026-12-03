import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_system"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")
django.setup()

from django.db import connection

from students.models import Student

print("=== STUDENT ROWS AFTER MIGRATION ===")
for s in Student.objects.all():
    print(
        f"  pk={s.pk} id={s.student_id} name={s.first_name!r}/{s.middle_name!r}/{s.last_name!r} "
        f"gender={s.gender} year={s.year_level} course={s.course} email={s.email} "
        f"created={s.date_created:%Y-%m-%d}"
    )
print("COUNT:", Student.objects.count())

cur = connection.cursor()
cur.execute(
    "SELECT column_name, data_type, is_nullable FROM information_schema.columns "
    "WHERE table_name='students_student' ORDER BY ordinal_position;"
)
print("\n=== COLUMNS ===")
for r in cur.fetchall():
    print("  ", r)

cur.execute(
    "SELECT conname, contype FROM pg_constraint WHERE conrelid='students_student'::regclass;"
)
print("\n=== CONSTRAINTS ===")
for r in cur.fetchall():
    print("  ", r)

cur.execute("SELECT COUNT(*) FROM teachers_teacher;")
print("\nTEACHER ROWS:", cur.fetchone()[0])
