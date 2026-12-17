"""Lab 9, Task 1: sitemap-ul aplicației, la /sitemap.xml: paginile statice fără logare, produsele și categoriile."""
from django.contrib.sitemaps import GenericSitemap, Sitemap
from django.urls import reverse

from .models import Categorie, Produs


class PaginiStatice(Sitemap):
    """Paginile care nu depind de utilizatorul logat."""

    def items(self):
        return ["index", "despre", "istoric", "produse", "contact"]

    def location(self, item):
        return reverse(item)


# Produsele și categoriile au get_absolute_url, deci GenericSitemap le găsește singur adresa
sitemaps = {
    "statice": PaginiStatice,
    "produse": GenericSitemap({"queryset": Produs.objects.all(), "date_field": "data_adaugare"}),
    "categorii": GenericSitemap({"queryset": Categorie.objects.all()}),
}
