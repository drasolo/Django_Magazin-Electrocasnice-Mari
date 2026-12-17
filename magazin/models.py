from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.urls import reverse

# Modelele urmează diagramele din docs/diagrama.png (Lab 2) și docs/diagrama_utilizatori.png (Lab 6).
# Cheia primară id nu apare aici: Django creează singur câmpul id pentru fiecare model.


class Categorie(models.Model):
    """Grupează produsele: frigidere, mașini de spălat, hote etc."""

    class Unitate(models.TextChoices):
        LITRI = "l", "litri"
        KILOGRAME = "kg", "kilograme"
        SETURI = "seturi", "seturi de vase"

    # Numele e unic pentru că apare în adresa paginii: /magazin/categorii/Hote
    nume = models.CharField(
        max_length=50,
        unique=True,
        error_messages={"unique": "Există deja o categorie cu acest nume."},
    )
    descriere = models.TextField(null=True, blank=True)
    culoare = models.CharField(
        max_length=7,
        default="#1f5f8b",
        help_text="Cod hexazecimal, de exemplu #1f5f8b. Cu el se colorează categoria în paginile cu produse.",
    )
    sigla = models.CharField(
        "siglă",
        max_length=50,
        default="fa-solid fa-plug",
        help_text="Clasele unui icon FontAwesome, de exemplu fa-solid fa-snowflake (lista: fontawesome.com/icons).",
    )
    unitate_capacitate = models.CharField(
        "unitatea capacității",
        max_length=6,
        choices=Unitate.choices,
        null=True,
        blank=True,
        help_text="În ce se măsoară capacitatea produselor din categorie. Gol pentru categoriile fără capacitate, ca hotele.",
    )

    class Meta:
        verbose_name = "categorie"
        verbose_name_plural = "categorii"
        ordering = ["nume"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(culoare__regex=r"^#[0-9A-Fa-f]{6}$"),
                name="categorie_culoare_hex",
                violation_error_message="Culoarea se scrie ca #rrggbb, de exemplu #1f5f8b.",
            ),
        ]

    def __str__(self):
        return self.nume

    def get_absolute_url(self):
        # /magazin/categorii/Frigidere
        return reverse("categorie", args=[self.nume])


class Brand(models.Model):
    """Producătorul aparatelor."""

    nume = models.CharField(
        max_length=50,
        unique=True,
        error_messages={"unique": "Brandul există deja."},
    )
    tara_origine = models.CharField("țara de origine", max_length=50, null=True, blank=True)
    site_oficial = models.URLField(
        null=True,
        blank=True,
        error_messages={"invalid": "Adresa trebuie să fie un link complet, de exemplu https://www.bosch.ro."},
    )
    an_infiintare = models.PositiveSmallIntegerField("anul înființării", null=True, blank=True)

    class Meta:
        verbose_name = "brand"
        verbose_name_plural = "branduri"
        ordering = ["nume"]
        constraints = [
            # Anul poate lipsi (NULL). Dacă e completat, nu poate fi mai vechi de 1800.
            models.CheckConstraint(
                condition=models.Q(an_infiintare__gte=1800) | models.Q(an_infiintare__isnull=True),
                name="brand_an_infiintare_valid",
                violation_error_message="Anul înființării nu poate fi înainte de 1800.",
            ),
        ]

    def __str__(self):
        return self.nume


class ServiciuAditional(models.Model):
    """Un serviciu care se cumpără împreună cu un produs: livrare, montaj, garanție extinsă."""

    nume = models.CharField(
        max_length=60,
        unique=True,
        error_messages={"unique": "Există deja un serviciu cu acest nume."},
    )
    descriere = models.TextField(null=True, blank=True)
    pret = models.DecimalField("preț (lei)", max_digits=7, decimal_places=2, default=0)
    durata_ore = models.DecimalField(
        "durata (ore)",
        max_digits=4,
        decimal_places=1,
        null=True,
        blank=True,
        help_text="Cât durează la client, de exemplu 1.5. Gol pentru serviciile fără deplasare, ca garanția extinsă.",
    )

    class Meta:
        verbose_name = "serviciu adițional"
        verbose_name_plural = "servicii adiționale"
        constraints = [
            # Prețul poate fi 0 (de exemplu livrarea gratuită), dar nu negativ
            models.CheckConstraint(
                condition=models.Q(pret__gte=0),
                name="serviciu_pret_nenegativ",
                violation_error_message="Prețul serviciului nu poate fi negativ.",
            ),
        ]

    def __str__(self):
        return f"{self.nume} ({self.pret} lei)"


