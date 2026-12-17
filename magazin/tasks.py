"""Taskurile programate ale aplicației, cu modulul schedule (cursul 9). Le pornește ruleaza_taskuri.py."""
import schedule
import time
import django
import os

# se incarca setarile proiectului (cursul 9, slide-ul 10)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'electrocasnice.settings')
django.setup()

from django.utils import timezone


def salut():
    print(f"Buna ziua ({timezone.localtime():%H:%M:%S})", flush=True)  # BP task programat (ruleaza_taskuri.py pornit în debugger): la fiecare 2 secunde; timezone.localtime()
