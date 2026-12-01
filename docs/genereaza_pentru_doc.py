"""Generează docs/pentru_doc.md, pachetul de lipit în Google Doc, ordonat pe laboratoare.

Adună într-un singur fișier: notele din docs/note_doc.md, textele din docs/capitol_lab5.md și
docs/capitol_utilizatori.md, textul corectat pentru atributul `taguri` (fost `tehnologii`),
bibliografia imaginilor din media/produse/surse_imagini.csv și lista „cerință → fișier → linie”
din docs/implementare.md. Rulează după docs/genereaza_implementare.py, ca liniile să fie cele actuale.

Rulare, din rădăcina proiectului: .venv\\Scripts\\python docs\\genereaza_pentru_doc.py
"""
import csv
import re
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
DOCS = RADACINA / "docs"
IESIRE = DOCS / "pentru_doc.md"

DE_FACUT = """## Ce faci tu în Doc

1. Partajează Doc-ul cu linkul („Oricine are linkul poate vedea”) și pune linkul în sheet-ul de prezență, în locul lui „wip”.
2. La Laboratorul 2, înlocuiește cele patru pasaje cu `tehnologii` cu textele de mai jos (atributul se numește acum `taguri`).
3. Lipește notele și capitolele fiecărui laborator la etapa lor, cu imaginile diagramelor din `docs/`.
4. Înlocuiește bibliografia cu cea de la final (imaginile produselor și sursele lor).
5. Lista paginilor din secțiunea „Conținut” e din Laboratorul 1: Produse, Contact și Promoții nu mai sunt „în lucru”. Actualizeaz-o dacă vrei ca Doc-ul să arate starea de acum.
6. Lista „cerință → fișier → linie” de la fiecare laborator e opțională în Doc; la prezentare o ai oricum în `docs/implementare.md`.
"""

TAGURI = """### Textul corectat: `tehnologii` devine `taguri`

Laboratorul 4 cere ca atributul vector să fie un `ArrayField` numit `taguri`, așa că atributul `tehnologii` din diagrama de la Laboratorul 2 s-a redenumit. În Doc se înlocuiesc patru pasaje:

**În „Entități”, la Produs:**

> **Produs** este aparatul vândut. Atribute: nume, cod_model (unic), pret, clasa_energetica, latime, inaltime, adancime, capacitate, culoare, incorporabil, garantie_luni, stoc, taguri, imagine, data_adaugare.

**În „Tipuri de atribute”, ultimul rând:**

> vector (valori multiple): taguri

**Secțiunea „Atributul cu valori multiple”:**

> taguri este lista etichetelor unui produs, de exemplu Inverter, NoFrost, abur sau WiFi. Un produs poate avea oricâte. În baza de date PostgreSQL este un câmp ArrayField, iar pe pagina produselor fiecare tag e un link care arată produsele cu același tag.

**În „Forma normală 3”, ultima propoziție:**

> Singura abatere este atributul vector taguri, permis de cerință.
"""


def sectiuni(text, nivel="## "):
    """Împarte un markdown în (titlu, corp) după titlurile de nivelul dat."""
    bucati = re.split(rf"^{re.escape(nivel)}(.+)$", text, flags=re.M)
    return [(bucati[i].strip(), bucati[i + 1].strip()) for i in range(1, len(bucati), 2)]


def laborator(titlu):
    m = re.match(r"Laboratorul (\d+)", titlu)
    return int(m.group(1)) if m else None


def fara_titlu(text):
    """Corpul unui fișier markdown fără primul titlu (# ...)."""
    return re.sub(r"\A# .+\n", "", text).strip()


def coboara(text, cu=1):
    """Coboară titlurile markdown cu `cu` niveluri, ca un capitol să stea sub titlul laboratorului."""
    return re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + cu) + " ", text, flags=re.M)


def bibliografie():
    with open(RADACINA / "media" / "produse" / "surse_imagini.csv", encoding="utf-8", newline="") as f:
        randuri = list(csv.DictReader(f))
    linii = [
        "## Bibliografie",
        "",
        "- Sigla și ilustrațiile din pagina principală și din „Despre noi” sunt desenate de noi, în format SVG.",
        "- Cursurile și laboratoarele de Dezvoltarea Aplicațiilor Web în Django.",
        "- Documentația Django: https://docs.djangoproject.com/",
        "",
        f"### Imaginile produselor ({len(randuri)})",
        "",
        "Imaginile produselor sunt preluate de pe altex.ro. Fiecare rând dă codul produsului din magazin, "
        "produsul de pe altex.ro și linkul imaginii.",
        "",
    ]
    for r in randuri:
        linii.append(f"- {r['cod_model_magazin']}: {r['produs_altex']}. {r['link_imagine']}")
    return "\n".join(linii)


def main():
    note = sectiuni((DOCS / "note_doc.md").read_text(encoding="utf-8"))
    implementare = sectiuni((DOCS / "implementare.md").read_text(encoding="utf-8"))
    capitole = {
        5: [coboara(fara_titlu((DOCS / "capitol_lab5.md").read_text(encoding="utf-8")))],
        6: ["### Capitolul „Utilizatori”\n\n"
            + coboara(fara_titlu((DOCS / "capitol_utilizatori.md").read_text(encoding="utf-8")), 2)],
    }
    extra = {2: [TAGURI]}

    numere = sorted({laborator(t) for t, _ in note + implementare if laborator(t)})
    parti = [
        "# Pachetul pentru Doc",
        "",
        "Generat de `docs/genereaza_pentru_doc.py`; nu se editează de mână. Textele se lipesc în Google Doc, "
        "la laboratorul lor. Liniile din liste sunt cele din codul actual.",
        "",
        DE_FACUT,
    ]
    for nr in numere:
        parti += [f"## Laboratorul {nr}", ""]
        for bucata in extra.get(nr, []) + capitole.get(nr, []):
            parti += [bucata, ""]
        for titlu, corp in note:
            if laborator(titlu) == nr:
                parti += [f"### Notă: {titlu.split(': ', 1)[-1]}", "", corp, ""]
        tabele = [(t, c) for t, c in implementare if laborator(t) == nr]
        if tabele:
            parti += ["### Cerință → fișier → linie", ""]
            for titlu, corp in tabele:
                parti += [f"**{titlu}**", "", corp, ""]
    parti.append(bibliografie())
    IESIRE.write_text("\n".join(parti).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"Am scris {IESIRE.relative_to(RADACINA)}")


if __name__ == "__main__":
    main()
