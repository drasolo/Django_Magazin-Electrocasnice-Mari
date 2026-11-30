"""Laboratorul 8, Task 2: grupurile Administratori_produse și Administratori_site, create prin program,
și un utilizator de demonstrație în Administratori_produse, cu o parolă cunoscută (Cursul 8, slide-urile 16-17)."""
from django.contrib.auth.hashers import make_password
from django.contrib.auth.management import create_permissions
from django.db import migrations

# Parola utilizatorului de demonstrație: o știm, ca să ne putem loga cu el la prezentare (fișa)
PAROLA_DEMO = "Produse2026!"


def creeaza_grupurile(apps, schema_editor):
    # Permisiunile modelelor se creează abia după toate migrările; aici le cerem mai devreme,
    # ca grupurile să le poată primi chiar în această migrare.
    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, verbosity=0)
        app_config.models_module = None

    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    Utilizator = apps.get_model("magazin", "Utilizator")

    produse = Group.objects.create(name="Administratori_produse")
    produse.permissions.add(*Permission.objects.filter(content_type__app_label="magazin", content_type__model="produs"))

    site = Group.objects.create(name="Administratori_site")
    site.permissions.add(*Permission.objects.all())
    # superuserii existenți (de exemplu admin) intră în Administratori_site, ca să poată deschide /log și /info
    for superuser in Utilizator.objects.filter(is_superuser=True):
        superuser.groups.add(site)

    demo = Utilizator.objects.create(
        username="produse_demo",
        password=make_password(PAROLA_DEMO),
        first_name="Dana",
        last_name="Produse",
        email="produse_demo@electrocasnice-mari.example",
        email_confirmat=True,
        telefon="0711111111",
        judet="București",
    )
    demo.groups.add(produse)


def sterge_grupurile(apps, schema_editor):
    apps.get_model("magazin", "Utilizator").objects.filter(username="produse_demo").delete()
    apps.get_model("auth", "Group").objects.filter(name__in=["Administratori_produse", "Administratori_site"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("magazin", "0009_cod_deblocare"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [migrations.RunPython(creeaza_grupurile, sterge_grupurile)]