class Produs(models.Model):
    """Aparatul vândut în magazin."""

    class ClasaEnergetica(models.TextChoices):
        A = "A", "A"
        B = "B", "B"
        C = "C", "C"
        D = "D", "D"
        E = "E", "E"
        F = "F", "F"
        G = "G", "G"

    class Culoare(models.TextChoices):
        ALB = "alb", "alb"
        NEGRU = "negru", "negru"
        INOX = "inox", "inox"
        ARGINTIU = "argintiu", "argintiu"
        GRI = "gri", "gri"
        BEJ = "bej", "bej"

    nume = models.CharField(
        max_length=100,
        error_messages={"max_length": "Numele produsului are cel mult 100 de caractere (acum are %(show_value)d)."},
    )
    cod_model = models.CharField(
        "cod model",
        max_length=30,
        unique=True,
        help_text="Codul producătorului, de pe eticheta aparatului. Două produse nu pot avea același cod.",
        error_messages={"unique": "Există deja un produs cu acest cod de model."},
    )
    # PROTECT: nu poți șterge o categorie sau un brand care mai are produse
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT, related_name="produse")
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name="produse")
    pret = models.DecimalField(
        "preț (lei)",
        max_digits=8,
        decimal_places=2,
        error_messages={
            "max_whole_digits": "Prețul are cel mult 6 cifre înainte de virgulă (maxim 999999,99 lei).",
            "max_decimal_places": "Prețul are cel mult 2 zecimale (bani).",
        },
    )
    clasa_energetica = models.CharField(
        "clasa energetică",
        max_length=1,
        choices=ClasaEnergetica.choices,
        null=True,
        blank=True,
        help_text="Clasa de pe eticheta energetică UE. Gol pentru produsele fără etichetă, ca plitele.",
    )
    latime = models.PositiveIntegerField("lățime (mm)")
    inaltime = models.PositiveIntegerField("înălțime (mm)")
    adancime = models.PositiveIntegerField("adâncime (mm)")
    capacitate = models.PositiveIntegerField(
        null=True,
        blank=True,
        help_text="În unitatea categoriei (litri, kilograme sau seturi). Gol dacă produsul nu are capacitate.",
    )
    culoare = models.CharField(max_length=10, choices=Culoare.choices, default=Culoare.ALB)
    incorporabil = models.BooleanField("încorporabil", default=False)
    garantie_luni = models.PositiveSmallIntegerField("garanție (luni)", default=24)
    stoc = models.PositiveIntegerField(
        default=0,
        error_messages={"min_value": "Stocul nu poate fi negativ."},
        help_text="Bucăți disponibile. Sub STOC_MIN din settings.py produsul apare cu stoc limitat.",
    )
    # Atributul cu valori multiple din diagramă. ArrayField există doar în PostgreSQL.
    taguri = ArrayField(
        models.CharField(max_length=30),
        default=list,
        blank=True,
        help_text="Cuvinte cheie separate prin virgulă, fără spații după virgulă, de exemplu NoFrost,Inverter,WiFi.",
    )
    imagine = models.ImageField(upload_to="produse/", null=True, blank=True)
    data_adaugare = models.DateTimeField("data adăugării", auto_now_add=True)
    servicii = models.ManyToManyField(
        ServiciuAditional,
        related_name="produse",
        blank=True,
        verbose_name="servicii disponibile",
    )

    class Meta:
        verbose_name = "produs"
        verbose_name_plural = "produse"
        ordering = ["-data_adaugare"]  # cele mai noi primele
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="produs_pret_pozitiv",
                violation_error_message="Prețul trebuie să fie mai mare decât 0.",
            ),
            models.CheckConstraint(
                condition=models.Q(latime__gt=0) & models.Q(inaltime__gt=0) & models.Q(adancime__gt=0),
                name="produs_dimensiuni_pozitive",
                violation_error_message="Lățimea, înălțimea și adâncimea trebuie să fie mai mari decât 0.",
            ),
            models.CheckConstraint(
                condition=models.Q(garantie_luni__gte=24) & models.Q(garantie_luni__lte=120),
                name="produs_garantie_24_120",
                violation_error_message="Garanția e între 24 de luni (minimul legal) și 120 de luni.",
            ),
            models.CheckConstraint(
                condition=models.Q(capacitate__gt=0) | models.Q(capacitate__isnull=True),
                name="produs_capacitate_pozitiva",
                violation_error_message="Capacitatea trebuie să fie mai mare decât 0 sau să rămână goală.",
            ),
        ]
        indexes = [
            # Pagina de produse sortează după preț, nume și dată
            models.Index(fields=["pret"], name="produs_pret_idx"),
            models.Index(fields=["nume"], name="produs_nume_idx"),
            models.Index(fields=["-data_adaugare"], name="produs_data_adaugare_idx"),
            # Pe taguri nu e index: un B-tree nu ajută la „vectorul conține X”, iar tabelul e mic
        ]

    def __str__(self):
        return f"{self.nume} ({self.cod_model})"

    def get_absolute_url(self):
        # /magazin/produse/7. Template-urile și adminul ("Vezi pe site") iau adresa de aici.
        return reverse("produs", args=[self.id])

    def stoc_limitat(self):
        """True dacă stocul a scăzut sub STOC_MIN din settings.py."""
        return self.stoc < settings.STOC_MIN  # BP admin, lista Produse (coloana Stoc): self.stoc vs settings.STOC_MIN=5; True → „(limitat)”


