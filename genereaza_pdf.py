import django
import os

# se incarca setarile proiectului, ca in ruleaza_taskuri.py (cursul 9, slide-ul 10)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'electrocasnice.settings')
django.setup()

from magazin.pdf import fisier_pdf

if __name__ == "__main__":
    fisier_pdf([])
