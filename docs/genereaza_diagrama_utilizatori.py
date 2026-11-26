"""Diagrama completată pentru Laboratorul 6: entitățile vechi + utilizatorii, comenzile, angajații.

Entitățile vechi și relațiile lor sunt copiate neschimbate din docs/diagrama.drawio (fișa cere ca
diagrama veche să rămână, iar cea nouă să le conțină și pe ele). Entitățile noi folosesc același stil.

Rulare: python docs/genereaza_diagrama_utilizatori.py  ->  docs/diagrama_utilizatori.drawio
Imaginea (docs/diagrama_utilizatori.png) se exportă apoi din draw.io sau cu viewer-ul draw.io în browser.
"""
import re
import sys
from html import escape
from pathlib import Path

DOCS = Path(__file__).resolve().parent
VECHI = (DOCS / "diagrama.drawio").read_text(encoding="utf-8")
IESIRE = DOCS / "diagrama_utilizatori.drawio"

LATIME, ANTET, RAND = 260, 30, 24
STIL_TABEL = (
    "shape=table;startSize=30;container=1;collapsible=0;childLayout=tableLayout;fixedRows=1;rowLines=1;"
    "fontStyle=1;align=center;resizeLast=1;html=1;fontSize=13;"
)
ALBASTRU = "fillColor=#dae8fc;strokeColor=#6c8ebf;"  # entitățile vechi
VERDE = "fillColor=#d5e8d4;strokeColor=#82b366;"  # entitățile noi (Lab 5 și Lab 6)
STIL_RAND = (
    "shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;"
    "points=[[0,0.5],[1,0.5]];portConstraint=eastwest;top=0;left=0;right=0;bottom=0;html=1;"
)
STIL_CELULA = "shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;html=1;fontSize=11;overflow=hidden;"
STIL_MUCHIE = (
    "edgeStyle=entityRelationEdgeStyle;html=1;fontSize=11;labelBackgroundColor=#ffffff;startFill=0;endFill=0;"
    "endSize=10;startSize=10;rounded=0;"
)

# Capetele liniilor (notația crow's foot din draw.io)
UNU = "ERmandOne"  # exact unu
ZERO_UNU = "ERzeroToOne"  # zero sau unu
ZERO_MULTI = "ERzeroToMany"  # zero sau mai mulți

# Entitățile noi: (id, titlu, x, y, [(cheie, "atribut : tip"), ...])
ENTITATI = [
    ("utilizator", "Utilizator (extinde AbstractUser)", 1300, 330, [
        ("PK", "id : întreg"),
        ("", "username : text"),
        ("", "first_name, last_name : text"),
        ("", "email : text"),
        ("", "password : text"),
        ("", "telefon : text"),
        ("", "data_nasterii : dată"),
        ("", "judet : enum"),
    ]),
    ("profil", "Profil", 1740, 300, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg (unic)"),
        ("", "strada : text"),
        ("", "cod_postal : text"),
        ("", "ocupatie : text"),
    ]),
    ("comanda", "Comanda", 1740, 60, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg"),
        ("", "data_inregistrarii : dată și oră"),
        ("", "prin_curier : boolean"),
        ("", "status : enum"),
        ("", "adresa_livrare : text"),
    ]),
    ("produs_comanda", "ProdusComanda (legătura M:N)", 1300, 60, [
        ("PK", "id : întreg"),
        ("FK", "comanda_id : întreg"),
        ("FK", "produs_id : întreg"),
        ("", "cantitate : întreg"),
    ]),
    ("angajat", "Angajat", 1740, 520, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg (unic)"),
        ("FK", "departament_id : întreg"),
        ("", "functie : text"),
        ("", "data_angajarii : dată"),
        ("", "salariu : zecimal"),
    ]),
    ("departament", "Departament", 1300, 760, [
        ("PK", "id : întreg"),
        ("", "nume : text"),
        ("", "descriere : text"),
        ("FK", "sef_id : întreg (poate fi null)"),
    ]),
    ("tip_mesaj", "TipMesaj", 1740, 900, [
        ("PK", "id : întreg"),
        ("", "nume : text"),
        ("", "zile_minime : întreg"),
    ]),
    ("review", "Review", 860, 640, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg"),
        ("FK", "produs_id : întreg"),
        ("", "nota : întreg"),
        ("", "comentariu : text"),
        ("", "data : dată și oră"),
    ]),
    ("intrebare", "IntrebareProdus", 860, 880, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg"),
        ("FK", "produs_id : întreg"),
        ("", "text : text"),
        ("", "raspuns : text"),
        ("", "data : dată și oră"),
    ]),
    ("voucher", "Voucher", 860, 1120, [
        ("PK", "id : întreg"),
        ("FK", "utilizator_id : întreg"),
        ("", "cod : text"),
        ("", "procent_reducere : zecimal"),
        ("", "data_expirare : dată"),
    ]),
]

PRODUS_PK = "c55"  # rândul „id” din Produs, în diagrama veche