class Promotie(models.Model):
    """O reducere cu perioadă de valabilitate. Dacă e activă se vede din date, nu se stochează."""

    nume = models.CharField(
        max_length=80,
        unique=True,
        error_messages={"unique": "Există deja o promoție cu acest nume."},
    )
    data_inceput = models.DateField("data de început")
    data_sfarsit = models.DateField("data de sfârșit")
    procent_reducere = models.DecimalField(
        "reducere (%)",
        max_digits=4,
        decimal_places=1,
        help_text="Între 1 și 90. Se aplică la prețul fiecărui produs din promoție.",
    )
    produse = models.ManyToManyField(Produs, related_name="promotii", blank=True)

    class Meta:
        verbose_name = "promoție"
        verbose_name_plural = "promoții"
        ordering = ["-data_inceput"]
        constraints = [
            # F("data_inceput") compară cu alt câmp din același rând
            models.CheckConstraint(
                condition=models.Q(data_sfarsit__gte=models.F("data_inceput")),
                name="promotie_perioada_valida",
                violation_error_message="Promoția nu se poate termina înainte să înceapă.",
            ),
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=1) & models.Q(procent_reducere__lte=90),
                name="promotie_procent_1_90",
                # Mesajul trece prin formatarea cu %, deci semnul procent se scrie %%
                violation_error_message="Reducerea e între 1%% și 90%%.",
            ),
        ]
        indexes = [
            # Promoțiile active se caută după perioadă: data_inceput <= azi <= data_sfarsit
            models.Index(fields=["data_inceput", "data_sfarsit"], name="promotie_perioada_idx"),
        ]

    def __str__(self):
        return f"{self.nume} (-{self.procent_reducere}%)"


class DocumentProdus(models.Model):
    """Entitatea slabă: un fișier al unui produs (manual, fișă energetică, certificat de garanție).

    nr e unic doar în cadrul produsului, deci documentul se identifică prin (produs, nr).
    Adminul Django nu acceptă chei primare compuse, așa că păstrăm id-ul tehnic și
    impunem cheia (produs, nr) cu UniqueConstraint.
    """

    class Tip(models.TextChoices):
        MANUAL = "manual", "manual de utilizare"
        FISA_ENERGETICA = "fisa_energetica", "fișă energetică"
        CERTIFICAT_GARANTIE = "certificat_garantie", "certificat de garanție"

    class Limba(models.TextChoices):
        RO = "ro", "română"
        EN = "en", "engleză"
        MULTI = "multi", "mai multe limbi"

    # CASCADE: documentul nu are sens fără produs, deci se șterge odată cu el
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="documente")
    nr = models.PositiveSmallIntegerField(
        "nr.",
        help_text="Numărul documentului în cadrul produsului: 1, 2, 3. Alt produs poate avea și el documentul 1.",
    )
    tip = models.CharField(max_length=20, choices=Tip.choices)
    fisier = models.FileField("fișier", upload_to="documente/")
    limba = models.CharField(max_length=5, choices=Limba.choices, default=Limba.RO)

    class Meta:
        verbose_name = "document de produs"
        verbose_name_plural = "documente de produs"
        ordering = ["produs", "nr"]
        constraints = [
            models.UniqueConstraint(
                fields=["produs", "nr"],
                name="document_cheie_produs_nr",
                violation_error_message="Produsul are deja un document cu acest număr.",
            ),
            models.CheckConstraint(
                condition=models.Q(nr__gte=1),
                name="document_nr_pozitiv",
                violation_error_message="Numerotarea documentelor începe de la 1.",
            ),
        ]

    def __str__(self):
        return f"{self.produs.nume}, documentul {self.nr} ({self.get_tip_display()})"


