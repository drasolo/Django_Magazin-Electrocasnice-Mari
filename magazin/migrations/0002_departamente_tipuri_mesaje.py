"""Datele de start pentru formularul de contact (laboratorul 5): departamentele, tipurile de mesaje
și ce tip ajunge la ce departament. Seturile de departamente se intersectează, dar nu sunt identice.

Minimul de zile urmează eticheta din fișă: review-uri și cereri de la 4 zile, întrebări de la 2.
"""
from django.db import migrations

DEPARTAMENTE = {
    "Relații cu clienții": "Primește întrebările și reclamațiile clienților.",
    "Service": "Repară aparatele și face programările la domiciliu.",
    "Vânzări": "Răspunde la întrebări despre produse și oferte.",
    "Calitate (QA)": "Analizează reclamațiile și review-urile despre produse.",
    "Administrație": "Conducerea magazinului.",
    "Angajări": "Primește cererile de angajare.",
    "Comenzi": "Se ocupă de comenzi și livrări.",
}

# tip de mesaj: (minim zile de așteptare, departamentele la care poate ajunge)
TIPURI = {
    "reclamație": (2, ["Relații cu clienții", "Service", "Calitate (QA)"]),
    "întrebare": (2, ["Relații cu clienții", "Vânzări"]),
    "review": (4, ["Calitate (QA)", "Administrație"]),
    "cerere": (4, ["Angajări", "Administrație", "Comenzi"]),
    "programare": (2, ["Service", "Comenzi"]),
}


def adauga(apps, schema_editor):
    Departament = apps.get_model("magazin", "Departament")
    TipMesaj = apps.get_model("magazin", "TipMesaj")
    dep = {nume: Departament.objects.create(nume=nume, descriere=descriere) for nume, descriere in DEPARTAMENTE.items()}
    for nume, (zile, departamente) in TIPURI.items():
        tip = TipMesaj.objects.create(nume=nume, zile_minime=zile)
        tip.departamente.set([dep[d] for d in departamente])


def sterge(apps, schema_editor):
    apps.get_model("magazin", "TipMesaj").objects.all().delete()
    apps.get_model("magazin", "Departament").objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [("magazin", "0001_initial")]
    operations = [migrations.RunPython(adauga, sterge)]
