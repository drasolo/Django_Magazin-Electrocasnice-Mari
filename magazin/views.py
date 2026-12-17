import json
import logging
import re
import smtplib
from datetime import timedelta
from email.mime.image import MIMEImage
from decimal import Decimal
from pathlib import Path
from urllib.parse import urlencode, urlsplit

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout, update_session_auth_hash, user_logged_out
from django.contrib.auth.models import Permission
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.core.mail import EmailMultiAlternatives, send_mass_mail
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.dispatch import receiver
from django.db import models
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import get_random_string
from django.utils.html import escape

from .forms import (
    ContactForm,
    EditareDateForm,
    FiltruProduseForm,
    InregistrareForm,
    LoginForm,
    OfertaForm,
    ProdusForm,
    salveaza_profil,
)
from .models import Categorie, Departament, Oferta, Produs, TipMesaj, Utilizator, Vizualizare
from .securitate import (
    deblocheaza,
    login_esuat,
    login_reusit,
    normalizeaza_username,
    sterge_incercari_vechi,
    trimite_mail_admini,
    trimite_mail_deblocare,
    verifica_suspendarea,
)
from .validatori import genereaza_cod_cerere, varsta

# Loggerul aplicației, configurat în LOGGING din settings.py (Cursul 7, slide-ul 35)
logger = logging.getLogger("magazin")


# ---- Laboratorul 1: accesările și paginile principale ----


ZILE = ["Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"]
LUNI = [
    "Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie",
    "Iulie", "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie",
]

# Formatele sunt cele din strftime. %A și %B (ziua și luna) le traducem noi,
# iar %-d e ziua din lună fără 0 în față (2, nu 02).
FORMAT_DATA = "%A, %-d %B %Y"  # Joi, 2 Octombrie 2025
FORMAT_ORA = "%H:%M:%S"
FORMAT_DATA_ORA = FORMAT_DATA + ", ora " + FORMAT_ORA


def formateaza_data(moment, format=FORMAT_DATA):
    """Ca moment.strftime(format), dar cu zilele și lunile în română.

    E o funcție separată ca să o refolosim (în Accesare și oriunde mai e
    nevoie), fără să avem aceeași bucată de cod în două locuri.
    """
    # Pe Windows, strftime dă eroare la litere ca ț sau ă. De aceea strftime
    # primește doar semnele {zi} și {luna}, iar numele românești le punem după.
    format = format.replace("%A", "{zi}").replace("%B", "{luna}").replace("%-d", str(moment.day))
    text = moment.strftime(format)
    return text.replace("{zi}", ZILE[moment.weekday()]).replace("{luna}", LUNI[moment.month - 1])  # BP /magazin/info: text='{zi}, <ziua> {luna} <an>, ora ...'; consolă: ZILE[moment.weekday()] → ziua


class Accesare:
    """O cerere către o pagină a aplicației. Middleware-ul creează câte una la fiecare cerere."""

    contor = 1  # id-ul următoarei accesări; e comun pentru toată clasa

    def __init__(self, ip_client, url, parametri={}):
        self.id = Accesare.contor  # BP orice pagină /magazin/ (din middleware): ip_client='127.0.0.1', parametri=dict din request.GET
        Accesare.contor += 1
        self.ip_client = ip_client
        self.url = url  # fără query string: http://127.0.0.1:8000/magazin/info
        # Implicit dicționar vid, cum cere fișa. Dicționarul din antet se creează o singură dată și e comun
        # tuturor apelurilor fără parametri; nu e o problemă, pentru că nu îl modificăm niciodată.
        # Valorile sunt liste, ca în request.GET.lists(): {"iduri": ["2,3", "5"]}
        self.parametri = parametri
        self.data = timezone.localtime()  # momentul creării, în ora României

    def lista_parametri(self):
        """Lista de tupluri (nume, valoare); valoarea e None dacă parametrul n-a primit nimic (?a)."""
        rezultat = []
        for nume, valori in self.parametri.items():
            valori = [v for v in valori if v != ""]
            if not valori:
                rezultat.append((nume, None))
            elif len(valori) == 1:
                rezultat.append((nume, valori[0]))
            else:
                rezultat.append((nume, valori))
        return rezultat

    def string_url(self):
        """Tot url-ul, împreună cu query string-ul."""
        if not self.parametri:
            return self.url
        # doseq=True scrie fiecare valoare din listă separat: iduri=2,3&iduri=5
        return self.url + "?" + urlencode(self.parametri, doseq=True, safe=",")

    def pagina(self):
        """Doar pagina din aplicație, fără domeniu și parametri: "/" sau "/info"."""
        cale = urlsplit(self.url).path  # /magazin/info
        radacina = reverse("index")  # /magazin/
        return "/" + cale.removeprefix(radacina)

    def calculeaza_data(self, format=FORMAT_DATA, ce=""):
        """Data accesării, ca text în română.

        ce="zi" dă doar data, ce="timp" doar ora, iar altfel se folosește format.
        """
        if ce == "zi":  # BP /magazin/info?data=zi: întâi din print-ul din middleware (ce=''), apoi din view: ce='zi' → FORMAT_DATA
            format = FORMAT_DATA
        elif ce == "timp":
            format = FORMAT_ORA
        return formateaza_data(self.data, format)

    def __str__(self):
        # Câmpul poartă numele metodei, iar valoarea e ce returnează metoda
        campuri = [
            ("id", self.id),
            ("ip_client", self.ip_client),
            ("string_url", self.string_url()),
            ("pagina", self.pagina()),
            ("calculeaza_data", self.calculeaza_data(FORMAT_DATA_ORA)),
            ("lista_parametri", self.lista_parametri()),
        ]
        return "\n".join(f"{camp}: {valoare}" for camp, valoare in campuri)


# Toate accesările de la pornirea serverului. Stau în memorie, deci se pierd la repornire.
accesari = []


def acasa(request):
    """Lab 1: http://127.0.0.1:8000/ (ruta din electrocasnice/urls.py) duce la pagina principală a magazinului."""
    return redirect("index")


def index(request):
    """Lab 1: pagina principală, cu descrierea magazinului."""
    return render(request, "magazin/index.html")  # BP /magazin/: request.method='GET', request.path='/magazin/'; request.user=AnonymousUser dacă nu ești logat


def info(request):
    """Lab 1: /info, data și ora serverului (?data=zi sau ?data=timp); de la Lab 8, doar pentru Administratori_site."""
    if not e_administrator_site(request.user):  # BP /magazin/info: consolă: e_administrator_site(request.user); False (anonim sau fără grup) → pagina 403
        return pagina_403(request, titlu="Eroare acces pagină",
                          mesaj_personalizat="Doar administratorii site-ului pot vedea informațiile despre server.")
    # /info?data=zi arată doar data, /info?data=timp doar ora, altfel amândouă
    ce = request.GET.get("data", "")  # BP /magazin/info?data=zi (logat în Administratori_site): request.GET=<QueryDict: {'data': ['zi']}>; F10 → ce='zi'
    return render(request, "magazin/info.html", {  # BP /magazin/info?data=zi: ce='zi'; consolă: request.accesare.pagina() → '/info'
        "data_ora": request.accesare.calculeaza_data(FORMAT_DATA_ORA, ce),
    })