# Relațiile noi: (rând sursă, rând destinație, eticheta, capăt la sursă, capăt la destinație[, poziția etichetei])
# Poziția etichetei e între -1 (lângă sursă) și 1 (lângă destinație); implicit la mijloc.
RELATII = [
    ("utilizator:0", "profil:1", "are (1:1)", UNU, ZERO_UNU),
    ("utilizator:0", "comanda:1", "plasează (1:N)", UNU, ZERO_MULTI),
    ("comanda:0", "produs_comanda:1", "conține (1:N)", UNU, ZERO_MULTI),
    (PRODUS_PK, "produs_comanda:2", "apare în (1:N)", UNU, ZERO_MULTI),
    ("utilizator:0", "angajat:1", "este (1:1)", UNU, ZERO_UNU),
    ("departament:0", "angajat:2", "lucrează în (1:N)", UNU, ZERO_MULTI, 0.6),
    ("angajat:0", "departament:3", "conduce (1:1, opțional)", ZERO_UNU, ZERO_UNU, -0.6),
    ("tip_mesaj:0", "departament:0", "ajunge la (M:N)", ZERO_MULTI, ZERO_MULTI),
    ("utilizator:0", "review:1", "scrie (1:N)", UNU, ZERO_MULTI),
    (PRODUS_PK, "review:2", "primește (1:N)", UNU, ZERO_MULTI),
    ("utilizator:0", "intrebare:1", "întreabă (1:N)", UNU, ZERO_MULTI),
    (PRODUS_PK, "intrebare:2", "despre (1:N)", UNU, ZERO_MULTI),
    ("utilizator:0", "voucher:1", "primește (1:N)", UNU, ZERO_MULTI),
]


def entitate(eid, titlu, x, y, randuri):
    inaltime = ANTET + RAND * len(randuri)
    celule = [
        f'<mxCell id="{eid}" value="{escape(titlu)}" style="{STIL_TABEL}{VERDE}" vertex="1" parent="1">'
        f'<mxGeometry x="{x}" y="{y}" width="{LATIME}" height="{inaltime}" as="geometry"/></mxCell>'
    ]
    for i, (cheie, text) in enumerate(randuri):
        rid = f"{eid}:{i}"
        bold = "fontStyle=1;" if cheie == "PK" else ""
        celule.append(
            f'<mxCell id="{rid}" value="" style="{STIL_RAND}" vertex="1" parent="{eid}">'
            f'<mxGeometry y="{ANTET + RAND * i}" width="{LATIME}" height="{RAND}" as="geometry"/></mxCell>'
        )
        celule.append(
            f'<mxCell id="{rid}:k" value="{cheie}" style="{STIL_CELULA}{bold}" vertex="1" parent="{rid}">'
            f'<mxGeometry width="60" height="{RAND}" as="geometry"><mxRectangle width="60" height="{RAND}" as="alternateBounds"/></mxGeometry></mxCell>'
        )
        celule.append(
            f'<mxCell id="{rid}:v" value="{escape(text)}" style="{STIL_CELULA}align=left;spacingLeft=6;{bold}" vertex="1" parent="{rid}">'
            f'<mxGeometry x="60" width="{LATIME - 60}" height="{RAND}" as="geometry"><mxRectangle width="{LATIME - 60}" height="{RAND}" as="alternateBounds"/></mxGeometry></mxCell>'
        )
    return celule


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    # Din diagrama veche păstrăm toate celulele, mai puțin titlul și legenda (le scriem din nou, mai jos).
    corp = re.search(r'<mxCell id="1" parent="0"/>(.*)</root>', VECHI, re.S).group(1)
    vechi = [c for c in re.findall(r"<mxCell .*?(?:/>|</mxCell>)(?=<mxCell |$)", corp, re.S)
             if 'id="titlu"' not in c and "PK = cheie" not in c]
    if not any(f'id="{PRODUS_PK}"' in c for c in vechi):
        raise SystemExit(f"Nu găsesc rândul {PRODUS_PK} (id-ul produsului) în diagrama veche")

    noi = []
    for e in ENTITATI:
        noi += entitate(*e)
    for i, (sursa, tinta, eticheta, start, sfarsit, *pozitie) in enumerate(RELATII):
        x = f' x="{pozitie[0]}"' if pozitie else ""
        noi.append(
            f'<mxCell id="r{i}" value="{escape(eticheta)}" style="{STIL_MUCHIE}startArrow={start};endArrow={sfarsit};" '
            f'edge="1" parent="1" source="{sursa}" target="{tinta}"><mxGeometry{x} relative="1" as="geometry"/></mxCell>'
        )
    titlu = (
        '<mxCell id="titlu" value="Electrocasnice Mari, diagrama completată (Laboratorul 6)" '
        'style="text;html=1;align=center;fontSize=18;fontStyle=1;" vertex="1" parent="1">'
        '<mxGeometry x="40" y="10" width="1960" height="30" as="geometry"/></mxCell>'
    )
    legenda = (
        '<mxCell id="legenda" value="PK = cheie primară · FK = cheie străină&lt;br&gt;albastru = entitățile vechi · verde = entitățile noi (Lab 5 și Lab 6)" '
        'style="text;html=1;align=left;fontSize=12;" vertex="1" parent="1">'
        '<mxGeometry x="40" y="900" width="320" height="50" as="geometry"/></mxCell>'
    )
    xml = (
        '<mxfile host="drawio"><diagram id="er6" name="Diagrama completată"><mxGraphModel dx="2100" dy="1200" grid="1" gridSize="10" '
        'guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="2060" pageHeight="1300" math="0" shadow="0">'
        '<root><mxCell id="0"/><mxCell id="1" parent="0"/>' + titlu + "".join(vechi) + "".join(noi) + legenda
        + "</root></mxGraphModel></diagram></mxfile>"
    )
    IESIRE.write_text(xml, encoding="utf-8")
    print(f"Am scris {IESIRE}: {len(vechi)} celule vechi, {len(ENTITATI)} entități noi, {len(RELATII)} relații noi")


if __name__ == "__main__":
    main()
