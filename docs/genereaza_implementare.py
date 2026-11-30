"""Generează docs/implementare.md, lista „cerință → fișier → linie” pentru prezentare, din registrul
de cerințe (magazin/registru_cerinte.py). Liniile se calculează din codul actual; dacă o bucată de cod
din registru nu se mai găsește sau apare în mai multe locuri, scriptul se oprește cu eroare.

Rulare, din rădăcina proiectului: .venv\\Scripts\\python docs\\genereaza_implementare.py
"""
import sys
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADACINA))

from magazin.registru_cerinte import AJUTOARE_STUDIU, CERINTE, EroareAncora, unde  # noqa: E402

IESIRE = RADACINA / "docs" / "implementare.md"

TASKURI = {
    "1": "Laboratorul 1",
    "2.1": "Laboratorul 2, Task 1", "2.2": "Laboratorul 2, Task 2", "2.3": "Laboratorul 2, Task 3",
    "3.1": "Laboratorul 3, Task 1", "3.2": "Laboratorul 3, Task 2", "3.3": "Laboratorul 3, Task 3",
    "4.1": "Laboratorul 4, Task admin", "4.2": "Laboratorul 4, Task bonus", "4.3": "Laboratorul 4, Task QuerySets",
    "5.1": "Laboratorul 5, Task 1: mesajele", "5.2": "Laboratorul 5, Task 2: filtrarea produselor",
    "5.3": "Laboratorul 5, Task 3: pagina de contact", "5.4": "Laboratorul 5, Task 4: ModelForm",
    "6.1": "Laboratorul 6: diagrama", "6.2": "Laboratorul 6: utilizatorii",
    "7.1": "Laboratorul 7, Task 1: confirmarea e-mailului", "7.2": "Laboratorul 7, Task 2: vizualizări și oferte",
    "7.3": "Laboratorul 7, Task 3: securitate", "7.4": "Laboratorul 7, Task 4: logging",
    "8.1": "Laboratorul 8, Task 1: pagina 403", "8.2": "Laboratorul 8, Task 2: grupuri și permisiuni",
    "8.3": "Laboratorul 8, Task 3: oferta", "8.4": "Laboratorul 8, Task 4: blocarea",
}


def scurt(fisier):
    """magazin/templates/magazin/produse.html -> produse.html, magazin/views.py -> views.py."""
    for prefix in ("magazin/templates/magazin/", "magazin/"):
        if fisier.startswith(prefix):
            return fisier[len(prefix):]
    return fisier


def grup(cerinta):
    return "1" if cerinta.etapa == 1 else ".".join(cerinta.id.split(".")[:2])


def coloana_unde(cerinta):
    # liniile din același fișier stau împreună, în ordinea în care apar în registru
    pe_fisier = {}
    for fisier, linii in unde(cerinta):
        pe_fisier.setdefault(fisier, []).extend(n for n, _ in linii if n not in pe_fisier.get(fisier, []))
    bucati = [f"`{scurt(fisier)}` {', '.join(map(str, linii))}" for fisier, linii in pe_fisier.items()]
    if cerinta.unde:
        bucati.append(cerinta.unde)
    return "; ".join(bucati)


def coloana_observatii(cerinta):
    note = []
    if cerinta.abatere:
        note.append(f"⚠️ {cerinta.abatere}")
    if cerinta.peste_curs:
        note.append(f"peste curs: {cerinta.peste_curs}")
    if cerinta.nota_doc:
        note.append(f"notă în Doc: {cerinta.nota_doc}")
    return " · ".join(note)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    out = [
        "# Unde e implementată fiecare cerință",
        "",
        "Generat de `docs/genereaza_implementare.py` din registrul `magazin/registru_cerinte.py`. "
        "Liniile sunt calculate din codul actual, la fiecare rulare.",
        "",
        "Numărul cerinței e etapa, taskul și ordinea cerinței în fișă (5.2.3 = Laboratorul 5, Task 2, a treia cerință). "
        "„Sursa din curs” spune de unde vine construcția folosită; „peste curs” marchează ce nu apare în curs, cu motivul. "
        "⚠️ marchează ce nu e încă exact ca în fișă.",
        "",
    ]
    curent, abateri = None, 0
    try:
        for c in CERINTE:
            if grup(c) != curent:
                curent = grup(c)
                out += ["", f"## {TASKURI[curent]}", "", "| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |", "|---|---|---|---|---|---|"]
            se_vede = c.link or ""
            out.append(f"| {c.id} | {c.titlu} | {coloana_unde(c)} | {c.sursa} | {se_vede} | {coloana_observatii(c)} |")
            abateri += bool(c.abatere)
        out += ["", "## Ajutoare de studiu (nu sunt cerințe din fișe)", "", "| Nr | Ce face | Unde |", "|---|---|---|"]
        for c in AJUTOARE_STUDIU:
            out.append(f"| {c.id} | {c.titlu} | {coloana_unde(c)} |")
    except EroareAncora as e:
        raise SystemExit(f"Cerința {c.id}: {e}")
    IESIRE.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Am scris {IESIRE.relative_to(RADACINA)}: {len(CERINTE)} cerințe, {abateri} cu abateri de închis.")


if __name__ == "__main__":
    main()