# ---- Laboratorul 2, Task 1: /log, /accesare, /despre, /istoric ----


# Proprietățile pe care le poate cere parametrul tabel din /log
PROPRIETATI = ["id", "ip_client", "url", "parametri", "data"]


def valoare_proprietate(accesare, proprietate):
    if proprietate == "data":
        return accesare.calculeaza_data(FORMAT_DATA_ORA)
    return getattr(accesare, proprietate)


def citeste_iduri(request, erori):
    """?iduri=2,3&iduri=5 -> [2, 3, 5]. Parametrul poate apărea de mai multe ori (getlist),
    iar fiecare valoare are id-uri separate prin virgulă. Bucățile care nu sunt numere ajung în erori."""
    iduri = []
    for valoare in request.GET.getlist("iduri"):
        for bucata in valoare.split(","):  # BP /magazin/log?iduri=2,3&iduri=5 (admin site): valoare='2,3', apoi '5'; la final iduri=[2, 3, 5]
            bucata = bucata.strip()
            if bucata.isdigit():
                iduri.append(int(bucata))
            elif bucata:
                erori.append(f'Id-ul "{bucata}" nu este un număr.')
    return iduri


def pagini_site():
    """Toate paginile aplicației, din urls.py: "/", "/info", "/log" etc. Rutele cu parametri
    (/produse/<id>, /accesare<id>) nu sunt pagini fixe, deci nu intră aici."""
    from .urls import urlpatterns  # import în funcție: urls.py importă views.py

    return ["/" + str(ruta.pattern) for ruta in urlpatterns if "<" not in str(ruta.pattern) and "^" not in str(ruta.pattern)]


def log(request):
    """Lab 2, Task 1: /log, accesările (parametrii ultimele, accesari, iduri, dubluri, tabel); de la Lab 8, doar pentru Administratori_site."""
    if not e_administrator_site(request.user):
        return pagina_403(request, titlu="Eroare acces pagină",
                          mesaj_personalizat="Doar administratorii site-ului pot vedea accesările din /log.")
    erori = []
    selectie = accesari

    # ?iduri=2,3&iduri=5 alege accesările după id, în ordinea cerută.
    # Un id repetat apare o singură dată, doar dacă nu avem dubluri=true.
    iduri_cerute = citeste_iduri(request, erori)  # BP /magazin/log?iduri=2,abc (admin site): F10 → iduri_cerute=[2], erori=['Id-ul "abc" nu este un număr.']
    if iduri_cerute:
        dubluri = request.GET.get("dubluri", "false") == "true"
        dupa_id = {a.id: a for a in accesari}
        selectie = []
        vazute = set()
        for id_cerut in iduri_cerute:
            if id_cerut in vazute and not dubluri:
                continue
            vazute.add(id_cerut)
            if id_cerut in dupa_id:
                selectie.append(dupa_id[id_cerut])
            else:
                erori.append(f"Nu există accesarea cu id-ul {id_cerut}.")

    # ?ultimele=n păstrează ultimele n accesări
    eroare_ultimele = None
    ultimele = request.GET.get("ultimele")
    if ultimele is not None:
        if not ultimele.isdigit():
            erori.append("Parametrul ultimele trebuie să fie un număr întreg.")
        elif int(ultimele) > len(selectie):
            # se afișează toate, iar mesajul apare la final
            eroare_ultimele = (
                f"Exista doar {len(selectie)} accesari fata de {ultimele} accesari cerute"
            )
        else:
            n = int(ultimele)
            selectie = selectie[len(selectie) - n:]

    # ?tabel=tot sau ?tabel=id,url afișează un tabel în loc de listă
    coloane = []
    tabel = request.GET.get("tabel")
    if tabel == "tot":
        coloane = PROPRIETATI
    elif tabel:
        for coloana in tabel.split(","):
            coloana = coloana.strip()
            if coloana in PROPRIETATI:
                coloane.append(coloana)
            else:
                erori.append(f'Accesările nu au proprietatea "{coloana}".')
    randuri = [[valoare_proprietate(a, c) for c in coloane] for a in selectie]  # BP /magazin/log?tabel=id,url: coloane=['id', 'url']; F10 → randuri=[[1, 'http://127.0.0.1:8000/...'], ...]

    # Câte accesări are fiecare pagină. Pornim de la toate paginile site-ului cu 0, ca pagina cea mai
    # puțin accesată să poată fi și una pe care n-a intrat nimeni (fișa: dintre toate paginile).
    numar = {pagina: 0 for pagina in pagini_site()}
    for a in accesari:
        numar[a.pagina()] = numar.get(a.pagina(), 0) + 1

    return render(request, "magazin/log.html", {
        "selectie": selectie,
        "coloane": coloane,
        "randuri": randuri,
        "erori": erori,
        "eroare_ultimele": eroare_ultimele,
        # ?accesari=nr arată numărul de accesări, ?accesari=detalii data și ora fiecăreia
        "afiseaza_numar": request.GET.get("accesari") == "nr",
        "afiseaza_detalii": request.GET.get("accesari") == "detalii",
        "toate": accesari,
        "nume_parametri": list(request.GET.keys()),
        "cea_mai_accesata": max(numar, key=numar.get),
        "cea_mai_putin_accesata": min(numar, key=numar.get),
    })


def accesare(request, id):
    """Lab 2, Task 1: /accesare<id>, toate informațiile unei accesări; de la Lab 8, doar pentru Administratori_site."""
    if not e_administrator_site(request.user):
        return pagina_403(request, titlu="Eroare acces pagină",
                          mesaj_personalizat="Doar administratorii site-ului pot vedea detaliile accesărilor.")
    # Ruta e definită cu re_path: /accesare5 ajunge aici cu id="5"
    for a in accesari:
        if a.id == int(id):  # BP /magazin/accesare1 (admin site): id='1' e text (re_path), de aceea int(id); a=câte o Accesare
            return render(request, "magazin/accesare.html", {"a": a})
    raise Http404(f"Nu există accesarea cu id-ul {id}.")


def despre(request):
    """Lab 2, Task 1: pagina /despre."""
    return render(request, "magazin/despre.html")


def istoric(request):
    """Lab 2, Task 1: pagina /istoric."""
    return render(request, "magazin/istoric.html")


# ---- Laboratorul 2, Task 2: paginile din meniu încă în lucru ----


def in_lucru(request, titlu):
    """Lab 2, Task 2: paginile din meniu care nu sunt încă implementate."""
    return render(request, "magazin/in_lucru.html", {"titlu": titlu})


def servicii(request):
    """Lab 2, Task 2: /servicii, pagină „în lucru”."""
    return in_lucru(request, "Servicii")


def cos_virtual(request):
    """Lab 2, Task 2: /cos_virtual, pagină „în lucru”."""
    return in_lucru(request, "Coș de cumpărături")


# ---- Laboratorul 4, Task 3: produse și categorii ----


# Coloanele după care se pot sorta produsele: valoarea din URL -> (eticheta, câmpul din model)
COLOANE_SORTARE = {
    "data": ("data adăugării", "data_adaugare"),
    "pret": ("preț", "pret"),
    "nume": ("nume", "nume"),
    "stoc": ("stoc", "stoc"),
}


