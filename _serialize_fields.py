import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_system"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")
django.setup()

from django.db.migrations.writer import MigrationWriter

from students.models import Student
from teachers.models import Teacher

for cls in (Student, Teacher):
    print(f"=== {cls.__name__} ===")
    for f in cls._meta.fields:
        text, imports = MigrationWriter.serialize(f)
        print(f"    # {f.name}")
        print(f"    {text}")
        for imp in sorted(imports):
            print(f"    # import: {imp}")
    for c in cls._meta.constraints:
        text, imports = MigrationWriter.serialize(c)
        print(f"    # constraint: {text}")
        for imp in sorted(imports):
            print(f"    # import: {imp}")
    print()
