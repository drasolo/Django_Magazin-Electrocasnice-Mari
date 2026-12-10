from django.apps import AppConfig


class MagazinConfig(AppConfig):
    name = "magazin"

    # cursul 11, slide-ul 7: Django nu importă singur signals.py, deci îl importăm la pornirea aplicației
    def ready(self):
        from . import signals
        return super().ready()