def eroare(request, mesaj):
    """Lab 4, Task 3: pagina de eroare pentru un produs sau o categorie care nu există (cod 404)."""
    # WARNING: un link stricat sau o adresă scrisă greșit; pagina merge, dar cineva a cerut ceva ce nu există
    logger.warning(f"Pagină inexistentă: {request.path} ({mesaj})")  # BP /magazin/produse/99999: request.path='/magazin/produse/99999', mesaj='Nu există produsul cu id-ul 99999.'
    return render(request, "magazin/eroare.html", {"mesaj": mesaj}, status=404)


def lista_produse(request, produse, categorie=None):
    """Lab 4, Task 3: filtrarea (și după taguri), sortarea și paginarea produselor.

    O folosesc și pagina cu toate produsele, și paginile categoriilor: fiecare îi dă
    produsele ei, iar template-ul e același (produse.html). Așa nu scriem codul de două ori.
    """
    # Formularul de filtrare (laboratorul 5): e legat de request.GET doar dacă a fost trimis.
    # Un link de tag de la laboratorul 4 (?tag=NoFrost) e tot o trimitere a lui: tag e un câmp al formularului.
    trimis = any(camp in request.GET for camp in FiltruProduseForm.base_fields)  # BP /magazin/produse?nume=frig: request.GET=<QueryDict: {'nume': ['frig']}>; F10 → trimis=True
    form = FiltruProduseForm(request.GET if trimis else None, categorie=categorie,
                             initial={"pe_pagina": settings.PROD_PER_PAG, "coloane": COLOANE_IMPLICIT})
    pe_pagina, coloane = settings.PROD_PER_PAG, COLOANE_IMPLICIT
    if "resetat" in request.GET:
        messages.info(request, "Filtrele au fost resetate: se văd toate produsele.")
    taguri_active = []
    if trimis:
        # Pe pagina unei categorii, câmpul categorie e ascuns și readonly. Dacă a ajuns altă valoare, cineva a
        # modificat-o (de exemplu din Developer Tools): nu o folosim. Un link de tag nu trimite câmpul deloc.
        if categorie is not None and "categorie" in request.GET and request.GET["categorie"] != str(categorie.id):
            messages.error(request, f"Categoria din filtru a fost modificată. Se afișează în continuare doar {categorie.nume}.")
        if form.is_valid():
            produse = filtreaza(produse, form.cleaned_data, categorie)  # BP /magazin/produse?nume=frig: form.cleaned_data: dict cu toate filtrele, nume='frig', restul goale
            taguri_active = form.cleaned_data["tag"]  # apar deasupra listei, fiecare cu „x”
            # ChoiceField dă text ("12"); un câmp gol înseamnă valoarea implicită
            if form.cleaned_data["pe_pagina"]:
                pe_pagina = int(form.cleaned_data["pe_pagina"])
            if form.cleaned_data["coloane"]:
                coloane = int(form.cleaned_data["coloane"])
            anterior = form.cleaned_data["pe_pagina_anterior"]
            if anterior and anterior != pe_pagina:
                messages.warning(request, "Ați schimbat numărul de produse pe pagină: e posibil să fi sărit peste unele "
                                          "produse sau să le vedeți din nou pe cele deja vizualizate.")
            messages.debug(request, f"Filtrele au lăsat {produse.count()} produse.")
            # DEBUG: ce filtre au venit și câte produse au rămas, ca să urmărim filtrarea la depanare
            logger.debug(f"Filtrare pe {request.path}: {dict(request.GET.lists())} -> {produse.count()} produse")
        else:
            messages.error(request, "Filtrele au erori, așa că se văd toate produsele. Corectați câmpurile marcate.")

    # ?coloana=pret&sort=a sortează după o singură coloană: a crescător, d descrescător.
    # Fără parametri, primele sunt cele mai noi produse.
    eroare_sortare = None
    coloana = request.GET.get("coloana", "data")
    if coloana not in COLOANE_SORTARE:
        eroare_sortare = f'Nu se poate sorta după "{coloana}", așa că produsele sunt sortate după data adăugării.'
        coloana = "data"
    sens = request.GET.get("sort", "d" if coloana == "data" else "a")
    if sens not in ("a", "d"):
        sens = "a"
    camp = COLOANE_SORTARE[coloana][1]
    # id-ul departajează produsele cu aceeași valoare, ca un produs să nu apară pe două pagini
    produse = produse.order_by(camp if sens == "a" else "-" + camp, "id")  # BP /magazin/produse?coloana=pret&sort=d: camp='pret', sens='d' → order_by('-pret', 'id')

    # Paginarea se face pe produsele deja filtrate și sortate
    paginator = Paginator(produse.select_related("categorie", "brand"), pe_pagina)
    # Ca pe Cursul 4, slide-ul 29: page() aruncă excepții pentru un număr greșit de pagină.
    # ?pagina=abc (sau fără pagina) dă prima pagină, ?pagina=999 dă ultima.
    try:
        pagina = paginator.page(request.GET.get("pagina"))  # BP /magazin/produse?pagina=abc: PageNotAnInteger → pagina 1; consolă: paginator.count, paginator.num_pages
    except PageNotAnInteger:
        pagina = paginator.page(1)
    except EmptyPage:
        pagina = paginator.page(paginator.num_pages)

    return render(request, "magazin/produse.html", {
        "categorie": categorie,
        "pagina": pagina,
        "taguri_active": taguri_active,
        "coloana": coloana,
        "sens": sens,
        "coloane_sortare": [(cheie, eticheta) for cheie, (eticheta, _) in COLOANE_SORTARE.items()],
        "eroare_sortare": eroare_sortare,
        "form": form,
        "pe_pagina": pe_pagina,
        "coloane": coloane,
        "filtrat": trimis and form.is_valid(),
    })


def produse(request):
    """Lab 4, Task 3: /produse, toate produsele, cu filtrare, sortare și paginare."""
    return lista_produse(request, Produs.objects.all())


def categorie(request, nume):
    """Lab 4, Task 3: /categorii/<nume>, produsele unei categorii, în același template ca /produse."""
    try:
        cat = Categorie.objects.get(nume=nume)  # BP /magazin/categorii/Frigidere: nume='Frigidere' (din <str:nume>); F10 → cat sau Categorie.DoesNotExist
    except Categorie.DoesNotExist:
        return eroare(request, f'Nu există categoria "{nume}".')
    # Doar produsele categoriei, deci și totalurile din paginare sunt ale categoriei
    return lista_produse(request, cat.produse.all(), cat)


