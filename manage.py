#!/usr/bin/env python
"""Django command-line entry point for running from the repository root."""
import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent / "student_system"
sys.path.insert(0, str(PROJECT_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "student_system.settings")

from django.core.management import execute_from_command_line

execute_from_command_line(sys.argv)