# ---------- Laboratorul 5: departamentele și tipurile de mesaje (formularul de contact) ----------


class Departament(models.Model):
    """Un departament al firmei. Mesajele de contact ajung la departamente (Lab 5)."""

    nume = models.CharField(
        max_length=50,
        unique=True,
        error_messages={"unique": "Există deja un departament cu acest nume."},
    )
    descriere = models.TextField(null=True, blank=True)
    # Șeful e un angajat (Lab 6). Poate lipsi: un departament nou nu are încă șef.
    # "Angajat" e scris ca text pentru că modelul e definit mai jos în fișier.
    sef = models.ForeignKey(
        "Angajat",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="departamente_conduse",
        verbose_name="șef",
    )

    class Meta:
        verbose_name = "departament"
        verbose_name_plural = "departamente"
        ordering = ["nume"]

    def __str__(self):
        return self.nume


class TipMesaj(models.Model):
    """Tipul unui mesaj de contact și departamentele la care poate ajunge."""

    nume = models.CharField(
        max_length=30,
        unique=True,
        error_messages={"unique": "Există deja un tip de mesaj cu acest nume."},
    )
    zile_minime = models.PositiveSmallIntegerField(
        "minim zile de așteptare",
        help_text="Cel mai mic număr de zile de așteptare pe care îl poate alege expeditorul pentru acest tip.",
    )
    # Tabelul de legătură dintre tipuri și departamente îl creează Django (magazin_tipmesaj_departamente)
    departamente = models.ManyToManyField(Departament, related_name="tipuri_mesaje")

    class Meta:
        verbose_name = "tip de mesaj"
        verbose_name_plural = "tipuri de mesaje"
        ordering = ["nume"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(zile_minime__gte=1) & models.Q(zile_minime__lte=30),
                name="tipmesaj_zile_1_30",
                violation_error_message="Minimul de zile e între 1 și 30.",
            ),
        ]

    def __str__(self):
        return self.nume


# ---------- Laboratorul 6: utilizatorii, comenzile, angajații ----------

JUDETE = [
    "Alba", "Arad", "Argeș", "Bacău", "Bihor", "Bistrița-Năsăud", "Botoșani", "Brăila", "Brașov", "București",
    "Buzău", "Călărași", "Caraș-Severin", "Cluj", "Constanța", "Covasna", "Dâmbovița", "Dolj", "Galați", "Giurgiu",
    "Gorj", "Harghita", "Hunedoara", "Ialomița", "Iași", "Ilfov", "Maramureș", "Mehedinți", "Mureș", "Neamț",
    "Olt", "Prahova", "Sălaj", "Satu Mare", "Sibiu", "Suceava", "Teleorman", "Timiș", "Tulcea", "Vâlcea",
    "Vaslui", "Vrancea",
]