def produs(request, id):
    """Lab 4, Task 3: /produse/<id>, pagina unui produs; de la Lab 7, salvează și vizualizarea."""
    try:
        prod = Produs.objects.select_related("categorie", "brand").get(id=id)  # BP /magazin/produse/1: id=1 (int, din <int:id>); F10 → prod, cu categorie și brand din același JOIN
    except Produs.DoesNotExist:
        return eroare(request, f"Nu există produsul cu id-ul {id}.")

    # Laboratorul 7, Task 2: o vizualizare se salvează doar aici, pe pagina proprie a produsului,
    # și doar pentru un utilizator logat (altfel n-avem cui s-o atribuim)
    if request.user.is_authenticated:
        # Fișa cere „ultimele N produse vizualizate”: un produs deschis din nou nu ocupă un loc în plus.
        # Rândul lui mai vechi se șterge, iar cel nou îl pune la sfârșit, ca cea mai recentă vizualizare.
        Vizualizare.objects.filter(utilizator=request.user, produs=prod).delete()
        Vizualizare.objects.create(utilizator=request.user, produs=prod)
        # se păstrează doar ultimele N; dacă s-au depășit, se șterge cea mai veche
        vizualizari = Vizualizare.objects.filter(utilizator=request.user).order_by("data", "id")
        if vizualizari.count() > settings.N_VIZUALIZARI:
            vizualizari.first().delete()

    # K produse alese aleator din aceeași categorie. order_by("?") amestecă rândurile în SQL.
    similare = (  # BP /magazin/produse/1: F10 → similare: QuerySet, cel mult 3 produse aleatoare din prod.categorie, fără prod
        Produs.objects.filter(categorie=prod.categorie)
        .exclude(id=prod.id)
        .order_by("?")[:settings.K_PRODUSE_SIMILARE]
    )
    azi = timezone.localdate()
    return render(request, "magazin/produs.html", {
        "produs": prod,
        "similare": similare,
        "promotii_active": prod.promotii.filter(data_inceput__lte=azi, data_sfarsit__gte=azi),
    })


# ---- Laboratorul 5, Task 2: filtrarea produselor ----


# Pe câte coloane se afișează produsele, dacă formularul nu spune altceva
COLOANE_IMPLICIT = 3


def filtreaza(produse, f, categorie):
    """Lab 5, Task 2: aplică filtrele completate din formular, câte un filter() pentru fiecare câmp."""
    if categorie is None and f["categorie"]:
        produse = produse.filter(categorie=f["categorie"])
    if f["nume"]:
        produse = produse.filter(nume__icontains=f["nume"])
    if f["cod_model"]:
        produse = produse.filter(cod_model__icontains=f["cod_model"])
    if f["pret_min"] is not None:
        produse = produse.filter(pret__gte=f["pret_min"])
    if f["pret_max"] is not None:
        produse = produse.filter(pret__lte=f["pret_max"])
    if f["brand"]:
        produse = produse.filter(brand=f["brand"])  # filtrul pe cheia străină
    if f["clasa_energetica"]:
        produse = produse.filter(clasa_energetica=f["clasa_energetica"])
    if f["culoare"]:
        produse = produse.filter(culoare=f["culoare"])
    if f["incorporabil"]:
        produse = produse.filter(incorporabil=f["incorporabil"] == "da")
    if f["capacitate_min"] is not None:
        produse = produse.filter(capacitate__gte=f["capacitate_min"])
    if f["garantie_min"] is not None:
        produse = produse.filter(garantie_luni__gte=f["garantie_min"])
    if f["stoc_min"] is not None:
        produse = produse.filter(stoc__gte=f["stoc_min"])
    if f["latime_max"] is not None:
        produse = produse.filter(latime__lte=f["latime_max"])
    if f["inaltime_max"] is not None:
        produse = produse.filter(inaltime__lte=f["inaltime_max"])
    if f["adancime_max"] is not None:
        produse = produse.filter(adancime__lte=f["adancime_max"])
    if f["serviciu"]:
        produse = produse.filter(servicii=f["serviciu"])  # filtrul pe relația many-to-many
    if f["tag"]:
        # ?tag=NoFrost&tag=WiFi: rămân produsele care au toate tagurile alese (laboratorul 4).
        # __contains pe un ArrayField: vectorul produsului conține toate valorile din listă
        produse = produse.filter(taguri__contains=f["tag"])
    if f["imagine"] == "da":
        produse = produse.exclude(imagine__isnull=True).exclude(imagine="")
    elif f["imagine"] == "nu":
        produse = produse.filter(models.Q(imagine__isnull=True) | models.Q(imagine=""))
    if f["adaugat_dupa"]:
        produse = produse.filter(data_adaugare__date__gte=f["adaugat_dupa"])
    return produse  # BP /magazin/produse?nume=frig: consolă: str(produse.query) → SQL-ul, cu un WHERE pentru fiecare filtru


# ---- Laboratorul 5, Task 3: pagina de contact și /mesaje ----


# Folderul cu mesajele primite, în folderul aplicației, cu câte un subfolder pentru fiecare departament
FOLDER_MESAJE = Path(__file__).resolve().parent / "Mesaje_nerezolvate"


def creeaza_folder(folder):
    """Creează folderul dacă nu există. mkdir dă FileExistsError pentru un folder existent, iar blocul try îl prinde."""
    try:
        folder.mkdir()
    except FileExistsError:
        pass


def folder_departament(departament):
    """Folderul Mesaje_nerezolvate are câte un subfolder pentru fiecare departament din baza de date (fișa).
    De fiecare dată când e nevoie de el, verificăm cu try că există toate și le creăm pe cele care lipsesc."""
    creeaza_folder(FOLDER_MESAJE)
    for dep in Departament.objects.all():
        creeaza_folder(FOLDER_MESAJE / dep.nume)
    return FOLDER_MESAJE / departament.nume


def mesaj_html(text):
    """Mesajul ca HTML: fiecare rând nenul devine un paragraf <p>, spațiile multiple devin unul singur,
    iar după . ? ! sau ... prima literă devine mare. Textul e escapat, ca HTML-ul scris de utilizator
    să rămână text."""
    text = re.sub(r"([.?!]+\s*)([a-zăâîșț])", lambda m: m.group(1) + m.group(2).upper(), text)
    randuri = [re.sub(r" {2,}", " ", rand.strip()) for rand in text.splitlines()]
    return "".join(f"<p>{escape(rand)}</p>" for rand in randuri if rand)


def salveaza_mesaj(request, date):
    """Preprocesarea și salvarea unui mesaj valid într-un fișier JSON. Întoarce calea fișierului."""
    tip, departament = date["tip_mesaj"], date["departament"]
    ani, luni = varsta(date["data_nasterii"])  # aceeași funcție ca la verificarea majoratului
    urgent = date["zile_asteptare"] == tip.zile_minime
    acum = timezone.localtime()
    secunde = int(acum.timestamp())  # secunde de la 1 ianuarie 1970
    folder = folder_departament(departament)

    # Toate câmpurile formularului devin proprietăți în JSON, cu numele lor, fără confirmarea e-mailului.
    # În locul datei nașterii se salvează vârsta (fișa), sub cheia „varsta”.
    mesaj = {}
    for camp, valoare in date.items():
        if camp == "confirmare_email":
            continue
        if camp == "data_nasterii":
            mesaj["varsta"] = f"{ani} {'an' if ani == 1 else 'ani'} și {luni} {'lună' if luni == 1 else 'luni'}"
            continue
        if camp.startswith("imagine"):
            # imaginea se salvează lângă fișierul JSON, iar în JSON intră numele fișierului (null dacă lipsește)
            mesaj[camp] = None
            if valoare:
                mesaj[camp] = f"mesaj_{secunde}_{camp}{Path(valoare.name).suffix.lower()}"
                with open(folder / mesaj[camp], "wb") as f:
                    for bucata in valoare.chunks():
                        f.write(bucata)
            continue
        mesaj[camp] = str(valoare) if isinstance(valoare, (TipMesaj, Departament)) else valoare
    mesaj["mesaj"] = mesaj_html(date["mesaj"])
    mesaj["urgent"] = urgent
    # date despre expeditor
    mesaj["ip"] = request.ip
    mesaj["data_sosire"] = acum.strftime("%Y-%m-%d")
    mesaj["ora_sosire"] = acum.strftime("%H:%M:%S")

    fisier = folder / f"mesaj_{secunde}{'_urgent' if urgent else ''}.json"  # BP POST /magazin/contact valid: mesaj=dict-ul pentru JSON, mesaj['ip']='127.0.0.1', urgent=True/False
    with open(fisier, "w", encoding="utf-8") as f:
        json.dump(mesaj, f, ensure_ascii=False, indent=4)
    return fisier


