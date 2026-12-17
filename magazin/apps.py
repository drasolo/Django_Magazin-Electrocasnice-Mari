from django.apps import AppConfig


class MagazinConfig(AppConfig):
    name = "magazin"

    def ready(self):
        from . import signals
        return super().ready()
