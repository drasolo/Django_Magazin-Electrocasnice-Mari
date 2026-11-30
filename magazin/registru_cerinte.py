"""Registrul cerințelor din fișele de laborator: o singură sursă pentru lista de implementări
(docs/implementare.md), pentru panoul de prezentare de pe fiecare pagină și pentru documentele de studiu.

Fiecare cerință are:
- id: etapa.taskul.ordinea cerinței în fișă (de exemplu 5.2.3 = Lab 5, Task 2, a treia cerință);
  Lab 1 nu are taskuri, deci 1.N;
- titlu: ce cere fișa, pe scurt;
- citat: (nr. fișei, începutul paragrafului din fișă), pentru citatul complet din documentele de studiu;
- sursa: de unde vine construcția folosită (Curs N slide M, Lab N, exemplul profesoarei);
- ancore: bucățile de cod care fac cerința, căutate după conținut (liniile se calculează la fiecare rulare);
- unde: pentru cerințele care nu sunt în cod (Google Doc, diagrama);
- pagini: numele rutelor (sau ale paginilor din admin) pe care se vede cerința;
- link: adresa care o demonstrează, cu parametrii deja puși;
- drum: pe ce dă click un utilizator ca să ajungă acolo;
- abatere: ce nu e încă exact ca în fișă;
- peste_curs: construcția care nu apare în curs și motivul pentru care a rămas;
- nota_doc: o diferență față de fișă explicată în Doc (textul de lipit e în docs/note_doc.md).

Ancora A(fisier, r1, r2, ...): r1 trebuie să se potrivească cu exact o linie din fișier (altfel e ambiguă);
fiecare regex următor e prima potrivire după linia anterioară, în același bloc (clasa sau funcția lui r1,
în fișierele .py). A(fisier, r, toate=True) le listează pe toate liniile care se potrivesc.
Dacă o ancoră lipsește sau e ambiguă, generarea se oprește cu eroare, ca nicio linie să nu fie greșită.
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

RADACINA = Path(__file__).resolve().parent.parent

V, M, F, VAL, U = "magazin/views.py", "magazin/models.py", "magazin/forms.py", "magazin/validatori.py", "magazin/urls.py"
ADM, MID, CTX, TAG = "magazin/admin.py", "magazin/middleware.py", "magazin/ctx_processors.py", "magazin/templatetags/magazin_taguri.py"
S, PU = "electrocasnice/settings.py", "electrocasnice/urls.py"
JS, CSS_NAV, CSS_PROD = "magazin/static/js/contact.js", "magazin/static/css/nav.css", "magazin/static/css/produse.css"
ADMIN_BAZA = "templates/admin/base_site.html"
GEN = "magazin/management/commands/genereaza_produse.py"


class EroareAncora(Exception):
    pass


@dataclass
class A:
    fisier: str
    regexuri: tuple
    toate: bool = False

    def __init__(self, fisier, *regexuri, toate=False):
        # "t:produse.html" e prescurtarea pentru un template al aplicației
        if fisier.startswith("t:"):
            fisier = "magazin/templates/magazin/" + fisier[2:]
        self.fisier, self.regexuri, self.toate = fisier, regexuri, toate

    def linii(self):
        """Lista de (număr linie, text) pentru ancoră; ridică EroareAncora dacă lipsește sau e ambiguă."""
        cale = RADACINA / self.fisier
        if not cale.exists():
            raise EroareAncora(f"Fișierul {self.fisier} nu există")
        text = cale.read_text(encoding="utf-8").splitlines()
        if self.toate:
            gasite = [(i + 1, l.strip()) for i, l in enumerate(text) if re.search(self.regexuri[0], l)]
            if not gasite:
                raise EroareAncora(f"Nu găsesc {self.regexuri[0]!r} în {self.fisier}")
            return gasite
        prima = [i for i, l in enumerate(text) if re.search(self.regexuri[0], l)]
        if len(prima) != 1:
            stare = "nu există" if not prima else f"apare de {len(prima)} ori (liniile {', '.join(str(i + 1) for i in prima)})"
            raise EroareAncora(f"{self.regexuri[0]!r} {stare} în {self.fisier}")
        start = prima[0]
        sfarsit = _sfarsit_bloc(text, start) if self.fisier.endswith(".py") else len(text)
        rezultat, de_la = [(start + 1, text[start].strip())], start + 1
        for r in self.regexuri[1:]:
            potriviri = [i for i in range(de_la, sfarsit) if re.search(r, text[i])]
            if not potriviri:
                raise EroareAncora(f"{r!r} nu există în {self.fisier}, după linia {de_la} (blocul lui {self.regexuri[0]!r})")
            rezultat.append((potriviri[0] + 1, text[potriviri[0]].strip()))
            de_la = potriviri[0] + 1
        return rezultat


def _sfarsit_bloc(text, start):
    """În Python, blocul unei linii de definiție se termină la prima linie cu indentarea cel mult la fel."""
    linie = text[start]
    if not re.match(r"\s*(class|def|async def|@)\b", linie):
        return len(text)
    indent = len(linie) - len(linie.lstrip())
    for i in range(start + 1, len(text)):
        l = text[i]
        if l.strip() and not l.lstrip().startswith("#") and len(l) - len(l.lstrip()) <= indent:
            if not l.lstrip().startswith(("@", ")", "]", "}")):
                return i
    return len(text)


@dataclass
class C:
    id: str
    titlu: str
    citat: tuple = ()
    sursa: str = ""
    ancore: list = field(default_factory=list)
    unde: str = ""
    pagini: tuple = ()
    link: str = ""
    drum: str = ""
    abatere: str = ""
    peste_curs: str = ""
    nota_doc: str = ""

    @property
    def etapa(self):
        return int(self.id.split(".")[0])


# Ajutoarele de studiu nu sunt cerințe din fișe; stau aici ca să apară în lista de implementări,
# despărțite de cerințe, și să fie găsite la fel, după conținut.
AJUTOARE_STUDIU = [
    C("S.1", "Panoul de prezentare: cerințele paginii curente, cu linkul, drumul și liniile din cod",
      sursa="ajutor de studiu", ancore=[A(CTX, r"^def panou_prezentare"), A("t:panou_prezentare.html", r'<details class="panou-prezentare">')]),
    C("S.2", "Lista „Toate acțiunile” din pagina principală a adminului",
      sursa="ajutor de studiu", ancore=[A("templates/admin/index.html", r'id="toate-actiunile"')]),
    C("S.3", "Scurtăturile de pe /log, cu exemple pentru fiecare parametru",
      sursa="ajutor de studiu", ancore=[A("t:log.html", r'<aside class="scurtaturi"')]),
]

CERINTE = [
    # ======================================================== Laboratorul 1
    C("1.1", "Temă comercială dintr-o categorie restrânsă",
      citat=(1, r"^Site-ul va fi unul comercial"), sursa="Lab 1",
      unde="tema: magazin de electrocasnice mari", pagini=("index",), link="/magazin/", drum="pagina principală"),
    C("1.2", "Google Doc „Nume Prenume Grupa”, cu subtitlul temei, descriere, share cu link și linkul în sheet",
      citat=(1, r"^Deschideți un google docs"), sursa="Lab 1", unde="Google Doc și sheet-ul de prezență",
      abatere="share-ul și linkul în sheet le face studentul (acum în sheet scrie „wip”)"),
    C("1.3", "Django instalat cu pip, în mediu virtual",
      citat=(1, r"^Instalați Django"), sursa="Curs 1",
      ancore=[A("requirements.txt", r"^Django==")], unde="`.venv`"),
    C("1.4", "Proiect nou și aplicație cu nume potrivit temei; toate paginile în aplicație",
      citat=(1, r"^Să se creeze un proiect nou"), sursa="Curs 1, slide 23 (include); Curs 3, slide 4 (INSTALLED_APPS)",
      ancore=[A(S, r"magazin\.apps\.MagazinConfig"), A(PU, r'include\("magazin\.urls"\)')],
      pagini=("index",), link="/magazin/", drum="pagina principală"),
    C("1.5", "Pagina principală cu descrierea; /info cu titlul „Informații despre server” în tab și ca h1",
      citat=(1, r"^La accesarea paginii principale"), sursa="Lab 1; Curs 2, slide 14 (extends, block)",
      ancore=[A(V, r"^def index"), A("t:index.html", r'<section id="despre-magazin">'), A("t:info.html", r"block titlu", r"<h1>")],
      pagini=("index", "info"), link="/magazin/info", drum="Meniu → Info"),
    C("1.6", "Secțiunea „Data și ora” cu data serverului în română: „Joi, 2 Octombrie 2025”",
      citat=(1, r"^În cadrul paginii /info, se va afișa o secțiune"), sursa="Lab 1; Curs 3, slide 20 (strftime)",
      ancore=[A(V, r"^ZILE = "), A(V, r"^LUNI = "), A(V, r"^FORMAT_DATA = "), A(V, r"^def formateaza_data", r"ZILE\[moment\.weekday"),
              A("t:info.html", r"<h2>Data și ora</h2>")],
      pagini=("info",), link="/magazin/info", drum="Meniu → Info"),
    C("1.7", "Clasa Accesare: id autoincrementat, ip_client, url, parametri (implicit dicționar vid), data",
      citat=(1, r"^Creați o clasă numită Accesare"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r"contor = 1", r"def __init__\(self, ip_client, url, parametri=\{\}\)", r"Accesare\.contor \+= 1", r"self\.parametri = parametri", r"self\.data = timezone\.localtime"),
              A(MID, r"accesare = views\.Accesare\(")],
      pagini=("log",), link="/magazin/log?tabel=tot", drum="Meniu → Info → Log"),
    C("1.8", "lista_parametri(): listă de tupluri (nume, valoare), None dacă nu e setat",
      citat=(1, r"^Pentru clasa Accesare, creați metoda lista_parametri"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r"def lista_parametri", r"rezultat\.append\(\(nume, None\)\)")],
      pagini=("accesare",), link="/magazin/accesare1", drum="Log → click pe o accesare"),
    C("1.9", "string_url() (URL-ul cu query string) și pagina() (doar pagina, / sau /info)",
      citat=(1, r"^Creați în clasa Accesare metodele"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r"def string_url", r"urlencode\(", r"def pagina", r"removeprefix")],
      pagini=("accesare",), link="/magazin/accesare1", drum="Log → click pe o accesare",
      peste_curs="urlencode(doseq=True) refă query string-ul din dicționar; urlsplit și removeprefix scot domeniul și prefixul aplicației"),
    C("1.10", "calculeaza_data(format): text în română, formatul implicit cel cerut, fără cod duplicat; data din /info prin Accesare",
      citat=(1, r"^Creați în clasa Accesare metoda calculeaza_data"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r"def calculeaza_data", r"return formateaza_data"), A(V, r"^def info", r"request\.accesare\.calculeaza_data")],
      pagini=("info",), link="/magazin/info", drum="Meniu → Info"),
    C("1.11", "Middleware pentru IP-ul utilizatorilor",
      citat=(1, r"^Folositi un middleware"), sursa="Lab 1 (get_ip); Curs 1, slide-urile 32-34",
      ancore=[A(MID, r"^def get_ip"), A(MID, r"request\.ip = get_ip"), A(S, r"MiddlewareAccesari")],
      pagini=("index",), link="/magazin/", drum="footerul oricărei pagini"),
    C("1.12", "__str__(): „camp: valoare” cu metodele de mai sus, plus id și IP; afișat în consolă la fiecare accesare",
      citat=(1, r"^Metoda __str__\(\)"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r"def __str__"), A(MID, r"print\(accesare")],
      unde="fereastra neagră a serverului"),
    C("1.13", "/info?data=zi doar data, ?data=timp doar ora, prin calculeaza_data(); parametru opțional, implicit șir vid",
      citat=(1, r"^Faceți astfel încât pagina /info să primească"), sursa="Lab 1",
      ancore=[A(V, r"^class Accesare", r'def calculeaza_data\(self, format=FORMAT_DATA, ce=""\)', r'if ce == "zi"'), A(V, r'request\.GET\.get\("data", ""\)')],
      pagini=("info",), link="/magazin/info?data=zi", drum="Meniu → Info, apoi ?data=zi sau ?data=timp în bara de adrese",
      nota_doc="Lab 1 cere ca metoda să întoarcă HTML-ul secțiunii; Lab 2 cere ca /info să folosească un template care extinde baza.html, deci HTML-ul secțiunii e în info.html, iar metoda întoarce textul datei"),

    # ======================================================== Laboratorul 2, Task 1
    C("2.1.1", "/log afișează toate cererile (inclusiv /log)",
      citat=(2, r"^Sa se scrie o pagină /log"), sursa="Lab 2",
      ancore=[A(V, r"^def log\("), A("t:log.html", r"<h2>Accesări</h2>")],
      pagini=("log",), link="/magazin/log", drum="Meniu → Info → Log"),
    C("2.1.2", "?ultimele=n: ultimele n; eroare dacă nu e număr; peste numărul de accesări: toate și „Exista doar k accesari fata de n accesari cerute”",
      citat=(2, r"^Sa se scrie o pagină /log"), sursa="Lab 2",
      ancore=[A(V, r"^def log\(", r'request\.GET\.get\("ultimele"\)', r"isdigit\(\):$", r"Exista doar"), A("t:log.html", r"if eroare_ultimele")],
      pagini=("log",), link="/magazin/log?ultimele=999", drum="Log, apoi ?ultimele=3"),
    C("2.1.3", "?accesari=nr: secțiune cu numărul de accesări de la pornirea serverului",
      citat=(2, r"^Pagina /log poate primi ca parametru și accesari"), sursa="Lab 2",
      ancore=[A(V, r'"afiseaza_numar"'), A("t:log.html", r"if afiseaza_numar")],
      pagini=("log",), link="/magazin/log?accesari=nr", drum="Log, apoi ?accesari=nr"),
    C("2.1.4", "iduri (repetabil, separat prin virgulă) și dubluri (implicit false): iduri=2,3&iduri=5&iduri=4,2,1 dă 2,3,5,4,1",
      citat=(2, r"^Pagina /log poate primi ca parametru și accesari"), sursa="Lab 2",
      ancore=[A(V, r"^def citeste_iduri", r'getlist\("iduri"\)'), A(V, r"^def log\(", r'"dubluri", "false"', r"vazute = set\(\)")],
      pagini=("log",), link="/magazin/log?iduri=2,3&iduri=5&iduri=4,2,1", drum="Log, apoi ?iduri=2,3&iduri=2&dubluri=true"),
    C("2.1.5", "?accesari=detalii: listă neordonată cu data și ora fiecărei accesări",
      citat=(2, r"^Parametrul accesari poate primi si valoarea"), sursa="Lab 2",
      ancore=[A(V, r'"afiseaza_detalii"'), A("t:log.html", r"if afiseaza_detalii")],
      pagini=("log",), link="/magazin/log?accesari=detalii", drum="Log, apoi ?accesari=detalii"),
    C("2.1.6", "Secțiunea „Parametri”: câți parametri și numele lor",
      citat=(2, r"^Parametrul accesari poate primi si valoarea"), sursa="Lab 2",
      ancore=[A(V, r'"nume_parametri"'), A("t:log.html", r"<h2>Parametri</h2>")],
      pagini=("log",), link="/magazin/log?ultimele=3&accesari=nr", drum="orice /log cu parametri"),
    C("2.1.7", "?tabel=tot (toate proprietățile) sau ?tabel=id,url (doar coloanele cerute)",
      citat=(2, r"^Sa se admita si parametrul tabel"), sursa="Lab 2",
      ancore=[A(V, r"^PROPRIETATI = "), A(V, r"^def log\(", r'tabel == "tot"'), A("t:log.html", r'class="tabel-log"')],
      pagini=("log",), link="/magazin/log?tabel=id,url", drum="Log, apoi ?tabel=tot"),
    C("2.1.8", "Încă două pagini, /istoric și /despre",
      citat=(2, r"^Adăugați încă două pagini"), sursa="Lab 2",
      ancore=[A(U, r'path\("despre"'), A(U, r'path\("istoric"')],
      pagini=("despre", "istoric"), link="/magazin/istoric", drum="Meniu → Despre → Istoric"),
    C("2.1.9", "Sub listă sau tabel: pagina cea mai puțin accesată și cea mai accesată",
      citat=(2, r"^Adăugați încă două pagini"), sursa="Lab 2",
      ancore=[A(V, r"^def pagini_site"), A(V, r"^def log\(", r"numar = \{pagina: 0", r"max\(numar, key=numar\.get\)", r"min\(numar, key=numar\.get\)"), A("t:log.html", r"cea_mai_accesata")],
      pagini=("log",), link="/magazin/log", drum="Log, sub listă"),
    C("2.1.10", "/accesare[id] cu re_path, cu toate informațiile accesării",
      citat=(2, r"^Adăugați încă două pagini"), sursa="Curs 2, slide-urile 6-7 (re_path)",
      ancore=[A(U, r"re_path\("), A(V, r"^def accesare")],
      pagini=("accesare",), link="/magazin/accesare1", drum="Log → click pe o accesare"),

    # ======================================================== Laboratorul 2, Task 2
    C("2.2.1", "Secțiunea „Conținut” în Doc: paginile site-ului cu descriere (principala, despre, istoric, produse, contact, cos_virtual și încă două)",
      citat=(2, r"^În documentație creați o secțiune numită"), sursa="Lab 2", unde="Google Doc, secțiunea „Conținut”"),
    C("2.2.2", "baza.html cu header, main și footer",
      citat=(2, r"^Faceți un template general"), sursa="Curs 2, slide 14 (moștenirea template-urilor)",
      ancore=[A("t:baza.html", r"<header>", r"<main>", r"<footer>")], pagini=("index",), link="/magazin/", drum="orice pagină"),
    C("2.2.3", "Template pentru pagina principală care extinde baza, cu conținutul din Lab 1",
      citat=(2, r"^Faceți un alt template pentru pagina principală"), sursa="Curs 2, slide 14",
      ancore=[A("t:index.html", r"extends")], pagini=("index",), link="/magazin/", drum="pagina principală"),
    C("2.2.4", "Meniu cu submeniuri spre toate paginile din Doc, un submeniu spre secțiuni de pagină, linkuri cu {% url %}",
      citat=(2, r"^In header, faceți un meniu"), sursa="Curs 2, slide 15 ({% url %})",
      ancore=[A("t:baza.html", r'class="meniu"', r"{% url 'index' %}#despre-magazin")],
      pagini=("index",), link="/magazin/", drum="meniul, cu mouse-ul pe o opțiune"),
    C("2.2.5", "nav.css în static: meniu derulant și alte reguli (fundal, responsive)",
      citat=(2, r"^Ceati un fișier nav.css"), sursa="Curs 2, slide-urile 18-21 (fișierele statice)",
      ancore=[A(CSS_NAV, r"li:hover > \.submeniu"), A(CSS_NAV, r'url\("\.\./imagini/fundal'), A(CSS_NAV, r"@media \(max-width", toate=True)],
      pagini=("index",), link="/magazin/", drum="mouse-ul pe meniu; fereastra îngustată"),
    C("2.2.6", "Footer: IP-ul utilizatorului, prin middleware",
      citat=(2, r"^In footer-ul tuturor paginilor"), sursa="Curs 1, slide-urile 32-34",
      ancore=[A("t:baza.html", r"IP-ul tău: \{\{ request\.ip")], pagini=("index",), link="/magazin/", drum="footerul"),
    C("2.2.7", "Footer: copyright și datele firmei prin context processor propriu, din dicționarul FIRMA din settings",
      citat=(2, r"^In footer-ul tuturor paginilor"), sursa="Curs 2, slide-urile 23-28 (context processors)",
      ancore=[A(CTX, r"^def date_firma"), A(S, r"magazin\.ctx_processors\.date_firma"), A(S, r"^FIRMA = ", r'"email"', r'"prag_livrare_gratuita"'), A("t:baza.html", r"&copy;")],
      pagini=("index",), link="/magazin/", drum="footerul"),
    C("2.2.8", "/info, /log, /despre și celelalte extind baza.html",
      citat=(2, r"^Modificați toate paginile existente"), sursa="Curs 2, slide 14",
      ancore=[A("t:info.html", r"extends"), A("t:log.html", r"extends"), A("t:despre.html", r"extends")],
      pagini=("info", "log", "despre"), link="/magazin/despre", drum="Meniu → Despre"),
    C("2.2.9", "Câte o imagine în principală și în despre, din static, cu {% static %}; static împărțit pe subfoldere",
      citat=(2, r"^Atât în pagina principală cât și în despre"), sursa="Curs 2, slide 19 ({% static %})",
      ancore=[A("t:index.html", r"{% static 'imagini/acasa\.svg' %}"), A("t:despre.html", r"{% static 'imagini/despre\.svg' %}")],
      pagini=("index", "despre"), link="/magazin/despre", drum="pagina principală; Meniu → Despre"),
    C("2.2.10", "in_lucru.html extinde baza, cu titlul „In lucru” și un paragraf",
      citat=(2, r"^Creați un template in_lucru.html"), sursa="Curs 2, slide 14",
      ancore=[A("t:in_lucru.html", r"extends"), A("t:in_lucru.html", r"<h1>")],
      pagini=("cos_virtual", "servicii"), link="/magazin/cos_virtual", drum="Meniu → Coș"),
    C("2.2.11", "Linkurile din meniu încă neimplementate au un view care randează in_lucru.html",
      citat=(2, r"^Toate linkurile din meniu pentru care"), sursa="Lab 2",
      ancore=[A(V, r"^def in_lucru"), A(V, r"^def servicii"), A(V, r"^def cos_virtual")],
      pagini=("cos_virtual", "servicii"), link="/magazin/servicii", drum="Meniu → Servicii"),

    # ======================================================== Laboratorul 2, Task 3
    C("2.3.1", "Diagrama bazei: 5-8 entități, produs cu minim 7 atribute, categorie cu nume/descriere/culoare/siglă, 1-n și n-n, 6 tipuri de atribute, un vector, o entitate slabă, FN3",
      citat=(2, r"^Veti realiza o diagrama pentru baza de date"), sursa="Lab 2",
      unde="`docs/diagrama.png`, `docs/diagrama.drawio`; secțiunea din Doc"),

    # ======================================================== Laboratorul 3, Task 1
    C("3.1.1", "Modelele din diagramă",
      citat=(3, r"^Realizati modelele corespunzatoare"), sursa="Curs 3, slide-urile 10-44",
      ancore=[A(M, r"^class Categorie\("), A(M, r"^class Brand\("), A(M, r"^class ServiciuAditional\("), A(M, r"^class Produs\("), A(M, r"^class Promotie\("), A(M, r"^class DocumentProdus\(", r"on_delete=models\.CASCADE", r"models\.UniqueConstraint\(")],
      pagini=("admin:index",), link="/admin/", drum="Admin → secțiunea Magazin"),
    C("3.1.2", "[5%] Minim 5 câmpuri care admit null",
      citat=(3, r"^\[5%\] vor exista minim 5"), sursa="Curs 3, slide 12",
      ancore=[A(M, r"null=True", toate=True)], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă"),
    C("3.1.3", "[5%] Minim un câmp unic, altul decât id",
      citat=(3, r"^\[5%\] va exista minim un câmp unic"), sursa="Curs 3, slide 13",
      ancore=[A(M, r"unique=True", toate=True)], pagini=("admin:magazin_categorie_add",), link="/admin/magazin/categorie/add/", drum="Admin → Categorii → Adaugă"),
    C("3.1.4", "[5%] Minim un EmailField, URLField sau SlugField",
      citat=(3, r"^\[5%\] va exista minim un câmp care are tipul"), sursa="Curs 3, slide 24",
      ancore=[A(M, r"site_oficial = models\.URLField")], pagini=("admin:magazin_brand_add",), link="/admin/magazin/brand/add/", drum="Admin → Branduri → Adaugă"),
    C("3.1.5", "[5%] Ordonare implicită la minim 2 modele",
      citat=(3, r"^\[5%\] pentru minim 2 modele"), sursa="Curs 3, slide 33 (Meta.ordering)",
      ancore=[A(M, r"ordering = ", toate=True)], pagini=("admin:magazin_brand_changelist",), link="/admin/magazin/brand/", drum="Admin → Branduri"),
    C("3.1.6", "[10%] Minim un câmp cu choices",
      citat=(3, r"^\[10%\] va exista minim un câmp cu choices"), sursa="Curs 3, slide-urile 29-30",
      ancore=[A(M, r"choices=Unitate\.choices"), A(M, r"choices=ClasaEnergetica\.choices")], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă"),
    C("3.1.7", "[10%] Minim 4 câmpuri cu default, unul admite loc liber în formularul din admin",
      citat=(3, r"^\[10%\] vor exista minim 4 câmpuri cu valoare default"), sursa="Curs 3, slide 14",
      ancore=[A(M, r'default="#1f5f8b"'), A(M, r"default=Culoare\.ALB"), A(M, r"default=list")], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă"),
    C("3.1.8", "[5%] Minim 5 câmpuri cu help_text (arăți unde se afișează)",
      citat=(3, r"^\[5%\] minim 5 câmpuri vor avea definit help_text"), sursa="Curs 3, slide 26",
      ancore=[A(M, r"help_text=", toate=True)], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă, secțiunea „Opționale”"),
    C("3.1.9", "[5%] Minim un DateTimeField cu valoarea implicită data adăugării",
      citat=(3, r"^\[5%\]va exista minim un câmp de tip datetime"), sursa="Curs 3, slide 18 (auto_now_add)",
      ancore=[A(M, r"^class Produs\(", r"auto_now_add=True"), A(ADM, r'readonly_fields = \("data_adaugare",\)')], pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse → un produs, „Date generale”"),
    C("3.1.10", "[10%] Mesaje de eroare proprii în minim 5 câmpuri",
      citat=(3, r"^\[10%\] veți defini în minim 5 câmpuri mesaje de eroare"), sursa="Curs 3, slide-urile 14-15 (error_messages)",
      ancore=[A(M, r"error_messages", toate=True), A(ADM, r"^class AdminCuMesajeDinModel")],
      pagini=("admin:magazin_brand_add", "admin:magazin_produs_add"), link="/admin/magazin/brand/add/", drum="Admin → Branduri → Adaugă, cu site-ul „bosch”",
      peste_curs="AdminCuMesajeDinModel face ca mesajele din model să apară și în formularele din admin (decizia 0001)"),
    C("3.1.11", "[25%] Minim 5 constrângeri cu models.Q",
      citat=(3, r"^\[25%\] definiți minim 5 constrângeri"), sursa="Curs 3, slide-urile 36 și 41 (CheckConstraint cu Q)",
      ancore=[A(M, r"condition=models\.Q\(", toate=True)], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă, cu stocul -3"),
    C("3.1.12", "[10%] Minim 4 câmpuri indexate",
      citat=(3, r"^\[10%\] alegeți minim 4 câmpuri"), sursa="Curs 3, slide-urile 37-38 (Meta.indexes)",
      ancore=[A(M, r"models\.Index\(", toate=True)], unde="pgAdmin: indexurile tabelelor"),
    C("3.1.13", "[5%] Minim un ImageField sau FileField",
      citat=(3, r"^\[5%\] Să aveți minim un câmp de tip ImageField"), sursa="Curs 3, slide-urile 19-23",
      ancore=[A(M, r"models\.ImageField"), A(M, r"models\.FileField")], pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă"),

    # ======================================================== Laboratorul 3, Task 2 și 3
    C("3.2.1", "Baza de date și un user nou, creat cu comenzile din creare_user.sql",
      citat=(3, r"^Creați o bază de date a proiectului"), sursa="Lab 3",
      ancore=[A("creare_user.sql", r"^CREATE USER magazin"), A(S, r"^DATABASES = ")], unde="pgAdmin"),
    C("3.2.2", "Superuser nou și logare în admin",
      citat=(3, r"^Creați o bază de date a proiectului"), sursa="Curs 3", unde="contul `admin` (createsuperuser)",
      pagini=("admin:index",), link="/admin/", drum="/admin/, cu userul admin"),
    C("3.2.3", "Minim 10 produse și minim 5 rânduri în celelalte tabele, introduse din admin",
      citat=(3, r"^Creați o bază de date a proiectului"), sursa="Lab 3", unde="baza de date; `date/backup.sql`",
      pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse"),
    C("3.2.4", "Numele la plural corecte",
      citat=(3, r"^Creați o bază de date a proiectului"), sursa="Curs 3, slide 33 (verbose_name_plural)",
      ancore=[A(M, r"verbose_name_plural = ", toate=True)], pagini=("admin:index",), link="/admin/", drum="Admin, pagina principală"),
    C("3.2.5", "Afișare relevantă în admin (__str__) pentru fiecare model",
      citat=(3, r"^Creați o bază de date a proiectului"), sursa="Curs 3, slide 39 (__str__)",
      ancore=[A(M, r"def __str__", toate=True), A(ADM, r"^@admin\.register", toate=True)], pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/promotie/", drum="Admin → Promoții"),
    C("3.3.1", "Proiectul pe GitHub, linkul în tabel, câte un commit pe etapă, cu -m",
      citat=(3, r"^Adăugați proiectul pe github"), sursa="Lab 3", unde="GitHub; `git log`"),

    # ======================================================== Laboratorul 4, Task admin
    C("4.1.1", "Altă ordine a coloanelor la minim un model; o caracteristică a entității legate 1-n",
      citat=(4, r"^Schimbați ordinea implicită"), sursa="Curs 4, slide 3 (list_display, notația cu __)",
      ancore=[A(ADM, r"^class ProdusAdmin", r"^    list_display = \(", r'"tara_brand"', r"def tara_brand")],
      pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse"),
    C("4.1.2", "@admin.display și format_html: o coloană formatată",
      citat=(4, r"^Folosiți decoratorul @admin\.display"), sursa="Curs 4, slide 6",
      ancore=[A(ADM, r"^from django\.utils\.html import format_html"), A(ADM, r"def stoc_colorat"), A(ADM, r"def culoare_si_sigla")],
      pagini=("admin:magazin_produs_changelist", "admin:magazin_categorie_changelist"), link="/admin/magazin/produs/", drum="Admin → Produse, coloana Stoc"),
    C("4.1.3", "Câmp de căutare după două câmpuri la fiecare model, cu search_help_text",
      citat=(4, r"^Pentru fiecare model faceti un câmp de cautare"), sursa="Curs 4, slide 4",
      ancore=[A(ADM, r"search_fields = ", toate=True), A(ADM, r"search_help_text = ", toate=True)],
      pagini=("admin:magazin_produs_changelist", "admin:magazin_brand_changelist"), link="/admin/magazin/produs/?q=bosch", drum="Admin → Produse, caseta de căutare"),
    C("4.1.4", "La un model, ordonare crescătoare sau descrescătoare după o coloană aleasă",
      citat=(4, r"^Pentru un model \(la alegere\)"), sursa="Curs 4, slide 4 (ordering)",
      ancore=[A(ADM, r'ordering = \("pret",\)')], pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse"),
    C("4.1.5", "Filtre laterale la minim un model",
      citat=(4, r"^Adaugati filtre laterale"), sursa="Curs 4, slide 3 (list_filter)",
      ancore=[A(ADM, r"list_filter = ", toate=True)], pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse, dreapta"),
    C("4.1.6", "5 itemi pe pagină la un tabel cu mai mult de 5 intrări",
      citat=(4, r"^Schimbati numarul de itemuri"), sursa="Curs 4, slide 4 (list_per_page)",
      ancore=[A(ADM, r"list_per_page = 5")], pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse, jos"),
    C("4.1.7", "Formular în minim 2 secțiuni, una colapsabilă (doar câmpuri opționale)",
      citat=(4, r"^Minim un model sa aibă în formular"), sursa="Curs 4, slide 11 (fieldsets)",
      ancore=[A(ADM, r"^class ProdusAdmin", r"fieldsets = \(", r'"classes": \("collapse",\)')],
      pagini=("admin:magazin_produs_add",), link="/admin/magazin/produs/add/", drum="Admin → Produse → Adaugă"),
    C("4.1.8", "Titlul tab-ului, textul din antet, titlul paginii principale, „View site” spre aplicație",
      citat=(4, r"^Personalizati pagina de administrare"), sursa="Curs 4, slide 15",
      ancore=[A(ADM, r"site_title = "), A(ADM, r"site_header = "), A(ADM, r"index_title = "), A(ADM, r"site_url = ")],
      pagini=("admin:index",), link="/admin/", drum="/admin/, sus"),
    C("4.1.9", "Stilizarea adminului: fundalul paginii, al meniului, sigla din header, rândul selectat, breadcrumbs",
      citat=(4, r"^Schimbați stilizarea paginii de administrare"), sursa="Curs 4, slide 17 (base_site.html)",
      ancore=[A(ADMIN_BAZA, r"--body-bg"), A(ADMIN_BAZA, r"--selected-row"), A(ADMIN_BAZA, r"--breadcrumbs-bg"), A(ADMIN_BAZA, r"block branding"), A(S, r'"DIRS"')],
      pagini=("admin:index",), link="/admin/", drum="/admin/"),
    C("4.1.10", "Minim 2 acțiuni la un model (export CSV sau JSON, actualizarea unui câmp)",
      citat=(4, r"^Pentru minim un model realizați minim 2 acțiuni"), sursa="Curs 4, slide 9 (actions)",
      ancore=[A(ADM, r"^class ProdusAdmin", r"actions = "), A(ADM, r"def exporta_csv"), A(ADM, r"def marcheaza_epuizat")],
      pagini=("admin:magazin_produs_changelist",), link="/admin/magazin/produs/", drum="Admin → Produse, bifezi produse, apoi lista Acțiune"),

    # ======================================================== Laboratorul 4, Task bonus
    C("4.2.1", "Bonus: script care generează INSERT-uri cu date aleatoare, dar valide, pentru produse",
      citat=(4, r"^Task bonus\. Realizați un script"), sursa="Curs 5, slide 36 (comenzi manage.py)",
      ancore=[A(GEN, r"^class Command", r"    def handle"), A(GEN, r"INSERT INTO")],
      unde="`python manage.py genereaza_produse`; `date/produse_generate.sql`",
      peste_curs="BaseCommand: comanda proprie pentru manage.py"),

    # ======================================================== Laboratorul 4, Task QuerySets
    C("4.3.1", "Namespacing: template-urile în templates/magazin/, render(\"magazin/sablon.html\")",
      citat=(4, r"^Important! Deoarece crește numărul de șabloane"), sursa="Curs 2, slide 9",
      ancore=[A(V, r'"magazin/index\.html"')], pagini=("index",), link="/magazin/", drum="pagina principală"),
    C("4.3.2", "Pagina cu toate produsele: chenar, nume, câteva specificații, imagine (implicit „imagine indisponibilă”), categoria",
      citat=(4, r"^Realizați \(folosind template-uri\) o pagină"), sursa="Curs 4, slide-urile 19-23 (QuerySet)",
      ancore=[A(V, r"^def produse\("), A("t:produs_card.html", r"imagine_indisponibila"), A("t:produs_card.html", r'class="specificatii"')],
      pagini=("produse",), link="/magazin/produse", drum="Meniu → Produse"),
    C("4.3.3", "Link în nume spre pagina produsului (get_absolute_url); pagină de eroare pentru produs inexistent",
      citat=(4, r"^Fiecare produs va avea un link în nume"), sursa="Curs 4, slide 27 (DoesNotExist)",
      ancore=[A(M, r'return reverse\("produs"'), A(V, r"^def produs\(", r"return eroare"), A("t:produs.html", r"<h1>")],
      pagini=("produs",), link="/magazin/produse/1", drum="Produse → click pe numele unui produs; pagina de eroare: /magazin/produse/99999"),
    C("4.3.4", "„Produse din aceeași categorie”: K aleatoare (nume, imagine, preț), click duce la produs",
      citat=(4, r"^Fiecare produs va avea un link în nume"), sursa="Curs 4, slide 22 (order_by(\"?\"))",
      ancore=[A(S, r"^K_PRODUSE_SIMILARE"), A(V, r'\.order_by\("\?"\)\[:settings\.K_PRODUSE_SIMILARE\]'), A("t:produs.html", r'class="similare"')],
      pagini=("produs",), link="/magazin/produse/1", drum="Produse → un produs → jos"),
    C("4.3.5", "Parametru de sortare a/d și parametru pentru coloană (o singură coloană)",
      citat=(4, r"^Pentru pagina de produse veti accepta"), sursa="Curs 4, slide 22 (order_by)",
      ancore=[A(V, r"^COLOANE_SORTARE"), A(V, r'request\.GET\.get\("coloana"'), A(V, r'request\.GET\.get\("sort"'), A("t:produse.html", r'class="sortare"')],
      pagini=("produse", "categorie"), link="/magazin/produse?coloana=pret&sort=d", drum="Produse → linkurile de sortare"),
    C("4.3.6", "stoc și taguri (ArrayField); STOC_MIN în setări; produsele cu stoc limitat marcate",
      citat=(4, r"^Pentru fiecare produs veți adăuga"), sursa="Curs 3, slide 44 (ArrayField)",
      ancore=[A(M, r"stoc = models\.PositiveIntegerField"), A(M, r"taguri = ArrayField"), A(S, r'"django\.contrib\.postgres"'), A(M, r"def stoc_limitat"), A(S, r"^STOC_MIN"), A("t:stoc.html", r"elif produs\.stoc_limitat")],
      pagini=("produse", "produs"), link="/magazin/produse?coloana=stoc&sort=a", drum="Produse, sortate după stoc"),
    C("4.3.7", "Tagurile ca linkuri (în listă și în pagina produsului); click adaugă un parametru în URL",
      citat=(4, r"^Pentru fiecare produs veți adăuga"), sursa="Lab 4",
      ancore=[A(TAG, r"def adauga_tag"), A("t:produs_card.html", r"adauga_tag")],
      pagini=("produse", "produs"), link="/magazin/produse?tag=NoFrost", drum="Produse → click pe un tag",
      peste_curs="tagul simplu adauga_tag construiește linkul cu tagul în plus, păstrând restul parametrilor"),
    C("4.3.8", "Filtrare după mai multe taguri (toate cele active); tagurile active deasupra, cu „x”",
      citat=(4, r"^Filtrarea se poate realiza si dupa mai multe taguri"), sursa="Curs 4, slide 21 (__contains)",
      ancore=[A(V, r"taguri__contains"), A("t:produse.html", r"scoate_tag"), A(TAG, r"def scoate_tag")],
      pagini=("produse", "categorie"), link="/magazin/produse?tag=NoFrost&tag=Inverter", drum="Produse → două taguri, apoi „x”",
      peste_curs="tagul simplu scoate_tag face linkul fără tagul pe care s-a dat „x”"),
    C("4.3.9", "Paginator cu PROD_PER_PAG; „pagina X din Y” sus și jos; anterior/următor; „Se afișează produsele între k și k+n din x”; linkurile păstrează sortarea și filtrarea",
      citat=(4, r"^Implementati paginarea produselor"), sursa="Curs 4, slide-urile 29-31 (Paginator)",
      ancore=[A(V, r"Paginator\("), A(V, r"get_page\("), A(S, r"^PROD_PER_PAG"), A("t:paginare.html", r"querystring", toate=True), A("t:produse.html", r"Se afișează produsele")],
      pagini=("produse", "categorie"), link="/magazin/produse?coloana=pret&sort=d&pagina=2", drum="Produse → sortezi, apoi pagina următoare",
      peste_curs="{% querystring %} schimbă doar parametrul pagina și îi păstrează pe ceilalți"),
    C("4.3.10", "/categorii/nume_categorie: produsele categoriei, același template, detalii despre categorie",
      citat=(4, r"^Veți realiza și pagini pentru categorii"), sursa="Lab 4",
      ancore=[A(U, r'"categorii/<str:nume>"'), A(V, r"^def categorie", r"cat\.produse\.all"), A("t:produse.html", r"antet-categorie")],
      pagini=("categorie",), link="/magazin/categorii/Frigidere", drum="Meniu → Categorii → Frigidere"),
    C("4.3.11", "Meniul „Categorii” generat din tabel, doar categoriile cu produse",
      citat=(4, r"^În meniu veți crea o secțiune numită"), sursa="Curs 2, slide-urile 23-28 (context processors); Curs 3, slide 35 (__isnull)",
      ancore=[A(CTX, r"^def categorii_meniu", r"produse__isnull=False"), A("t:baza.html", r"categorii_meniu")],
      pagini=("index",), link="/magazin/", drum="Meniu → Categorii (Congelatoare lipsește, n-are produse)",
      peste_curs="distinct() scoate categoria repetată: filtrul pe relația inversă dă câte un rând pentru fiecare produs al ei"),
    C("4.3.12", "Culoarea și iconul categoriei din baza de date, vizibile în afișarea produselor",
      citat=(4, r"^Pentru fiecare categorie veți stabili o culoare"), sursa="Lab 4",
      ancore=[A("t:produs_card.html", r"--culoare"), A("t:produs_card.html", r"categorie\.sigla"), A(CSS_PROD, r"^\.categorie-produs")],
      pagini=("produse",), link="/magazin/produse", drum="Meniu → Produse"),
    C("4.3.13", "Pagina categoriei cu culoarea și iconul; paginare, sortare și taguri doar în categorie; categoria din produs e link spre ea",
      citat=(4, r"^Pagina proprie categoriei trebuie"), sursa="Lab 4",
      ancore=[A("t:produse.html", r"--culoare: {{ categorie\.culoare"), A(V, r"^def lista_produse"), A("t:produs_card.html", r"categorie\.get_absolute_url")],
      pagini=("categorie",), link="/magazin/categorii/Frigidere?coloana=pret&sort=a", drum="Produse → click pe categoria unui produs"),

    # ======================================================== Laboratoarele 5 și 6
    C('5.1.1', 'Fiecare tip de mesaj de minim 2 ori, justificat în Doc',
      citat=(5, r'^Folosiți framework-ul de mesaje'),
      sursa='Curs 5, slide-urile 3-7 (setările, inclusiv `MESSAGE_LEVEL` pe slide-ul 4, `messages.add_message`, afișarea în template, redirect cu mesaje)',
      ancore=[A(V, r'messages\.(success|error|warning|info|debug)\(', toate=True)],
      pagini=('contact', 'produse', 'adauga_produs', 'login', 'logout'), link='/magazin/contact', drum='orice formular trimis: mesajul apare sus, o singură dată'),
    C('5.1.2', 'Stil CSS propriu pentru fiecare tip',
      citat=(5, r'^Pentru fiecare tip de mesaj'),
      sursa='Curs 5, slide 6 (`message.tags` în template)',
      ancore=[A(S, r'^MESSAGE_TAGS', r'^MESSAGE_LEVEL'), A(CSS_NAV, r'^\.mesaj\.debug \{', r'^\.mesaj\.info \{', r'^\.mesaj\.success \{', r'^\.mesaj\.warning \{', r'^\.mesaj\.error \{'), A("t:baza.html", r'class="mesaj \{\{ message\.tags')],
      pagini=('contact', 'produse', 'adauga_produs', 'login', 'logout'), link='/magazin/contact', drum='orice formular trimis: mesajul apare sus, o singură dată'),
    C('5.2.1', 'Filtre pentru toate câmpurile, cu forms.Form, pe ambele pagini',
      citat=(5, r'^Sa se implementeze filtre pentru toate'),
      sursa='Curs 5, slide-urile 9-13 (clasa Form, view cu formular, afișarea în template)',
      ancore=[A(F, r'^class FiltruProduseForm'), A(V, r'trimis = any\(', r'produse = filtreaza\('), A("t:produse.html", r'<form class="formular-produse" method="get"')],
      pagini=('produse', 'categorie'), link='/magazin/produse?pret_min=1000&pret_max=3000', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.2', 'Produsele filtrate, mesaj dacă nu există',
      citat=(5, r'^In urma submitului se vor afisa'),
      sursa='Curs 5, slide-urile 11-12; filtrele pe QuerySet din Lab 4',
      ancore=[A(V, r'^def filtreaza'), A("t:produse.html", r'Niciun produs nu respectă filtrele')],
      pagini=('produse', 'categorie'), link='/magazin/produse?nume=Inexistent', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.3', 'Tot ce mergea înainte merge în continuare',
      citat=(5, r'^Important! Toate optiunile paginilor'),
      sursa='Lab 4 (paginare, sortare, taguri)',
      ancore=[A(V, r'produse = filtreaza\(', r'order_by\(camp if sens', r'paginator = Paginator\('), A("t:produse.html", r'<select name="coloana">', r'name="tag" value'), A("t:paginare.html", r"querystring", toate=True)],
      pagini=('produse', 'categorie'), link='/magazin/produse?coloana=pret&sort=d&pret_min=500&pagina=2', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.4', 'Widgetul potrivit tipului de câmp',
      citat=(5, r'^Tipul de input \(widget\)'),
      sursa='Curs 5, slide 10 și 16 (widget) și 21 (proprietățile câmpurilor)',
      ancore=[A(F, r'^class FiltruProduseForm', r'brand = forms\.ModelChoiceField', r'clasa_energetica = forms\.ChoiceField', r'serviciu = forms\.ModelChoiceField', r'imagine = forms\.ChoiceField', r'adaugat_dupa = forms\.DateField', r'DateInput\(attrs=\{"type": "date"\}\)')],
      pagini=('produse', 'categorie'), link='/magazin/produse', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.5', 'Minim 3 validări pe câmpuri, cu mesaje proprii',
      citat=(5, r'^Se vor realiza minim 3 validari pe campuri'),
      sursa='Curs 5, slide-urile 16-19 (validarea, `clean_<camp>`, erorile în template)',
      ancore=[A(F, r'^class FiltruProduseForm', r'def clean_nume', r'def clean_cod_model', r'def clean_adaugat_dupa', r'    def clean\(self\)')],
      pagini=('produse', 'categorie'), link='/magazin/produse?nume=%3F%3F&adaugat_dupa=2099-01-01&pret_min=5&pret_max=1', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.6', 'Un filtru pe un ForeignKey',
      citat=(5, r'^Se va face si un filtru care implica un ForeignKey'),
      sursa='Curs 5, slide 9; relațiile din Lab 3',
      ancore=[A(F, r'^class FiltruProduseForm', r'brand = forms\.ModelChoiceField'), A(V, r'filter\(brand=f\["brand"\]\)')],
      pagini=('produse', 'categorie'), link='/magazin/produse?brand=1', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.7', 'Produse pe pagină, cu avertisment la repaginare',
      citat=(5, r'^In formular va fi si un camp în care se precizeaza'),
      sursa='Curs 5, slide-urile 3-7 (mesaje)',
      ancore=[A(F, r'^class FiltruProduseForm', r'pe_pagina = forms\.ChoiceField', r'pe_pagina_anterior = '), A(V, r'pe_pagina = int\(form\.cleaned_data'), A(V, r'messages\.warning\(request, "Ați schimbat')],
      pagini=('produse', 'categorie'), link='/magazin/produse?pe_pagina=12&pe_pagina_anterior=6', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.8', '1, 2 sau 3 coloane; grid complet',
      citat=(5, r'^Va fi și un ChoiceField cu valorile 1,2,3'),
      sursa='Curs 5, slide 9 (ChoiceField)',
      ancore=[A(F, r'^class FiltruProduseForm', r'coloane = forms\.ChoiceField'), A(V, r'coloane = int\(form\.cleaned_data'), A("t:produse.html", r'--coloane: \{\{ coloane'), A(CSS_PROD, r'repeat\(var\(--coloane\)')],
      pagini=('produse', 'categorie'), link='/magazin/produse?coloane=2', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.9', 'Categoria: setată, ascunsă, readonly, verificată la server',
      citat=(5, r'^Unul dintre câmpuri va fi și pentru categorie'),
      sursa='Curs 5, slide 10 (widget); câmpurile ascunse din `produse.html`',
      ancore=[A(F, r'HiddenInput\(attrs=\{"readonly"'), A(V, r'Categoria din filtru a fost modificată')],
      pagini=('produse', 'categorie'), link='/magazin/categorii/Frigidere?categorie=999999', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.2.10', 'Reset cu confirmare',
      citat=(5, r'^Formularul permite si resetarea filtrelor'),
      sursa='HTML/JS simplu',
      ancore=[A("t:produse.html", r'confirm\('), A(V, r'Filtrele au fost resetate')],
      pagini=('produse', 'categorie'), link='/magazin/produse?resetat=1', drum='Meniu → Produse → formularul de filtrare din stânga'),
    C('5.3.0', 'Pagina de contact, fără model',
      citat=(5, r'^Se va implementa o pagina de contact'),
      sursa='Curs 5, slide-urile 9-13',
      ancore=[A(F, r'^class ContactForm'), A(V, r'^def contact\('), A("t:contact.html", r'<form class="formular" id="form-contact"')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.1', 'Nume și prenume (0.1)',
      citat=(5, r'^\(0\.1\) Nume \(string'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'^class ContactForm', r'    nume = forms\.CharField', r'    prenume = forms\.CharField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.2', 'CNP cu contor de cifre (0.2)',
      citat=(5, r'^\(0\.2\) CNP'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'    cnp = forms\.CharField'), A(JS, r'Contorul de cifre')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.3', 'Data nașterii cu calendar (0.1)',
      citat=(5, r'^\(0\.1\) Data nasterii'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'^class ContactForm', r'    data_nasterii = forms\.DateField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.4', 'E-mail și confirmare (0.1)',
      citat=(5, r'^\(0\.1\) E-mail \(camp obligatoriu\)'),
      sursa='Curs 5, slide 17 (exemplul de la curs cu e-mailul, în `clean()`)',
      ancore=[A(F, r'^class ContactForm', r'    email = forms\.EmailField', r'    confirmare_email = forms\.EmailField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.5', 'Telefon (0.1)',
      citat=(5, r'^\(0\.1\) Telefon'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'^class ContactForm', r'    telefon = forms\.CharField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.6', 'Tipul mesajului (0.1)',
      citat=(5, r'^\(0\.1\) Tip mesaj'),
      sursa='Curs 5, slide 9',
      ancore=[A(F, r'    tip_mesaj = forms\.ModelChoiceField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact',
      peste_curs='ModelChoiceField cu empty_label: valorile vin din tabel, iar „neselectat” e opțiunea goală'),
    C('5.3.7', 'Departamentul, dependent de tip (0.3)',
      citat=(5, r'^\(0\.3\) departament destinatie'),
      sursa='Curs 3 (modele, M:N); Curs 5, slide 9',
      ancore=[A(M, r'^class Departament'), A(M, r'^class TipMesaj', r'departamente = models\.ManyToManyField\(Departament'), A('magazin/migrations/0002_departamente_tipuri_mesaje.py', r'^TIPURI = '), A(JS, r'Departamentele se schimbă')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact',
      peste_curs='json_script trimite legăturile tip → departamente către contact.js'),
    C('5.3.8', 'Subiect, zile de așteptare, mesaj (0.05 fiecare)',
      citat=(5, r'^\(0\.05\) Subiect'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'    subiect = forms\.CharField', r'    zile_asteptare = forms\.IntegerField', r'    mesaj = forms\.CharField')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.9', 'Trei imagini care apar pe rând (0.35)',
      citat=(5, r'^\(0\.35\) Imagini asociate'),
      sursa='Curs 5, slide 21; `request.FILES`',
      ancore=[A(F, r'    imagine1 = forms\.ImageField'), A(JS, r'Imaginile apar pe rând'), A("t:contact.html", r'enctype="multipart/form-data"')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.10', 'Acord GDPR, submit blocat (0.2)',
      citat=(5, r'^\(0\.2\)acord prelucrare date GDPR'),
      sursa='Curs 5, slide 21',
      ancore=[A(F, r'    acord_gdpr = forms\.BooleanField'), A(JS, r'Butonul de trimitere e blocat')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.11', 'Codul cererii, ascuns (0.2)',
      citat=(5, r'^\(0\.2\) cod cerere'),
      sursa='Curs 5, slide 10 (widget-urile; aici `HiddenInput`)',
      ancore=[A(F, r'    cod_cerere = forms\.CharField'), A(VAL, r'^def genereaza_cod_cerere'), A(V, r'initial=\{\"cod_cerere\"')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.12', 'Butoane și eticheta de semnătură (0.1)',
      citat=(5, r'^\(0\.1\)un buton de trimitere'),
      sursa='HTML',
      ancore=[A("t:contact.html", r'type="submit"', r'type="reset"'), A(F, r'label="Mesaj \(semnați')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.13', 'Cum se scriu validările',
      citat=(5, r'^Se vor realiza urmatoarele validari pe campuri'),
      sursa='Curs 5, slide-urile 16-18 și 22 (validatoare personalizate)',
      ancore=[A(VAL, r'^def incepe_cu_majuscula'), A(VAL, r'^def majuscula_dupa_separator'), A(VAL, r'^def fara_linkuri'), A(F, r'validators=\[incepe_cu_majuscula, majuscula_dupa_separator\]', toate=True)],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.14', 'Expeditorul e major (0.1)',
      citat=(5, r'^\(0\.1\) Expeditorul trebuie sa fie major'),
      sursa='Curs 5, slide 16 (`clean_<camp>`)',
      ancore=[A(F, r'^class ContactForm', r'def clean_data_nasterii'), A(VAL, r'^def varsta'), A(VAL, r'^def este_major')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.15', 'Mesajul: cuvinte și linkuri (0.3)',
      citat=(5, r'^\(0\.3\) Mesajul trebuie sa contina intre 5 si 100'),
      sursa='Curs 5, slide 22',
      ancore=[A(F, r'def clean_mesaj'), A(VAL, r'^def cuvinte'), A(VAL, r'^def fara_linkuri')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.16', 'Tip și departament din tabel, nu „neselectat” (0.2)',
      citat=(5, r'^\(0\.2\) Atât pentru tipul de mesaj'),
      sursa='Curs 5, slide 18 (`error_messages` în câmpurile formularului)',
      ancore=[A(F, r'^class ContactForm', r'    tip_mesaj = forms\.ModelChoiceField', r'"invalid_choice": "Tipul de mesaj ales', r'    departament = forms\.ModelChoiceField', r'"invalid_choice": "Departamentul ales', r'def clean_tip_mesaj', r'nu poate rămâne „neselectat”', r'def clean_departament', r'nu poate rămâne „neselectat”')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.17', 'CNP valid (0.2)',
      citat=(5, r'^\(0\.2\) Se va verifica faptul ca CNP-ul'),
      sursa='Curs 5, slide 16 (`clean_<camp>`)',
      ancore=[A(F, r'def clean_cnp'), A(VAL, r'^def data_din_cnp')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.18', 'E-mail temporar respins (0.1)',
      citat=(5, r'^\(0\.1\) Verificati ca e-mailul nu este unul temporar'),
      sursa='Curs 5, slide 16 (`clean_<camp>`)',
      ancore=[A(F, r'^EMAILURI_TEMPORARE'), A(F, r'^class ContactForm', r'def clean_email')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.19', 'Literă mare la început, doar litere, spații, cratimă (0.2)',
      citat=(5, r'^\(0\.2\) Se va realiza o functie care va primi un sir'),
      sursa='Curs 5, slide 22',
      ancore=[A(VAL, r'^def incepe_cu_majuscula'), A(F, r'^class ContactForm', r'    nume = forms\.CharField', r'validators=\[incepe_cu_majuscula', r'    prenume = forms\.CharField', r'validators=\[incepe_cu_majuscula', r'validators=\[incepe_cu_majuscula, fara_linkuri\]')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.20', 'Literă mare după spațiu sau cratimă (0.1)',
      citat=(5, r'^\(0\.1\) Pentru nume si prenume, cu o alta functie'),
      sursa='Curs 5, slide 22',
      ancore=[A(VAL, r'^def majuscula_dupa_separator')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.21', 'Acordul GDPR verificat la server (0.1)',
      citat=(5, r'^\(0\.1\) se va verifica din nou daca user-ul si-a dat acordul'),
      sursa='Curs 5, slide 16 (`clean_<camp>`)',
      ancore=[A(F, r'def clean_acord_gdpr')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.22', 'Codul cererii verificat (0.2)',
      citat=(5, r'^\(0\.2\) se va verifica codul cererii'),
      sursa='Curs 5, slide 16 (`clean_<camp>`)',
      ancore=[A(F, r'def clean_cod_cerere'), A(VAL, r'^def cod_cerere_valid')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.23', 'Validările din clean()',
      citat=(5, r'^Se vor realiza urmatoarele validari generale'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'^class ContactForm', r'    def clean\(self\)')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.23a', 'E-mailul și confirmarea coincid (0.1)',
      citat=(5, r'^\(0\.1\) Se pastreaza validarea de la curs'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'Adresele de e-mail nu coincid')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact',
      peste_curs='add_error pune eroarea lângă câmpul greșit, nu deasupra formularului'),
    C('5.3.23b', 'Semnătura (0.1)',
      citat=(5, r'^\(0\.1\) Se va verifica daca la finalul mesajului'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'ca semnătură')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.23c', 'Zilele de așteptare după tip (0.4)',
      citat=(5, r'^\(0\.4\) Se va verifica daca numarul de zile'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'zilele de așteptare sunt între')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.23d', 'CNP-ul și data nașterii (0.1)',
      citat=(5, r'^\(0\.1\) Se va verifica faptul ca CNP-ul corespunde'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'CNP-ul nu corespunde cu data nașterii')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.23e', 'Tipul și departamentul se potrivesc (0.3)',
      citat=(5, r'^\(0\.3\) Se va verifica ca nu au fost manipulate'),
      sursa='Curs 5, slide 17 (`clean()` pe mai multe câmpuri)',
      ancore=[A(F, r'nu primește mesaje de tipul')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.24', 'Vârsta în loc de data nașterii (0.1)',
      citat=(5, r'^\(0\.1\) in loc sa se salveze data nasterii'),
      sursa='',
      ancore=[A(V, r'ani, luni = varsta\(', r'mesaj\["varsta"\]')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.25', 'Mesajul în HTML (0.2)',
      citat=(5, r'^\(0\.2\)Mesajul se va transforma in format html'),
      sursa='',
      ancore=[A(V, r'^def mesaj_html', r'<p>\{escape\(rand\)\}</p>')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.26', 'Literă mare după . ? ! ... (0.1)',
      citat=(5, r'^\(0\.1\)literele din mesaj de după terminatori'),
      sursa='',
      ancore=[A(V, r'm\.group\(2\)\.upper\(\)')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact',
      peste_curs='re.sub cu o funcție lambda face litera mare după . ? !'),
    C('5.3.27', 'Câmpul urgent (0.1)',
      citat=(5, r'^\(0\.1\) pentru timpul de asteptare egal cu minimul'),
      sursa='',
      ancore=[A(V, r'urgent = date\["zile_asteptare"\] == tip\.zile_minime')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.28', 'Folderul Mesaje_nerezolvate (0.2)',
      citat=(5, r'^\(0\.2\) se va crea prin program un folder'),
      sursa='Python, modulul `os`',
      ancore=[A(V, r'^FOLDER_MESAJE'), A(V, r'^def creeaza_folder', r'try:', r'except FileExistsError'), A(V, r'^def folder_departament', r'for dep in Departament\.objects\.all\(\)')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.29', 'Fișierul JSON (0.1)',
      citat=(5, r'^\(0\.1\) Datele fiecarui mesaj primit'),
      sursa='Curs 5, slide-urile 38-41 (json)',
      ancore=[A(V, r'^def salveaza_mesaj', r'for camp, valoare in date\.items\(\)', r'if camp == "confirmare_email"', r'if camp\.startswith\("imagine"\)', r'json\.dump\(mesaj, f')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.30', 'Numele fișierului (0.1)',
      citat=(5, r'^\(0\.1\)Fișierul va avea numele de forma'),
      sursa='',
      ancore=[A(V, r'fisier = folder / f"mesaj_')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.31', 'IP-ul, data și ora (0.1)',
      citat=(5, r'^\(0\.1\) In  plus, in fisier se vor mai salva'),
      sursa='',
      ancore=[A(V, r'mesaj\["ip"\] = request\.ip', r'mesaj\["data_sosire"\]')],
      pagini=('contact',), link='/magazin/contact', drum='Meniu → Contact'),
    C('5.3.32', 'Ruta /mesaje (0.3)',
      citat=(5, r'^\(0\.3\) se va crea o ruta /mesaje'),
      sursa='',
      ancore=[A(U, r'path\("mesaje"'), A(V, r'^def mesaje'), A("t:mesaje.html", r'for cheie, valoare in m\.date\.items')],
      pagini=('mesaje',), link='/magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026', drum='bara de adrese: /magazin/mesaje?departament=...&an=...'),
    C('5.3.33', 'Marcaje vizuale (0.2)',
      citat=(5, r'^\(0\.2\) Se va marca vizual un mesaj urgent'),
      sursa='',
      ancore=[A("t:mesaje.html", r'class="mesaj-primit tip-'), A(CSS_NAV, r'^\.mesaj-primit\.urgent', r'^\.mesaj-primit\.tip-reclamatie')],
      pagini=('mesaje',), link='/magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026', drum='bara de adrese: /magazin/mesaje?departament=...&an=...'),
    C('5.4.1', 'ModelForm cu Meta.model = Produs',
      citat=(5, r'^Sa se creeze un formular de introducere a produselor'),
      sursa='Curs 5, slide-urile 23-25',
      ancore=[A(F, r'^class ProdusForm\(forms\.ModelForm\)', r'        model = Produs'), A(V, r'^def adauga_produs'), A(U, r'path\("produse/adauga"')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.2', 'Unele coloane, nu toate',
      citat=(5, r'^Formularul va afisa macar 2 inputuri'),
      sursa='Curs 5, slide 24',
      ancore=[A(F, r'^class ProdusForm', r'        fields = \[')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.3', 'Două câmpuri suplimentare care calculează o coloană',
      citat=(5, r'^Formularul va avea si doua inputuri aditionale'),
      sursa='Curs 5, slide 33 (câmpuri suplimentare)',
      ancore=[A(F, r'^class ProdusForm', r'    pret_achizitie = forms\.DecimalField', r'    adaos_procent = forms\.DecimalField'), A(V, r'produs\.pret = \(achizitie')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.4', 'Etichete proprii la minim 2 câmpuri',
      citat=(5, r'^Etichetele vor fi personalizate'),
      sursa='Curs 5, slide 32',
      ancore=[A(F, r'^class ProdusForm', r'        labels = \{')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.5', 'Minim 3 câmpuri cu validare proprie',
      citat=(5, r'^Formularul trebuie sa aiba minim 3 inputuri cu validare'),
      sursa='Curs 5, slide 31',
      ancore=[A(F, r'^class ProdusForm', r'def clean_cod_model', r'def clean_pret_achizitie', r'def clean_adaos_procent')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.6', 'Minim o validare pe tot formularul',
      citat=(5, r'^Formularul trebuie sa aiba minim o validare care implica'),
      sursa='Curs 5, slide 31',
      ancore=[A(F, r'^class ProdusForm', r'    def clean\(self\)', r'cel mult 600 mm')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.7', 'Două funcții externe prin validators, una refolosită',
      citat=(5, r'^Pentru minim un camp se va face validarea cu ajutorul a doua'),
      sursa='Curs 5, slide 22',
      ancore=[A(F, r'^class ProdusForm', r'validators=\[incepe_cu_litera_mare, fara_caractere_speciale\]', r'self\.fields\["cod_model"\]\.validators\.append'), A(VAL, r'^def incepe_cu_litera_mare'), A(VAL, r'^def fara_caractere_speciale')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.8', 'Toate mesajele de eroare proprii',
      citat=(5, r'^Mesajele de eroare pentru exceptiile aruncate'),
      sursa='Curs 5, slide 32',
      ancore=[A(F, r'^class ProdusForm', r'        error_messages = \{')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.9', 'Minim 2 câmpuri cu help_text',
      citat=(5, r'^Minim doua campuri vor avea help_text'),
      sursa='Curs 5, slide 32',
      ancore=[A(F, r'^class ProdusForm', r'help_text=\"Cât plătește', r'        help_texts = \{')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.10', 'Salvare cu commit=False',
      citat=(5, r'^Initial se va salva cu commit=False'),
      sursa='Curs 5, slide 29',
      ancore=[A(V, r'produs = form\.save\(commit=False\)', r'produs\.save\(\)')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('5.4.11', 'Documentația',
      citat=(5, r'^Documentație\. Veți preciza în documentație'),
      sursa='',
      ancore=[A('docs/capitol_lab5.md', r'^## Formularul de adăugare', r'^\*\*Coloana calculată', r'^\*\*Validarea pe tot formularul')],
      pagini=('adauga_produs',), link='/magazin/produse/adauga', drum='Meniu → Produse → Adaugă produs'),
    C('6.1.1', 'Diagrama finală păstrează entitățile vechi',
      citat=(6, r'^La diagrama anterioară a bazei de date'),
      sursa='',
      unde='`docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.1.2', 'Utilizator și Profil',
      citat=(6, r'^In primul rand veti avea o entitate pentru utilizator'),
      sursa='Curs 6, slide 35 (Profil 1:1) și 36 (AbstractUser)',
      unde='`docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.1.3', 'Comanda și produsele ei',
      citat=(6, r'^Veți avea o entitate pentru comanda'),
      sursa='Curs 3 (M:N; aici cu `through`)',
      unde='`docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.1.4', 'Angajat și Departament',
      citat=(6, r'^Veți crea și entitatea angajat'),
      sursa='',
      unde='`docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.1.5', 'Încă 3 entități',
      citat=(6, r'^Veti avea adaugate minim alte 3 entitati'),
      sursa='',
      unde='`docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.1.6', 'Capitolul „Utilizatori” din Doc',
      citat=(6, r'^În documentație veți face un capitol nou'),
      sursa='',
      unde='`docs/capitol_utilizatori.md`, de lipit în Doc', abatere='textul e scris; îl lipește studentul în Doc, cu imaginea',
      pagini=(), link='', drum='Google Doc, capitolul „Utilizatori”'),
    C('6.2.1', 'Backup-ul, primul pas',
      citat=(6, r'^Important! Se realizează înaintea celorlalte'),
      sursa='Curs 6, slide-urile 3-5',
      ancore=[A('backup.bat', r'^\(FOR %%t IN'), A('backup.bat', r'pg_dump --column-inserts')], unde='`date/backup.sql`',
      pagini=(), link='', drum='rulezi backup.bat, apoi deschizi date/backup.sql'),
    C('6.2.2', 'Modelele noi, resetarea bazei, migrările',
      citat=(6, r'^Sa se creeze modelele corespunzatoare diagramei'),
      sursa='Curs 6, slide-urile 6 și 36',
      ancore=[A(M, r'^class Utilizator\(AbstractUser\)'), A(M, r'^class Profil'), A(M, r'^class Angajat'), A(M, r'^class Comanda'), A(M, r'^class ProdusComanda'), A(M, r'^class Review'), A(M, r'^class IntrebareProdus'), A(M, r'^class Voucher'), A(S, r'^AUTH_USER_MODEL')],
      pagini=('admin:index',), link='/admin/', drum='Admin → secțiunea Magazin'),
    C('6.2.3', 'Formularul de înregistrare',
      citat=(6, r'^Veti crea un formular de inregistrare'),
      sursa='Curs 6, slide-urile 20-26',
      ancore=[A(F, r'^class InregistrareForm', r'    telefon = forms\.CharField', r'    data_nasterii = forms\.DateField', r'    strada = forms\.CharField', r'    cod_postal = ', r'def clean_email'), A(F, r'^def verifica_email_unic'), A(F, r'^def salveaza_profil', r'elif any\(date_profil\.values\(\)\)'), A(VAL, r'^def major'), A(V, r'^def inregistrare', r'salveaza_profil\(utilizator, form\.cleaned_data\)'), A(VAL, r'^def telefon_valid'), A(VAL, r'^def cod_postal_valid'), A(V, r'^def inregistrare')],
      pagini=('inregistrare',), link='/magazin/inregistrare', drum='Meniu → Cont → Înregistrare'),
    C('6.2.4', 'Login și logout',
      citat=(6, r'^Veți crea un formular de login'),
      sursa='Curs 6, slide-urile 14-16 (checkbox-ul „rămâneți logat” e chiar exemplul de la curs), 17-18 (login, logout) și 44 (durata sesiunii)',
      ancore=[A(F, r'^class LoginForm', r'ramane_logat = forms\.BooleanField'), A(V, r'^def login_view', r'set_expiry\(O_ZI if'), A(V, r'^def logout_view'), A("t:baza.html", r'if user\.is_authenticated', r'url .logout.')],
      pagini=('login', 'logout'), link='/magazin/login', drum='Meniu → Cont → Login'),
    C('6.2.5', 'Profilul, din sesiune; schimbarea parolei și a datelor',
      citat=(6, r'^La login cu succes utilizatorul va fi redirectionat'),
      sursa='Curs 6, slide-urile 27-31 (parola) și 42-43 (`request.session`)',
      ancore=[A(V, r'^def salveaza_profil_in_sesiune', r'request\.session\["profil"\] ='), A(V, r'^def profil'), A(V, r'^def schimba_parola', r'update_session_auth_hash\('), A(V, r'^def editeaza_profil', r'salveaza_profil\(utilizator, form\.cleaned_data\)'), A(F, r'^class EditareDateForm', r'def __init__', r'def clean_email'), A("t:profil.html", r'date\.cont\.items')],
      pagini=('profil', 'schimba_parola', 'editeaza_profil'), link='/magazin/profil', drum='după login: Profil → Schimbă parola / Editează datele'),

    # ======================================================== Laboratorul 7, Task 1

    # ======================================================== Laboratorul 7, Task 2

    # ======================================================== Laboratorul 7, Task 3

    # ======================================================== Laboratorul 7, Task 4

    # ======================================================== Laboratorul 8, Task 1

    # ======================================================== Laboratorul 8, Task 2

    # ======================================================== Laboratorul 8, Task 3

    # ======================================================== Laboratorul 8, Task 4
]


def unde(cerinta):
    """Pentru fiecare ancoră: (fișierul, lista de (linie, text)). Ridică EroareAncora la prima problemă."""
    return [(a.fisier, a.linii()) for a in cerinta.ancore]


def verifica_tot():
    """Rezolvă toate ancorele; întoarce lista erorilor (goală dacă totul e în regulă)."""
    erori, vazute = [], set()
    for c in CERINTE + AJUTOARE_STUDIU:
        if c.id in vazute:
            erori.append(f"{c.id}: id repetat")
        vazute.add(c.id)
        if not c.ancore and not c.unde:
            erori.append(f"{c.id}: nici ancore, nici „unde”")
        for a in c.ancore:
            try:
                a.linii()
            except EroareAncora as e:
                erori.append(f"{c.id}: {e}")
    return erori


def cerinte_pe_pagina(nume):
    """Cerințele care se văd pe pagina cu numele de rută dat (de exemplu "produse" sau "admin:index")."""
    return [c for c in CERINTE if nume in c.pagini]