def contact(request):
    """Lab 5, Task 3: pagina de contact; mesajul valid se salvează ca JSON în folderul departamentului."""
    if request.method == "POST":
        # request.FILES aduce imaginile încărcate
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():  # BP POST /magazin/contact: consolă: form.is_valid(), form.errors → dict câmp: listă de mesaje
            try:
                fisier = salveaza_mesaj(request, form.cleaned_data)
            except OSError as e:
                # CRITICAL: mesajul clientului nu s-a putut scrie pe disc, deci s-ar pierde; trebuie intervenit imediat
                logger.critical(f"Mesajul de contact de la {form.cleaned_data['email']} nu s-a putut salva: {e}")
                # Laboratorul 7, Task 3: zona din try/except trimite eroarea administratorilor (motivul e în Doc)
                trimite_mail_admini(
                    "Un mesaj de contact nu s-a putut salva",
                    f"Mesajul trimis de {form.cleaned_data['email']} (subiect: {form.cleaned_data['subiect']}, "
                    f"departament: {form.cleaned_data['departament']}) nu a fost salvat în Mesaje_nerezolvate.",
                    eroare=f"{type(e).__name__}: {e}",
                )
                messages.error(request, "Mesajul nu a putut fi salvat. Încercați din nou mai târziu.")
            else:
                messages.success(request, "Mesajul a fost trimis. Vă răspundem în curând.")
                messages.debug(request, f"Mesajul a fost salvat în {fisier.parent.name}/{fisier.name}.")
                return redirect("contact")
        else:
            messages.error(request, "Mesajul nu a fost trimis: corectați câmpurile marcate.")
    else:
        form = ContactForm(initial={"cod_cerere": genereaza_cod_cerere()})  # BP GET /magazin/contact: F10 → form.initial={'cod_cerere': 'EM' + 8 cifre}, cod nou la fiecare deschidere

    # Ce departamente primește fiecare tip de mesaj, pentru lista de departamente care se schimbă în pagină
    departamente_pe_tip = {
        str(tip.id): [d.id for d in tip.departamente.all()]
        for tip in TipMesaj.objects.prefetch_related("departamente")
    }
    return render(request, "magazin/contact.html", {"form": form, "departamente_pe_tip": departamente_pe_tip})


def mesaje(request):
    """Lab 5, Task 3: /mesaje?departament=Service&an=2026&luna=11&zi=26: mesajele unui departament dintr-o perioadă.
    Se poate da doar anul, anul și luna, sau anul, luna și ziua."""
    # Mesajele au date personale (e-mail, IP), deci le văd doar administratorii site-ului, ca /log și /info
    if not e_administrator_site(request.user):
        return pagina_403(request, titlu="Eroare acces pagină",
                          mesaj_personalizat="Doar administratorii site-ului pot citi mesajele de contact.")
    departamente = Departament.objects.all()
    nume_dep = request.GET.get("departament")
    an, luna, zi = (request.GET.get(p, "") for p in ("an", "luna", "zi"))
    erori, lista = [], []

    if nume_dep:
        departament = departamente.filter(nume=nume_dep).first()  # BP /magazin/mesaje?departament=Service&an=2026 (admin site): nume_dep='Service', an='2026', luna=''
        if departament is None:
            erori.append(f'Nu există departamentul "{nume_dep}".')
        elif (luna and not an) or (zi and not luna):
            erori.append("Data se dă ca an, an și lună, sau an, lună și zi.")
        elif not all(p.isdigit() for p in (an, luna, zi) if p):
            erori.append("Anul, luna și ziua trebuie să fie numere.")
        else:
            # data_sosire e AAAA-LL-ZZ, deci perioada cerută e un început al ei: 2026, 2026-11 sau 2026-11-05
            prefix = an
            if luna:
                prefix += "-" + luna.zfill(2)
            if zi:
                prefix += "-" + zi.zfill(2)
            try:
                fisiere = sorted(folder_departament(departament).glob("mesaj_*.json"), reverse=True)
            except OSError as e:
                # CRITICAL: folderul cu mesajele departamentului nu poate fi citit sau creat; nimeni nu le mai vede
                logger.critical(f"Folderul mesajelor pentru {departament} nu poate fi folosit: {e}")
                erori.append("Mesajele nu pot fi citite acum.")
                fisiere = []
            for fisier in fisiere:
                try:
                    with open(fisier, encoding="utf-8") as f:
                        date_mesaj = json.load(f)
                except json.JSONDecodeError as e:
                    # ERROR: un fișier de mesaj stricat; îl sărim, dar trebuie reparat, altfel mesajul nu apare
                    logger.error(f"Fișierul {fisier.name} din {departament} nu e un JSON valid: {e}")
                    continue
                if date_mesaj.get("data_sosire", "").startswith(prefix):
                    lista.append({"fisier": fisier.name, "date": date_mesaj})

    return render(request, "magazin/mesaje.html", {
        "departamente": departamente,
        "nume_dep": nume_dep,
        "an": an,
        "luna": luna,
        "zi": zi,
        "erori": erori,
        "lista": lista,
    })


# ---- Laboratorul 5, Task 4: adăugarea unui produs cu ModelForm ----


def adauga_produs(request):
    """Lab 5, Task 4: adăugarea unui produs cu ProdusForm (ModelForm); de la Lab 8, doar cu dreptul add_produs."""
    # Laboratorul 8, Task 2: doar cine are dreptul de a adăuga produse (Cursul 8, slide-ul 10)
    if not request.user.has_perm("magazin.add_produs"):  # BP /magazin/produse/adauga: consolă: request.user.has_perm("magazin.add_produs"); False → pagina 403
        return pagina_403(request, titlu="Eroare adaugare produse", mesaj_personalizat="Nu ai voie să adaugi electrocasnice")
    if request.method == "POST":
        form = ProdusForm(request.POST)
        if form.is_valid():
            # commit=False: obiectul se creează, dar nu se salvează încă (Cursul 5, slide 29),
            # ca să completăm prețul din câmpurile suplimentare
            produs = form.save(commit=False)
            achizitie = form.cleaned_data["pret_achizitie"]
            adaos = form.cleaned_data["adaos_procent"]
            produs.pret = (achizitie * (1 + adaos / 100)).quantize(Decimal("0.01"))  # BP POST /magazin/produse/adauga valid: achizitie, adaos: Decimal; 1000 și 20 → F10 → produs.pret=1200.00
            produs.save()
            messages.success(request, f"Produsul {produs.nume} a fost adăugat, cu prețul de vânzare {produs.pret} lei.")
            return redirect(produs.get_absolute_url())
    else:
        form = ProdusForm()
        messages.info(request, "Prețul de vânzare nu se scrie: se calculează din prețul de achiziție și adaosul comercial.")
    return render(request, "magazin/adauga_produs.html", {"form": form})


