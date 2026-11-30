"""Laboratorul 8, Task 4: grupul Moderatori (vede utilizatorii și îi poate modifica; ce anume poate
modifica stabilește UtilizatorAdmin) și un moderator de demonstrație, cu acces în admin (is_staff)."""
from django.contrib.auth.hashers import make_password
from django.contrib.auth.management import create_permissions
from django.db import migrations

# Parola moderatorului de demonstrație, ca să ne putem loga cu el în admin la prezentare
PAROLA_MODERATOR = "Moderator2026!"


def creeaza_moderatorii(apps, schema_editor):
    # ca în migrarea 0010: permisiunile modelelor trebuie să existe deja
    for app_config in apps.get_app_configs():
        app_config.models_module = True
        create_permissions(app_config, verbosity=0)
        app_config.models_module = None

    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    Utilizator = apps.get_model("magazin", "Utilizator")

    moderatori = Group.objects.create(name="Moderatori")
    # dreptul de vizualizare (permisiunea implicită a modelului) și cel de modificare
    moderatori.permissions.add(*Permission.objects.filter(
        content_type__app_label="magazin", codename__in=["view_utilizator", "change_utilizator"]))

    moderator = Utilizator.objects.create(
        username="moderator_demo",
        password=make_password(PAROLA_MODERATOR),
        first_name="Mihai",
        last_name="Moderator",
        email="moderator_demo@electrocasnice-mari.example",
        email_confirmat=True,
        is_staff=True,  # capacitatea de a accesa interfața admin
    )
    moderator.groups.add(moderatori)


def sterge_moderatorii(apps, schema_editor):
    apps.get_model("magazin", "Utilizator").objects.filter(username="moderator_demo").delete()
    apps.get_model("auth", "Group").objects.filter(name="Moderatori").delete()


class Migration(migrations.Migration):
    dependencies = [("magazin", "0012_blocare_moderator")]

    operations = [migrations.RunPython(creeaza_moderatorii, sterge_moderatorii)]
