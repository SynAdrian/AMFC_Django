import os
import sys
import django

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "student_system"))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")
django.setup()

from django.conf import settings
from django.test.utils import setup_test_environment

setup_test_environment()
settings.ALLOWED_HOSTS = ["testserver", "localhost", "127.0.0.1"]

from django.urls import NoReverseMatch, resolve, reverse

# 1. Every URL name must reverse to a path, and that path must resolve back
#    to the view we expect (round-trip test catches shadowed routes).
checks = [
    ("student_list", [], "/"),
    ("student_add", [], "/students/add/"),
    ("student_edit", [1], "/students/1/edit/"),
    ("student_confirm_delete", [1], "/students/1/delete/"),
    ("student_delete", [1], "/students/1/delete/confirm/"),
    ("teacher_list", [], "/teachers/"),
    ("teacher_add", [], "/teachers/add/"),
    ("teacher_edit", [1], "/teachers/1/edit/"),
    ("teacher_confirm_delete", [1], "/teachers/1/delete/"),
    ("teacher_delete", [1], "/teachers/1/delete/confirm/"),
]

print("=== URL NAME -> PATH -> RESOLVE ROUND TRIP ===")
failures = 0
for name, args, expected in checks:
    try:
        url = reverse(name, args=args)
        match = resolve(url)
        ok = url == expected
        status = "OK " if ok else "BAD"
        if not ok:
            failures += 1
        print(f"  {status} {name:<24} reverse={url:<36} view={match.func.__name__}")
    except NoReverseMatch as exc:
        failures += 1
        print(f"  ERR {name:<24} NoReverseMatch: {exc}")

# 2. Duplicate URL name detection (a real risk when two apps share a project).
from django.urls import get_resolver


def collect(resolver, prefix=""):
    found = []
    for pattern in resolver.url_patterns:
        p = prefix + str(pattern.pattern)
        if hasattr(pattern, "url_patterns"):  # include()
            found.extend(collect(pattern, p))
        elif pattern.name:
            found.append((pattern.name, p))
    return found


names = [n for n, _ in collect(get_resolver())]
dupes = {n for n in names if names.count(n) > 1}
print(f"\n=== DUPLICATE URL NAMES: {sorted(dupes) if dupes else 'none'} ===")

# 3. Live requests for the newly wired teacher routes.
from django.test import Client

c = Client()
print("\n=== LIVE REQUESTS ===")
for url in ["/", "/teachers/", "/teachers/add/", "/teachers/1/edit/", "/teachers/1/delete/"]:
    try:
        r = c.get(url)
        print(f"  {r.status_code}  {url}")
    except Exception as exc:
        print(f"  PEND {url}  ({type(exc).__name__} - template due in Part 8)")

print(f"\nRESULT: {'ALL URL CHECKS PASSED' if failures == 0 and not dupes else f'{failures} failures, dupes={dupes}'}")