# ---- Laboratorul 6, Task 2: înregistrarea, login-ul, profilul ----


O_ZI = 24 * 60 * 60  # în secunde


def salveaza_profil_in_sesiune(request, utilizator):
    """Datele utilizatorului (și ale profilului, dacă există) memorate în sesiune (Cursul 6, slide 42).
    Pagina de profil le afișează de aici, nu din tabele."""
    date_cont = {
        "Username": utilizator.username,
        "Nume": utilizator.last_name,
        "Prenume": utilizator.first_name,
        "E-mail": utilizator.email,
        "Telefon": utilizator.telefon,
        "Data nașterii": utilizator.data_nasterii.strftime("%d.%m.%Y") if utilizator.data_nasterii else None,
        "Județ": utilizator.judet,
    }
    profil = getattr(utilizator, "profil", None)
    date_profil = None
    if profil is not None:
        date_profil = {"Stradă": profil.strada, "Cod poștal": profil.cod_postal, "Ocupație": profil.ocupatie}
    request.session["profil"] = {"cont": date_cont, "profil": date_profil}


def inregistrare(request):
    """Lab 6, Task 2: înregistrarea; de la Lab 7, contul nou primește mailul de confirmare."""
    if request.method == "POST":
        form = InregistrareForm(request.POST)
        if form.is_valid():  # BP POST /magazin/inregistrare: consolă: form.errors; username admin → eroare cu code='admin'
            utilizator = form.save()
            salveaza_profil(utilizator, form.cleaned_data)  # rândul din Profil, doar dacă e completat ceva
            # INFO: un cont nou e o activitate de bază a site-ului, utilă de urmărit
            logger.info(f"Cont nou: {utilizator.username} ({utilizator.email}), IP {request.ip}")
            if trimite_mail_confirmare(request, utilizator):
                messages.success(
                    request,
                    f"Contul {utilizator.username} a fost creat. V-am trimis un e-mail la {utilizator.email}: "
                    "dați click pe linkul din el ca să vă confirmați adresa, apoi vă puteți autentifica.",
                )
            else:
                messages.warning(request, f"Contul {utilizator.username} a fost creat, dar mailul de confirmare nu a "
                                          "putut fi trimis. Încercați să vă logați: veți putea cere retrimiterea lui.")
            return redirect("login")
        if form.has_error("username", code="admin"):
            # Laboratorul 7, Task 3: cineva încearcă să-și facă un cont „admin”
            trimite_mail_admini(
                "cineva incearca sa ne preia site-ul",
                f"Cineva a încercat să se înregistreze cu username-ul admin, de pe adresa de e-mail "
                f"{request.POST.get('email', '')} (IP {request.ip}). Înregistrarea a fost refuzată.",
            )
    else:
        form = InregistrareForm()
    return render(request, "magazin/inregistrare.html", {"form": form})


def login_view(request):
    """Lab 6, Task 2: login-ul; de la Lab 7, cu e-mailul confirmat și cu suspendarea după logări eșuate."""
    suspendat_pana_la = None
    if request.method == "POST":
        # Laboratorul 7, Task 3: încercările vechi se șterg, iar un cont suspendat nu se poate loga până la T
        username = normalizeaza_username(request.POST.get("username", ""))  # BP POST /magazin/login: request.POST: QueryDict cu username, password, csrfmiddlewaretoken
        sterge_incercari_vechi(username)
        utilizator = Utilizator.objects.filter(username=username).first()
        suspendat_pana_la = verifica_suspendarea(utilizator)
        if suspendat_pana_la is not None:
            # Contul e suspendat temporar (mesajul e lângă formular). Formularul nu primește datele trimise,
            # doar username-ul ca valoare inițială, deci nu se validează și parola nu se verifică: pagina
            # arată la fel pentru parola bună și pentru cea greșită, altfel ar spune când a fost ghicită.
            form = LoginForm(initial={"username": username})
        else:
            # timpul T a trecut: contul se deblochează abia acum, la această încercare de login (fișa)
            if utilizator is not None and utilizator.suspendat_pana_la is not None:
                deblocheaza(utilizator)
            form = LoginForm(data=request.POST, request=request)
            if form.is_valid():  # BP POST /magazin/login: consolă: form.errors.as_data() → code 'invalid_login', 'email_neconfirmat', 'blocat'
                utilizator = form.get_user()
                login_reusit(utilizator)  # contorul de încercări eșuate se resetează
                login(request, utilizator)
                # „ține-mă logat”: sesiunea durează o zi; altfel expiră la închiderea browserului (Cursul 6, slide 15)
                request.session.set_expiry(O_ZI if form.cleaned_data.get("ramane_logat") else 0)  # BP POST /magazin/login reușit: request.user e acum contul; ramane_logat=True → 86400 s, altfel 0
                salveaza_profil_in_sesiune(request, utilizator)
                # INFO: logările utilizatorilor (exemplul de pe Cursul 7, slide-ul 28)
                logger.info(f"Login: {utilizator.username}, IP {request.ip}")
                return redirect("profil")
            if form.has_error("__all__", code="invalid_login"):
                # WARNING: o încercare eșuată nu strică nimic, dar multe la rând pot fi cineva care ghicește parola
                logger.warning(f"Login eșuat pentru „{username}”, IP {request.ip}")
                suspendat_pana_la = login_esuat(request, username)
    else:
        form = LoginForm()
    # parola era corectă, dar e-mailul e neconfirmat: pagina arată și butonul de retrimitere
    neconfirmat = form.has_error("__all__", code="email_neconfirmat")
    return render(request, "magazin/login.html", {"form": form, "neconfirmat": neconfirmat, "suspendat_pana_la": suspendat_pana_la})


def logout_view(request):
    """Lab 6, Task 2: logout-ul."""
    logout(request)  # șterge și datele din sesiune  # BP /magazin/logout: request.user=contul logat; după F10 e AnonymousUser și sesiunea e golită
    messages.info(request, "V-ați delogat.")
    return redirect("index")


@login_required
def profil(request):
    """Lab 6, Task 2: profilul, cu datele memorate în sesiune."""
    date = request.session.get("profil")  # BP /magazin/profil (logat): F10 → date={'cont': {...}, 'profil': {...} sau None}; None la sesiune veche
    if date is None:  # de exemplu, o sesiune creată înainte de această pagină
        salveaza_profil_in_sesiune(request, request.user)
        date = request.session["profil"]
    if date["profil"] is None:
        messages.warning(request, "Nu v-ați completat încă profilul (adresa și ocupația).")
    return render(request, "magazin/profil.html", {"date": date})


