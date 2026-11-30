"""Conturile create înainte de laboratorul 7 (de exemplu admin) nu au primit mail de confirmare.
Le marcăm confirmate, ca să se poată loga și după ce login-ul refuză e-mailurile neconfirmate."""
from django.db import migrations


def confirma_conturile_vechi(apps, schema_editor):
    Utilizator = apps.get_model("magazin", "Utilizator")
    Utilizator.objects.filter(cod__isnull=True).update(email_confirmat=True)


class Migration(migrations.Migration):
    dependencies = [("magazin", "0004_scoate_index_gin")]

    operations = [migrations.RunPython(confirma_conturile_vechi, migrations.RunPython.noop)]
