from django.conf import settings

from .models import Categorie


def date_firma(request):
    """Trimite datele firmei din settings.FIRMA către toate template-urile, ca {{ firma }}."""
    return {"firma": settings.FIRMA}


def categorii_meniu(request):
    """Categoriile din meniu, citite din tabel, ca să nu scriem linkurile de mână.

    Apar doar categoriile care au produse: produse__isnull=False trece prin relația inversă
    (related_name="produse"), iar distinct() scoate categoria repetată pentru fiecare produs al ei.
    QuerySet-ul e leneș: interogarea rulează doar în paginile care îl folosesc (baza.html).
    """
    return {"categorii_meniu": Categorie.objects.filter(produse__isnull=False).distinct()}


def drepturi_meniu(request):
    """Laboratorul 8, Task 2: meniul arată /info și /log doar administratorilor site-ului.
    (Linkul de adăugare a produselor folosește direct perms.magazin.add_produs în template.)"""
    from .views import e_administrator_site

    return {"administrator_site": e_administrator_site(request.user)}


def panou_prezentare(request):
    """Ajutor de studiu, nu o cerință: cerințele care se văd pe pagina curentă, din registrul de cerințe,
    pentru panoul de prezentare (panou_prezentare.html). Pagina se recunoaște după numele rutei."""
    from .registru_cerinte import EroareAncora, cerinte_pe_pagina, unde

    potrivire = request.resolver_match
    if potrivire is None or not potrivire.url_name:
        return {}
    nume = f"{potrivire.namespace}:{potrivire.url_name}" if potrivire.namespace else potrivire.url_name
    cerinte = []
    for c in cerinte_pe_pagina(nume):
        try:
            linii = [f"{fisier.removeprefix('magazin/templates/magazin/')} {', '.join(str(n) for n, _ in l)}" for fisier, l in unde(c)]
        except EroareAncora as e:
            linii = [f"ancoră negăsită: {e}"]
        cerinte.append({"cerinta": c, "linii": linii})
    return {"panou_pagina": nume, "panou_cerinte": cerinte}