class Utilizator(AbstractUser):
    """Utilizatorul site-ului (Cursul 6, slide 36). AbstractUser aduce deja id, username, first_name,
    last_name, email și password; aici adăugăm câmpurile noastre.

    Câmpurile admit null pentru că un superuser creat cu createsuperuser nu le completează.
    Formularul de înregistrare le cere obligatoriu.
    """

    telefon = models.CharField(max_length=15, null=True, blank=True)
    data_nasterii = models.DateField("data nașterii", null=True, blank=True)
    judet = models.CharField("județ", max_length=20, choices=[(j, j) for j in JUDETE], null=True, blank=True)
    # Laboratorul 7, Task 1: confirmarea adresei de e-mail.
    # cod poate fi null pentru conturile create înainte de lab 7 (de exemplu admin).
    cod = models.CharField(max_length=100, null=True, blank=True)
    email_confirmat = models.BooleanField("e-mail confirmat", default=False)
    # Momentul în care s-a generat codul; linkul expiră după VALABILITATE_COD_CONFIRMARE_ORE
    cod_generat_la = models.DateTimeField("cod generat la", null=True, blank=True)
    # Laboratorul 7, Task 3: suspendarea automată după prea multe logări eșuate (separată de blocarea
    # făcută de un moderator, din laboratorul 8). Null = contul nu e suspendat.
    suspendat_pana_la = models.DateTimeField("suspendat până la", null=True, blank=True)
    # Codul din linkul de deblocare prin mail: de unică folosință (se șterge când e folosit) și valabil
    # doar cât timp contul e suspendat (se șterge și la deblocarea automată)
    cod_deblocare = models.CharField("cod de deblocare", max_length=32, null=True, blank=True)
    # Laboratorul 8, Task 4: blocarea de către un moderator (alt lucru decât suspendarea de mai sus).
    # data_blocarii o pune adminul la blocare și o golește la deblocare (UtilizatorAdmin.save_model).
    blocat = models.BooleanField(default=False)
    data_blocarii = models.DateTimeField("data blocării", null=True, blank=True)

    class Meta:
        verbose_name = "utilizator"
        verbose_name_plural = "utilizatori"


class Profil(models.Model):
    """Datele opționale ale unui utilizator (Cursul 6, slide 35). Rândul există doar dacă le completează."""

    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profil")
    strada = models.CharField("stradă", max_length=100, null=True, blank=True)
    cod_postal = models.CharField("cod poștal", max_length=6, null=True, blank=True)
    ocupatie = models.CharField("ocupație", max_length=50, null=True, blank=True)

    class Meta:
        verbose_name = "profil"
        verbose_name_plural = "profiluri"

    def __str__(self):
        return f"Profilul lui {self.utilizator.username}"


class Angajat(models.Model):
    """Datele de angajat ale unui utilizator. Doar unii utilizatori sunt angajați, de aceea e tabel separat, 1:1."""

    utilizator = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="angajat")
    departament = models.ForeignKey(Departament, on_delete=models.PROTECT, related_name="angajati")
    functie = models.CharField("funcție", max_length=50)
    data_angajarii = models.DateField("data angajării")
    salariu = models.DecimalField(max_digits=9, decimal_places=2)

    class Meta:
        verbose_name = "angajat"
        verbose_name_plural = "angajați"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(salariu__gt=0),
                name="angajat_salariu_pozitiv",
                violation_error_message="Salariul trebuie să fie mai mare decât 0.",
            ),
        ]

    def __str__(self):
        return f"{self.utilizator.username} ({self.functie}, {self.departament})"


class Comanda(models.Model):
    """O comandă plasată de un utilizator. Produsele ei sunt în ProdusComanda, cu cantitatea."""

    class Status(models.TextChoices):
        INREGISTRATA = "inregistrata", "înregistrată"
        IN_LIVRARE = "in_livrare", "în livrare"
        LIVRATA = "livrata", "livrată"
        ANULATA = "anulata", "anulată"

    # PROTECT: un utilizator cu comenzi nu se șterge, comenzile sunt documente ale firmei
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="comenzi")
    data_inregistrarii = models.DateTimeField("data înregistrării", auto_now_add=True)
    prin_curier = models.BooleanField("prin curier", default=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.INREGISTRATA)
    adresa_livrare = models.TextField("adresa de livrare", null=True, blank=True)
    # M:N cu Produs prin tabelul nostru, ca legătura să aibă și cantitatea
    produse = models.ManyToManyField(Produs, through="ProdusComanda", related_name="comenzi")

    class Meta:
        verbose_name = "comandă"
        verbose_name_plural = "comenzi"
        ordering = ["-data_inregistrarii"]

    def __str__(self):
        return f"Comanda {self.id} a lui {self.utilizator.username}"


class ProdusComanda(models.Model):
    """Legătura M:N dintre Comanda și Produs, cu numărul de bucăți."""

    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE, related_name="elemente")
    produs = models.ForeignKey(Produs, on_delete=models.PROTECT, related_name="elemente_comenzi")
    cantitate = models.PositiveSmallIntegerField(default=1)

    class Meta:
        verbose_name = "produs din comandă"
        verbose_name_plural = "produse din comenzi"
        constraints = [
            models.UniqueConstraint(fields=["comanda", "produs"], name="produscomanda_unic"),
            models.CheckConstraint(
                condition=models.Q(cantitate__gte=1),
                name="produscomanda_cantitate_pozitiva",
                violation_error_message="Cantitatea trebuie să fie cel puțin 1.",
            ),
        ]

    def __str__(self):
        return f"{self.cantitate} × {self.produs.nume}"


