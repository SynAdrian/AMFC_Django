import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_system"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")
django.setup()

# The test client sends "Host: testserver", which ALLOWED_HOSTS=[] does not
# cover. Extend it only inside this test process - settings.py stays untouched.
from django.conf import settings
from django.test.utils import setup_test_environment

# Populates response.context so tests can inspect view context variables.
setup_test_environment()
settings.ALLOWED_HOSTS = ["testserver", "localhost", "127.0.0.1"]

from django.test import Client

c = Client()

cases = [
    ("GET", "/", None, "student_list"),
    ("GET", "/students/add/", None, "student_add"),
    ("GET", "/students/1/edit/", None, "student_edit"),
    ("GET", "/students/1/delete/", None, "student_confirm_delete"),
    ("GET", "/?q=cruz", None, "student_list (search)"),
    ("GET", "/?course=BSIT", None, "student_list (course filter)"),
    ("GET", "/?year_level=2", None, "student_list (year filter)"),
    ("GET", "/?page=2", None, "student_list (page 2)"),
    ("GET", "/?q=cruz&page=1", None, "student_list (search+page)"),
    ("GET", "/?q=", None, "student_list (empty search)"),
    ("GET", "/?page=999", None, "student_list (page out of range)"),
    ("GET", "/?year_level=99", None, "student_list (bad year ignored)"),
    ("GET", "/students/add/", None, "student_add (form page)"),
    ("GET", "/teachers/", None, "teacher_list"),
]

for method, url, payload, label in cases:
    try:
        r = c.get(url)
    except Exception as exc:
        # Templates are built in Part 8; a missing one is expected right now.
        name = type(exc).__name__
        pending = "DoesNotExist" in name
        print(
            f"{'PEND' if pending else 'ERR '}  {label:<34} {url:<28}"
            f"{' template pending (Part 8)' if pending else ' ' + name}"
        )
        continue
    note = ""
    if r.status_code == 200:
        ctx = r.context or {}
        if "page_obj" in ctx:
            p = ctx["page_obj"]
            note = f" page={p.number}/{p.paginator.num_pages} rows={len(p.object_list)}"
    print(f"{r.status_code}  {label:<34} {url:<28}{note}")

# --- POST safety: a GET on the delete URL must NOT delete anything ---
from students.models import Student

before = Student.objects.count()
try:
    r = c.get("/students/1/delete/confirm/")
    status = r.status_code
except Exception:
    status = "template pending (Part 8)"
print(f"\nGET delete-confirm -> {status} (no deletion expected)")
after = Student.objects.count()
print(f"student count before={before} after={after} ->", "OK, unchanged" if before == after else "FAIL, data changed!")

# --- search actually filters ---
r = c.get("/?q=cruz")
n = len(r.context["page_obj"].object_list)
print(f"\nsearch 'cruz' -> {n} matching students (expect >0 and <10)")

# --- pagination shows 10 max ---
r = c.get("/")
rows = len(r.context["page_obj"].object_list)
print(f"page 1 default -> {rows} rows (expect 10 with 10+ records... got {rows})")
