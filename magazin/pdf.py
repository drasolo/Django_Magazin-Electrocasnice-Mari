"""Generarea unui PDF dintr-un template, cu weasyprint (cursul 10, slide-urile 17-19). O pornește genereaza_pdf.py."""
import logging
import os

from django.template.loader import render_to_string

# weasyprint are nevoie de DLL-urile din GTK3 (cursul 10, slide-ul 19)
os.add_dll_directory(r"C:\Program Files\GTK3-Runtime Win64\bin")
from weasyprint import HTML

# loggerul aplicației, configurat în LOGGING din settings.py (cursul 7)
logger = logging.getLogger("magazin")


def fisier_pdf(vect_ids):
    try:
        cod_html=render_to_string("magazin/template.html",  # BP python genereaza_pdf.py: vect_ids=[]; F10 → cod_html=HTML-ul din magazin/template.html, cu mesaj
                {
                    "mesaj":"Bună ziua"
                })
        html = HTML(string=cod_html)
        print(cod_html)
        html.write_pdf("temp.pdf")
    except Exception as e:
        print(f"Eroare: {e}")
        logger.error("Eroare")
