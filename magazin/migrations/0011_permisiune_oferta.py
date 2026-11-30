"""Laboratorul 8, Task 3: permisiunea vizualizeaza_oferta, creată în program (Cursul 8, slide-ul 6).
O primește și grupul Administratori_site, care are toate drepturile."""
from django.db import migrations


def creeaza_permisiunea(apps, schema_editor):
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")
    Group = apps.get_model("auth", "Group")
    content_type, _ = ContentType.objects.get_or_create(app_label="magazin", model="oferta")
    permisiune = Permission.objects.create(
        codename="vizualizeaza_oferta",
        name="Poate vizualiza oferta cu reducere de 50%",
        content_type=content_type,
    )
    Group.objects.get(name="Administratori_site").permissions.add(permisiune)


def sterge_permisiunea(apps, schema_editor):
    apps.get_model("auth", "Permission").objects.filter(codename="vizualizeaza_oferta").delete()


class Migration(migrations.Migration):
    dependencies = [("magazin", "0010_grupuri_lab8")]

    operations = [migrations.RunPython(creeaza_permisiunea, sterge_permisiunea)]