class Review(models.Model):
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reviewuri")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="reviewuri")
    nota = models.PositiveSmallIntegerField("notă", help_text="De la 1 la 5.")
    comentariu = models.TextField(null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "review"
        verbose_name_plural = "review-uri"
        ordering = ["-data"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(nota__gte=1) & models.Q(nota__lte=5),
                name="review_nota_1_5",
                violation_error_message="Nota e între 1 și 5.",
            ),
        ]

    def __str__(self):
        return f"{self.utilizator.username}: {self.nota}/5 pentru {self.produs.nume}"


class IntrebareProdus(models.Model):
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="intrebari")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="intrebari")
    text = models.TextField("întrebare")
    raspuns = models.TextField("răspuns", null=True, blank=True)
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "întrebare despre produs"
        verbose_name_plural = "întrebări despre produse"
        ordering = ["-data"]

    def __str__(self):
        return f"{self.utilizator.username} despre {self.produs.nume}"


class Voucher(models.Model):
    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vouchere")
    cod = models.CharField(
        max_length=20,
        unique=True,
        error_messages={"unique": "Există deja un voucher cu acest cod."},
    )
    procent_reducere = models.DecimalField("reducere (%)", max_digits=4, decimal_places=1)
    data_expirare = models.DateField("data expirării")

    class Meta:
        verbose_name = "voucher"
        verbose_name_plural = "vouchere"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=1) & models.Q(procent_reducere__lte=90),
                name="voucher_reducere_1_90",
                violation_error_message="Reducerea e între 1%% și 90%%.",
            ),
        ]

    def __str__(self):
        return self.cod


# ---------- Laboratorul 7, Task 2: vizualizările produselor ----------


class Vizualizare(models.Model):
    """Ultima vizită a unui utilizator logat pe pagina proprie a unui produs (un rând pe produs). Pentru fiecare
    utilizator se păstrează doar ultimele N_VIZUALIZARI produse (settings.py); din ele se aleg destinatarii ofertelor."""

    utilizator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="vizualizari")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="vizualizari")
    data = models.DateTimeField("data vizualizării", auto_now_add=True)

    class Meta:
        verbose_name = "vizualizare"
        verbose_name_plural = "vizualizări"
        ordering = ["-data"]

    def __str__(self):
        return f"{self.utilizator} a văzut {self.produs}"


class Oferta(models.Model):
    """O ofertă trimisă prin mail (laboratorul 7, Task 2). E un tabel nou, separat de Promotie din
    laboratorul 3 (decizia din documentație): Promotie e în diagrama acceptată la Lab 2."""

    nume = models.CharField(max_length=100)
    data_creare = models.DateTimeField("data creării", auto_now_add=True)
    data_expirare = models.DateField("data expirării")
    # cele două câmpuri alese de noi
    procent_reducere = models.PositiveSmallIntegerField("reducere (%)")
    cod_oferta = models.CharField("codul ofertei", max_length=20)
    # o ofertă e valabilă pentru mai multe categorii în același timp
    categorii = models.ManyToManyField(Categorie, related_name="oferte")

    class Meta:
        verbose_name = "ofertă"
        verbose_name_plural = "oferte"
        ordering = ["-data_creare"]

    def __str__(self):
        return f"{self.nume} (-{self.procent_reducere}%, până pe {self.data_expirare:%d.%m.%Y})"


# ---------- Laboratorul 7, Task 3: logările eșuate ----------


class IncercareLogin(models.Model):
    """O încercare de login eșuată. Stă în baza de date, nu în memorie, ca să fie numărată
    și după ce serverul e repornit (fișa)."""

    username = models.CharField(max_length=150)
    ip = models.GenericIPAddressField(null=True, blank=True)
    moment = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "încercare de login eșuată"
        verbose_name_plural = "încercări de login eșuate"
        ordering = ["-moment"]
        indexes = [models.Index(fields=["username", "moment"], name="incercare_username_moment_idx")]

    def __str__(self):
        return f"{self.username} de pe {self.ip}, {self.moment:%d.%m.%Y %H:%M:%S}"