@login_required
def schimba_parola(request):
    """Lab 6, Task 2: schimbarea parolei, cu PasswordChangeForm."""
    if request.method == "POST":
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)  # utilizatorul rămâne logat cu parola nouă
            messages.success(request, "Parola a fost schimbată.")
            return redirect("profil")
        messages.error(request, "Parola nu a fost schimbată: corectați erorile.")
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, "magazin/schimba_parola.html", {"form": form})


@login_required
def editeaza_profil(request):
    """Lab 6, Task 2: editarea datelor contului."""
    if request.method == "POST":
        form = EditareDateForm(request.POST, instance=request.user)
        if form.is_valid():
            utilizator = form.save()
            salveaza_profil(utilizator, form.cleaned_data)  # Profilul se actualizează sau se creează pe loc
            salveaza_profil_in_sesiune(request, utilizator)  # sesiunea primește datele noi
            messages.success(request, "Datele au fost actualizate.")
            return redirect("profil")
    else:
        form = EditareDateForm(instance=request.user)
    return render(request, "magazin/editeaza_profil.html", {"form": form})


# ---- Laboratorul 7, Task 1: confirmarea e-mailului ----


def trimite_mail_confirmare(request, utilizator):
    """Lab 7, Task 1: generează un cod nou și trimite e-mailul de bun venit cu linkul de confirmare.
    Întoarce False dacă mailul n-a putut pleca.

    E-mailul are o variantă text și una HTML (EmailMultiAlternatives, Cursul 7 slide 16), iar sigla e
    atașată în mail și afișată prin cid:sigla (slide-ul 17), ca să apară și fără acces la serverul nostru.
    """
    # Codul: 16 caractere alese aleator din litere mari, litere mici și cifre (de exemplu mdj0iSSA1957a1pQ)
    utilizator.cod = get_random_string(16)
    utilizator.cod_generat_la = timezone.now()
    utilizator.save(update_fields=["cod", "cod_generat_la"])
    # DEBUG: la depanare vedem când a primit contul un cod nou. Codul în sine nu intră în log: cine citește
    # logurile ar putea confirma contul altcuiva.
    logger.debug(f"Cod de confirmare nou pentru {utilizator.username}")

    # Linkul complet, cu http://127.0.0.1:8000 în față, pentru că îl deschidem din clientul de e-mail
    link = request.build_absolute_uri(reverse("confirma_mail", args=[utilizator.cod]))
    context = {"utilizator": utilizator, "link": link, "ore": settings.VALABILITATE_COD_CONFIRMARE_ORE}
    mesaj = EmailMultiAlternatives(
        subject="Bun venit la Magazinul de electrocasnice mari!",
        body=render_to_string("magazin/emailuri/confirmare.txt", context),
        to=[utilizator.email],
    )
    mesaj.attach_alternative(render_to_string("magazin/emailuri/confirmare.html", context), "text/html")

    # Sigla ca parte a mailului, cu Content-ID-ul <sigla>, exact ca pe Cursul 7, slide-ul 17
    with open(settings.BASE_DIR / "magazin" / "static" / "imagini" / "sigla.png", "rb") as f:
        sigla = MIMEImage(f.read())
    sigla.add_header("Content-ID", "<sigla>")
    sigla.add_header("Content-Disposition", "inline", filename="sigla.png")
    mesaj.attach(sigla)
    try:
        mesaj.send()
    except (smtplib.SMTPException, OSError) as e:
        # ERROR: serverul de mail nu răspunde sau refuză mailul; contul există, dar utilizatorul nu-l poate confirma
        # (poate cere retrimiterea de la login)
        logger.error(f"Mailul de confirmare pentru {utilizator.username} nu a plecat: {e}")
        return False
    return True


def cod_expirat(utilizator):
    """Linkul de confirmare e valabil VALABILITATE_COD_CONFIRMARE_ORE ore de la generarea codului."""
    valabil_pana = utilizator.cod_generat_la + timedelta(hours=settings.VALABILITATE_COD_CONFIRMARE_ORE)
    return timezone.now() > valabil_pana


def confirma_mail(request, cod):
    """Lab 7, Task 1: linkul din e-mail: /confirma_mail/<cod>/. Caută utilizatorul după cod și îi confirmă adresa."""
    utilizator = Utilizator.objects.filter(cod=cod).first()  # BP /magazin/confirma_mail/<cod>/ (linkul din mail): cod=textul din URL; F10 → utilizator sau None → 404
    if utilizator is None:
        raise Http404("Codul de confirmare nu există.")
    # A doua oară pe același link: adresa e deja confirmată, nu mai schimbăm nimic
    deja_confirmat = utilizator.email_confirmat
    if not deja_confirmat:
        if cod_expirat(utilizator):
            # linkul nu mai confirmă nimic; pagina oferă butonul pentru un cod nou
            return render(request, "magazin/confirma_mail.html", {"utilizator": utilizator, "expirat": True})
        utilizator.email_confirmat = True
        utilizator.save(update_fields=["email_confirmat"])
    return render(request, "magazin/confirma_mail.html",
                  {"utilizator": utilizator, "deja_confirmat": deja_confirmat})


def retrimite_confirmare(request):
    """Lab 7, Task 1: butonul „Retrimite e-mailul de confirmare” (de la login sau de pe pagina unui link expirat):
    un cod nou, cu încă 24 de ore de valabilitate, și mailul trimis din nou."""
    if request.method == "POST":
        utilizator = Utilizator.objects.filter(username=request.POST.get("username", "")).first()
        if utilizator is not None and not utilizator.email_confirmat:
            trimite_mail_confirmare(request, utilizator)
        # același mesaj și pentru un username inexistent, ca pagina să nu spună ce conturi există
        messages.info(request, "Dacă acest cont are e-mailul neconfirmat, am trimis un mail nou de confirmare.")
    return redirect("login")


# ---- Laboratorul 7, Task 2: vizualizări și oferte ----


def destinatari_oferta(categorie):
    """Lab 7, Task 2: e-mailurile utilizatorilor care au văzut cel puțin K_VIZUALIZARI_OFERTA produse
    diferite din categorie. values("produs").distinct() numără fiecare produs o singură dată."""
    destinatari = []
    for utilizator in Utilizator.objects.filter(email_confirmat=True):
        produse = utilizator.vizualizari.filter(produs__categorie=categorie).order_by().values("produs").distinct()
        if produse.count() >= settings.K_VIZUALIZARI_OFERTA:  # BP POST /magazin/promotii valid: utilizator, categorie; consolă: produse.count() vs K_VIZUALIZARI_OFERTA=2
            destinatari.append(utilizator.email)
    return destinatari


def promotii(request):
    """Lab 7, Task 2: /promotii salvează o ofertă nouă și trimite mailurile ei, pe categorii,
    printr-un singur send_mass_mail (Cursul 7, slide-urile 21-23). Doar pentru administratori."""
    if not e_administrator_site(request.user):
        messages.error(request, "Ofertele se trimit doar de administratori. Logați-vă cu un cont de administrator.")
        return redirect("login")
    if request.method == "POST":
        form = OfertaForm(request.POST)
        if form.is_valid():
            date_form = form.cleaned_data  # BP POST /magazin/promotii valid: form.cleaned_data cu subiect, mesaj, nume, zile, categorii, procent, cod
            oferta = Oferta.objects.create(
                nume=date_form["nume"],
                data_expirare=timezone.localdate() + timedelta(days=date_form["zile"]),
                procent_reducere=date_form["procent_reducere"],
                cod_oferta=date_form["cod_oferta"],
            )
            oferta.categorii.set(date_form["categorii"])

            # Câte un tuplu (subiect, mesaj, expeditor, destinatari) pentru fiecare categorie: utilizatorii
            # sunt grupați pe categorii, iar cine e eligibil la două categorii primește două mailuri.
            mailuri = []
            for categorie in date_form["categorii"]:
                destinatari = destinatari_oferta(categorie)
                if not destinatari:
                    continue
                text = render_to_string(settings.TEMPLATE_OFERTA_PE_CATEGORIE[categorie.nume], {
                    "subiect": date_form["subiect"],
                    "mesaj": date_form["mesaj"],
                    "oferta": oferta,
                    "categorie": categorie,
                })
                mailuri.append((date_form["subiect"], text, settings.DEFAULT_FROM_EMAIL, destinatari))
            # o singură comandă pentru toate mailurile, pe o singură conexiune
            trimise = send_mass_mail(mailuri) if mailuri else 0
            logger.info(f"Oferta {oferta.nume}: {trimise} mailuri trimise pentru {len(mailuri)} categorii")
            messages.success(request, f"Oferta „{oferta.nume}” a fost salvată. Mailuri trimise: {trimise}.")
            return redirect("promotii")
    else:
        form = OfertaForm()
    return render(request, "magazin/promotii.html", {"form": form, "oferte": Oferta.objects.all()[:5], "k": settings.K_VIZUALIZARI_OFERTA})


# ---- Laboratorul 7, Task 3: deblocarea contului ----


def cere_deblocare(request):
    """Lab 7, Task 3: butonul de lângă formularul de login (POST) și linkul „cere deblocare”
    din mailul de suspendare (GET) trimit mailul cu linkul de deblocare."""
    username = normalizeaza_username(request.POST.get("username") or request.GET.get("username", ""))
    utilizator = Utilizator.objects.filter(username=username).first()
    if verifica_suspendarea(utilizator) is not None:
        trimite_mail_deblocare(request, utilizator)
    # același mesaj pentru orice username, ca pagina să nu spună ce conturi există sau sunt suspendate
    messages.info(request, "Dacă acest cont e blocat temporar, am trimis pe e-mail un link de deblocare.")
    return redirect("login")


def deblocare(request, cod):
    """Lab 7, Task 3: linkul de deblocare din mail: /deblocare/<cod>/. Merge o singură dată și doar cât contul e suspendat."""
    utilizator = Utilizator.objects.filter(cod_deblocare=cod).first()
    if verifica_suspendarea(utilizator) is None:
        # Codul lipsește, a fost folosit deja sau timpul de suspendare a trecut.
        messages.error(request, "Linkul de deblocare nu mai e valabil.")
    else:
        deblocheaza(utilizator)
        messages.success(request, "Contul a fost deblocat. Vă puteți loga.")
    return redirect("login")


# ---- Laboratorul 8, Task 1: pagina 403 ----


def pagina_403(request, titlu="", mesaj_personalizat=""):
    """Lab 8, Task 1: răspunsul 403 cu template-ul nostru (Cursul 8, slide-urile 26-27), folosit de toate paginile
    protejate. Numără în sesiune de câte ori a ajuns vizitatorul pe o pagină 403."""
    request.session["nr_403"] = request.session.get("nr_403", 0) + 1  # BP /magazin/interzis: consolă: request.session.get("nr_403", 0) → câte pagini 403 ai văzut în sesiune
    # render_to_string dă doar HTML-ul. Slide-ul 27 pune în HttpResponseForbidden un render(...), adică un
    # răspuns întreg; acela, închis de HttpResponseForbidden, anunță că cererea s-a terminat și Django
    # închide conexiunea la baza de date înainte de vreme.
    return HttpResponseForbidden(render_to_string("magazin/403.html", {
        "titlu": titlu,
        "mesaj_personalizat": mesaj_personalizat,
        "nr_403": request.session["nr_403"],
        "n_max_403": settings.N_MAX_403,
    }, request))


def interzis(request):
    """Lab 8, Task 1: /interzis duce direct la pagina 403, pentru testare (fișa)."""
    return pagina_403(request, mesaj_personalizat="Pagina /interzis există doar ca să arate pagina 403.")


# ---- Laboratorul 8, Task 2: grupuri și permisiuni ----


def e_administrator_site(utilizator):
    """Lab 8, Task 2: doar grupul Administratori_site deschide /log, detaliile accesărilor și /info;
    tot el citește /mesaje și trimite ofertele din /promotii (Cursul 8, slide-ul 19)."""
    return utilizator.is_authenticated and utilizator.groups.filter(name="Administratori_site").exists()  # BP orice pagină (o apelează și drepturi_meniu): utilizator=request.user; anonim → False, fără SQL


# ---- Laboratorul 8, Task 3: oferta cu banner ----


def acorda_oferta(request):
    """Lab 8, Task 3: click pe bannerul „oferta reducere 50%”: utilizatorul logat primește permisiunea vizualizeaza_oferta
    (Cursul 8, slide-urile 8-9: user_permissions.add) și ajunge pe pagina ofertei.
    Bannerul e un formular POST cu {% csrf_token %}: o cerere GET (un link sau o imagine de pe alt site
    care cere adresa asta) nu schimbă permisiunile, doar duce pe pagina principală."""
    if request.method != "POST":
        return redirect("index")
    if not request.user.is_authenticated:
        return redirect("login")
    request.user.user_permissions.add(Permission.objects.get(codename="vizualizeaza_oferta"))
    return redirect("oferta")


def oferta(request):
    """Lab 8, Task 3: pagina ofertei: doar cu permisiunea vizualizeaza_oferta, altfel pagina 403."""
    if not request.user.has_perm("magazin.vizualizeaza_oferta"):  # BP /magazin/oferta: consolă: request.user.has_perm("magazin.vizualizeaza_oferta"); False → pagina 403
        return pagina_403(request, titlu="Eroare afisare oferta", mesaj_personalizat="Nu ai voie să vizualizezi oferta")
    return render(request, "magazin/oferta.html")


@receiver(user_logged_out)
def scoate_permisiunea_ofertei(sender, request, user, **kwargs):
    """Lab 8, Task 3: la logout (din site sau din admin), permisiunea ofertei dispare. Semnalul user_logged_out e trimis
    de logout() (Cursul 6, slide-ul 18). Permisiunea din grupuri (Administratori_site) rămâne."""
    if user is not None:  # BP /magazin/logout sau logout din admin: sender=Utilizator, user=contul care iese; nelogat → user=None
        user.user_permissions.remove(Permission.objects.get(codename="vizualizeaza_oferta"))
