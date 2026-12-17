"""Formularele aplicației (Cursul 5, slide 9: forms.py din folderul aplicației)."""
import re
from datetime import date

from django import forms
from django.conf import settings
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import JUDETE, Brand, Categorie, Departament, Produs, Profil, ServiciuAditional, TipMesaj, Utilizator
from .validatori import (
    cod_cerere_valid,
    cod_oferta_valid,
    cod_postal_valid,
    cuvinte,
    data_din_cnp,
    este_major,
    fara_caractere_speciale,
    fara_linkuri,
    incepe_cu_litera_mare,
    incepe_cu_majuscula,
    majuscula_dupa_separator,
    major,
    telefon_valid,
)


# ---- Laboratorul 5, Task 2: filtrarea produselor ----


# Câte produse pe pagină se pot alege: toate se împart exact la 1, 2 și 3 coloane, ca rândurile să fie pline
PRODUSE_PE_PAGINA = [6, 12, 18, 24]


class FiltruProduseForm(forms.Form):
    """Filtre pentru toate câmpurile produselor. Formularul e GET, deci filtrele ajung în URL, ca sortarea.
    Toate câmpurile sunt opționale: un câmp gol nu filtrează nimic."""

    nume = forms.CharField(
        required=False, max_length=100, label="Numele conține",
        error_messages={"max_length": "Textul căutat are cel mult 100 de caractere."},
    )
    cod_model = forms.CharField(
        required=False, max_length=30, label="Codul modelului conține",
        error_messages={"max_length": "Codul modelului are cel mult 30 de caractere."},
    )
    pret_min = forms.DecimalField(
        required=False, min_value=0, label="Preț minim (lei)",
        error_messages={"min_value": "Prețul minim nu poate fi negativ.", "invalid": "Prețul minim trebuie să fie un număr."},
    )
    pret_max = forms.DecimalField(
        required=False, min_value=0, label="Preț maxim (lei)",
        error_messages={"min_value": "Prețul maxim nu poate fi negativ.", "invalid": "Prețul maxim trebuie să fie un număr."},
    )
    # categoria: pe paginile categoriilor devine ascunsă și readonly (vezi __init__)
    categorie = forms.ModelChoiceField(
        queryset=Categorie.objects.all(), required=False, empty_label="toate",
        error_messages={"invalid_choice": "Categoria aleasă nu există."},
    )
    # filtrul pe un ForeignKey: brandul
    brand = forms.ModelChoiceField(
        queryset=Brand.objects.all(), required=False, empty_label="toate",
        error_messages={"invalid_choice": "Brandul ales nu există."},
    )
    clasa_energetica = forms.ChoiceField(
        required=False, label="Clasa energetică", choices=[("", "oricare")] + Produs.ClasaEnergetica.choices,
        error_messages={"invalid_choice": "Clasa energetică e o literă între A și G."},
    )
    culoare = forms.ChoiceField(
        required=False, choices=[("", "oricare")] + Produs.Culoare.choices,
        error_messages={"invalid_choice": "Alegeți o culoare din listă."},
    )
    incorporabil = forms.ChoiceField(
        required=False, label="Încorporabil", choices=[("", "oricare"), ("da", "da"), ("nu", "nu")],
        error_messages={"invalid_choice": "Alegeți da sau nu."},
    )
    capacitate_min = forms.IntegerField(
        required=False, min_value=0, label="Capacitate minimă",
        error_messages={"min_value": "Capacitatea nu poate fi negativă.", "invalid": "Capacitatea e un număr întreg."},
    )
    garantie_min = forms.IntegerField(
        required=False, min_value=0, label="Garanție minimă (luni)",
        error_messages={"min_value": "Garanția nu poate fi negativă.", "invalid": "Garanția e un număr întreg de luni."},
    )
    stoc_min = forms.IntegerField(
        required=False, min_value=0, label="Stoc minim (bucăți)",
        error_messages={"min_value": "Stocul nu poate fi negativ.", "invalid": "Stocul e un număr întreg de bucăți."},
    )
    latime_max = forms.IntegerField(
        required=False, min_value=1, label="Lățime maximă (mm)",
        error_messages={"min_value": "Lățimea trebuie să fie pozitivă.", "invalid": "Lățimea e un număr întreg de milimetri."},
    )
    inaltime_max = forms.IntegerField(
        required=False, min_value=1, label="Înălțime maximă (mm)",
        error_messages={"min_value": "Înălțimea trebuie să fie pozitivă.", "invalid": "Înălțimea e un număr întreg de milimetri."},
    )
    adancime_max = forms.IntegerField(
        required=False, min_value=1, label="Adâncime maximă (mm)",
        error_messages={"min_value": "Adâncimea trebuie să fie pozitivă.", "invalid": "Adâncimea e un număr întreg de milimetri."},
    )
    # serviciile: relația many-to-many; rămân produsele care oferă serviciul ales
    serviciu = forms.ModelChoiceField(
        queryset=ServiciuAditional.objects.all(), required=False, empty_label="oricare", label="Oferă serviciul",
        error_messages={"invalid_choice": "Serviciul ales nu există."},
    )
    # tagurile (ArrayField, laboratorul 4): câte o căsuță pentru fiecare tag existent (alegerile se pun în __init__).
    # Rămân produsele care au toate tagurile bifate; linkurile ?tag=X de la laboratorul 4 completează același câmp.
    tag = forms.MultipleChoiceField(
        required=False, label="Taguri (toate bifate)", widget=forms.CheckboxSelectMultiple,
        error_messages={"invalid_choice": "Niciun produs nu are tagul „%(value)s”.",
                        "invalid_list": "Tagurile trebuie trimise ca listă de valori."},
    )
    imagine = forms.ChoiceField(
        required=False, label="Imagine", choices=[("", "oricare"), ("da", "cu imagine"), ("nu", "fără imagine")],
        error_messages={"invalid_choice": "Alegeți cu imagine sau fără imagine."},
    )
    adaugat_dupa = forms.DateField(
        required=False, label="Adăugat după", widget=forms.DateInput(attrs={"type": "date"}),
        error_messages={"invalid": "Data nu e validă."},
    )
    # afișarea: câte produse pe pagină și pe câte coloane (ChoiceField, cum scrie în fișă).
    # Valorile vin ca text ("12"); view-ul le transformă în numere cu int().
    pe_pagina = forms.ChoiceField(
        label="Produse pe pagină", required=False, choices=[(n, n) for n in PRODUSE_PE_PAGINA],
        error_messages={"invalid_choice": "Alegeți 6, 12, 18 sau 24 de produse pe pagină."},
    )
    coloane = forms.ChoiceField(
        label="Coloane", required=False, choices=[(3, 3), (2, 2), (1, 1)],
        error_messages={"invalid_choice": "Alegeți 1, 2 sau 3 coloane."},
    )
    # valoarea anterioară a lui pe_pagina, ca să observăm când utilizatorul o schimbă
    pe_pagina_anterior = forms.IntegerField(
        required=False, widget=forms.HiddenInput,
        error_messages={"invalid": "Valoarea anterioară a numărului de produse pe pagină nu e un număr."},
    )

    def __init__(self, *args, categorie=None, **kwargs):
        super().__init__(*args, **kwargs)
        # alegerile pentru taguri: toate valorile distincte din vectorii produselor, în ordine alfabetică
        taguri = set()
        for taguri_produs in Produs.objects.values_list("taguri", flat=True):
            taguri.update(taguri_produs or [])
        self.fields["tag"].choices = [(tag, tag) for tag in sorted(taguri)]
        if categorie is not None:
            # Pe pagina unei categorii: câmpul e setat la ea, ascuns și readonly
            self.fields["categorie"].widget = forms.HiddenInput(attrs={"readonly": True})
            self.fields["categorie"].initial = categorie.id

    # validările pe câmpuri (minim 3), cu mesajele noastre

    def clean_nume(self):
        nume = self.cleaned_data["nume"]
        if nume and not re.fullmatch(r"[^\W_][\w .-]*", nume):  # BP /magazin/produse?nume=frig!: nume='frig!'; '!' nu trece regex-ul → ValidationError pe nume
            raise forms.ValidationError("Numele căutat poate conține doar litere, cifre, spații, punct și cratimă.")
        return nume

    def clean_cod_model(self):
        cod = self.cleaned_data["cod_model"]
        if cod and not re.fullmatch(r"[A-Za-z0-9-]+", cod):
            raise forms.ValidationError("Codul modelului conține doar litere, cifre și cratimă (de exemplu FR-BO).")
        return cod

    def clean_tag(self):
        # ?tag=NoFrost&tag=NoFrost: dict.fromkeys scoate tagurile repetate și păstrează ordinea lor
        return list(dict.fromkeys(self.cleaned_data["tag"]))

    def clean_adaugat_dupa(self):
        data = self.cleaned_data["adaugat_dupa"]
        if data and data > date.today():
            raise forms.ValidationError("Data nu poate fi în viitor.")
        return data

    def clean(self):
        date_form = super().clean()
        pret_min, pret_max = date_form.get("pret_min"), date_form.get("pret_max")
        if pret_min is not None and pret_max is not None and pret_min > pret_max:  # BP /magazin/produse?pret_min=5000&pret_max=100: pret_min=Decimal('5000') > pret_max=Decimal('100')
            self.add_error("pret_max", "Prețul maxim trebuie să fie cel puțin cât prețul minim.")
        return date_form


# ---- Laboratorul 5, Task 3: pagina de contact ----


EMAILURI_TEMPORARE = ("guerillamail.com", "yopmail.com")


class ContactForm(forms.Form):
    """Mesajele de contact nu se salvează în bază (de aceea forms.Form, nu ModelForm), ci în fișiere JSON."""

    # (0.1) nume și prenume; aceleași două validatoare, în ordinea dată în validators
    nume = forms.CharField(
        max_length=10,
        validators=[incepe_cu_majuscula, majuscula_dupa_separator],
        error_messages={
            "required": "Numele este obligatoriu.",
            "max_length": "Numele poate avea cel mult 10 caractere.",
        },
    )
    prenume = forms.CharField(
        max_length=30,
        required=False,
        help_text="Mai multe prenume se separă prin spațiu sau prin cratimă.",
        validators=[incepe_cu_majuscula, majuscula_dupa_separator],
        error_messages={"max_length": "Prenumele poate avea cel mult 30 de caractere."},
    )
    # (0.2) CNP opțional, exact 13 caractere; contorul de cifre e în contact.js
    cnp = forms.CharField(
        label="CNP",
        min_length=13,
        max_length=13,
        required=False,
        error_messages={
            "min_length": "CNP-ul are exact 13 cifre.",
            "max_length": "CNP-ul are exact 13 cifre.",
        },
    )
    # (0.1) data nașterii, cu calendar
    data_nasterii = forms.DateField(
        label="Data nașterii",
        widget=forms.DateInput(attrs={"type": "date"}),
        error_messages={"required": "Data nașterii este obligatorie.", "invalid": "Data nașterii nu e validă."},
    )
    # (0.1) e-mail și confirmare
    email = forms.EmailField(
        label="E-mail",
        error_messages={"required": "E-mailul este obligatoriu.", "invalid": "Introduceți o adresă de e-mail validă."},
    )
    confirmare_email = forms.EmailField(
        label="Confirmare e-mail",
        error_messages={"required": "Confirmați e-mailul.", "invalid": "Introduceți o adresă de e-mail validă."},
    )
    # (0.1) telefon opțional, cu formatul în textul ajutător
    telefon = forms.CharField(
        max_length=13,
        required=False,
        help_text="Format: 07xxxxxxxx sau +407xxxxxxxx.",
        error_messages={"max_length": "Telefonul are cel mult 13 caractere."},
    )
    # (0.1) tipul mesajului și (0.3) departamentul: valorile vin din tabele; „neselectat” e opțiunea goală.
    # required=False, ca „neselectat” să ajungă la clean_tip_mesaj și clean_departament, unde îl verificăm (fișa).
    tip_mesaj = forms.ModelChoiceField(
        label="Tip mesaj",
        queryset=TipMesaj.objects.all(),
        empty_label="neselectat",
        required=False,
        error_messages={"invalid_choice": "Tipul de mesaj ales nu există."},
    )
    departament = forms.ModelChoiceField(
        label="Departament destinație",
        queryset=Departament.objects.all(),
        empty_label="neselectat",
        required=False,
        error_messages={"invalid_choice": "Departamentul ales nu există."},
    )
    # (0.05) subiect
    subiect = forms.CharField(
        max_length=100,
        validators=[incepe_cu_majuscula, fara_linkuri],
        error_messages={
            "required": "Subiectul este obligatoriu.",
            "max_length": "Subiectul poate avea cel mult 100 de caractere.",
        },
    )
    # (0.05) zilele de așteptare, cu eticheta din fișă
    zile_asteptare = forms.IntegerField(
        label=(
            "Pentru review-uri/cereri minimul de zile de asteptare trebuie setat de la 4 incolo "
            "iar pentru cereri/intrebari de la 2 incolo. Maximul e 30."
        ),
        min_value=1,
        error_messages={
            "required": "Numărul de zile este obligatoriu.",
            "invalid": "Scrieți un număr natural de zile.",
            "min_value": "Numărul de zile trebuie să fie cel puțin 1.",
        },
    )
    # (0.05) mesajul; eticheta cere semnătura
    mesaj = forms.CharField(
        label="Mesaj (semnați-vă la final cu numele)",
        widget=forms.Textarea(attrs={"rows": 6}),
        validators=[fara_linkuri],
        error_messages={"required": "Mesajul este obligatoriu."},
    )
    # (0.35) până la 3 imagini; câmpurile apar pe rând (contact.js)
    imagine1 = forms.ImageField(label="Imagine 1", required=False, error_messages={"invalid_image": "Fișierul nu e o imagine."})
    imagine2 = forms.ImageField(label="Imagine 2", required=False, error_messages={"invalid_image": "Fișierul nu e o imagine."})
    imagine3 = forms.ImageField(label="Imagine 3", required=False, error_messages={"invalid_image": "Fișierul nu e o imagine."})
    # (0.2) acordul GDPR; butonul de trimitere e blocat până la bifare (contact.js)
    acord_gdpr = forms.BooleanField(
        label="Sunt de acord cu prelucrarea datelor personale (GDPR)",
        error_messages={"required": "Trebuie să vă dați acordul pentru prelucrarea datelor."},
    )
    # (0.2) codul cererii, ascuns, generat de genereaza_cod_cerere() în view
    cod_cerere = forms.CharField(widget=forms.HiddenInput, error_messages={"required": "Lipsește codul cererii."})

    # ---------- validările pe câmpuri: clean_<camp> (Cursul 5, slide 16) ----------

    def clean_data_nasterii(self):
        data = self.cleaned_data["data_nasterii"]
        if not este_major(data):  # BP POST /magazin/contact: data=date(...) din calendar; consolă: este_major(data) → False sub 18 ani
            raise forms.ValidationError("Expeditorul trebuie să fie major (cel puțin 18 ani).")
        return data

    def clean_mesaj(self):
        mesaj = self.cleaned_data["mesaj"]
        lista = cuvinte(mesaj)  # BP POST /magazin/contact: mesaj=textul scris; F10 → lista de cuvinte; trebuie 5-100, max 15 litere
        if not 5 <= len(lista) <= 100:
            raise forms.ValidationError(f"Mesajul trebuie să aibă între 5 și 100 de cuvinte (are {len(lista)}).")
        lungi = [c for c in lista if len(c) > 15]
        if lungi:
            raise forms.ValidationError(f"Cuvintele pot avea cel mult 15 caractere: {', '.join(lungi)}.")
        return mesaj

    def clean_tip_mesaj(self):
        # „neselectat” e opțiunea goală, deci ajunge aici ca None; o valoare care nu e în tabel
        # a fost deja respinsă de ModelChoiceField (invalid_choice)
        tip = self.cleaned_data["tip_mesaj"]
        if tip is None:
            raise forms.ValidationError("Alegeți tipul mesajului (nu poate rămâne „neselectat”).")
        return tip

    def clean_departament(self):
        departament = self.cleaned_data["departament"]
        if departament is None:
            raise forms.ValidationError("Alegeți departamentul (nu poate rămâne „neselectat”).")
        return departament

    def clean_cnp(self):
        cnp = self.cleaned_data["cnp"]
        if not cnp:
            return cnp  # opțional
        if not cnp.isdigit():
            raise forms.ValidationError("CNP-ul conține doar cifre.")
        if cnp[0] not in "1256":
            raise forms.ValidationError("CNP-ul începe cu 1, 2, 5 sau 6.")
        if data_din_cnp(cnp) is None:
            raise forms.ValidationError("Cifrele 2-7 din CNP nu formează o dată validă.")
        return cnp

    def clean_email(self):
        email = self.cleaned_data["email"]
        if email.rsplit("@", 1)[-1].lower() in EMAILURI_TEMPORARE:  # BP POST /magazin/contact cu x@yopmail.com: consolă: email.rsplit("@", 1)[-1].lower() → 'yopmail.com'
            raise forms.ValidationError("Nu se acceptă adrese de e-mail temporare (guerillamail.com, yopmail.com).")
        return email

    def clean_acord_gdpr(self):
        # Butonul de trimitere poate fi deblocat din Developer Tools, deci verificăm din nou la server
        acord = self.cleaned_data.get("acord_gdpr")
        if not acord:
            raise forms.ValidationError("Trebuie să vă dați acordul pentru prelucrarea datelor.")
        return acord

    def clean_cod_cerere(self):
        cod = self.cleaned_data["cod_cerere"]
        if not cod_cerere_valid(cod):
            raise forms.ValidationError("Codul cererii nu e valid: cererea nu pare trimisă din pagina de contact.")
        return cod

    # ---------- validările generale, pe mai multe câmpuri (Cursul 5, slide 17) ----------

    def clean(self):
        date_form = super().clean()
        email, confirmare = date_form.get("email"), date_form.get("confirmare_email")  # BP POST /magazin/contact: date_form=cleaned_data, fără câmpurile care au picat; F10 → email, confirmare
        if email and confirmare and email != confirmare:
            self.add_error("confirmare_email", "Adresele de e-mail nu coincid.")

        nume, mesaj = date_form.get("nume"), date_form.get("mesaj")
        if nume and mesaj:
            semnatura = cuvinte(nume)
            if cuvinte(mesaj)[-len(semnatura):] != semnatura:
                self.add_error("mesaj", f"Mesajul trebuie să se termine cu numele dumneavoastră ({nume}), ca semnătură.")

        tip, zile = date_form.get("tip_mesaj"), date_form.get("zile_asteptare")
        if tip and zile is not None and not tip.zile_minime <= zile <= 30:
            self.add_error("zile_asteptare", f"Pentru {tip.nume}, zilele de așteptare sunt între {tip.zile_minime} și 30.")

        cnp, nascut = date_form.get("cnp"), date_form.get("data_nasterii")
        if cnp and nascut and data_din_cnp(cnp) != nascut:
            self.add_error("cnp", "CNP-ul nu corespunde cu data nașterii.")

        departament = date_form.get("departament")
        if tip and departament and not tip.departamente.filter(id=departament.id).exists():
            self.add_error("departament", f"Departamentul {departament} nu primește mesaje de tipul {tip.nume}.")
        return date_form


# ---- Laboratorul 5, Task 4: adăugarea produselor cu ModelForm ----


class ProdusForm(forms.ModelForm):
    """Formular bazat pe modelul Produs (Cursul 5, slide-urile 23-33).

    Prețul nu apare în formular: se calculează din două câmpuri suplimentare,
    prețul de achiziție și adaosul comercial, după salvarea cu commit=False (în view).
    """

    # un câmp al modelului, redeclarat ca să primească cele două validatoare externe, în această ordine
    nume = forms.CharField(
        max_length=100,
        validators=[incepe_cu_litera_mare, fara_caractere_speciale],
        error_messages={"required": "Numele produsului este obligatoriu.", "max_length": "Numele are cel mult 100 de caractere."},
    )
    # câmpurile suplimentare, care nu sunt coloane în tabel (Cursul 5, slide 33)
    pret_achizitie = forms.DecimalField(
        label="Preț de achiziție (lei)",
        max_digits=8,
        decimal_places=2,
        help_text="Cât plătește magazinul furnizorului pentru un aparat.",
        error_messages={
            "required": "Prețul de achiziție este obligatoriu.",
            "invalid": "Prețul de achiziție trebuie să fie un număr.",
            "max_digits": "Prețul de achiziție are cel mult 8 cifre.",
            "max_decimal_places": "Prețul de achiziție are cel mult 2 zecimale.",
            "max_whole_digits": "Prețul de achiziție are cel mult 6 cifre înainte de virgulă.",
        },
    )
    adaos_procent = forms.DecimalField(
        label="Adaos comercial (%)",
        max_digits=5,
        decimal_places=1,
        help_text="Procentul adăugat la prețul de achiziție. Prețul de vânzare = achiziție × (1 + adaos / 100).",
        error_messages={
            "required": "Adaosul comercial este obligatoriu.",
            "invalid": "Adaosul trebuie să fie un număr.",
            "max_digits": "Adaosul are cel mult 5 cifre.",
            "max_decimal_places": "Adaosul are cel mult o zecimală.",
            "max_whole_digits": "Adaosul are cel mult 4 cifre înainte de virgulă.",
        },
    )

    class Meta:
        model = Produs
        # doar o parte din coloane; prețul se calculează, data adăugării se pune singură
        fields = [
            "nume", "cod_model", "categorie", "brand", "clasa_energetica",
            "latime", "inaltime", "adancime", "culoare", "incorporabil", "garantie_luni", "stoc",
        ]
        labels = {
            "cod_model": "Codul de pe eticheta aparatului",
            "stoc": "Bucăți în depozit",
            "garantie_luni": "Garanție (în luni)",
        }
        help_texts = {
            "cod_model": "Formatul magazinului: două litere pentru categorie, două pentru brand, apoi 4 cifre (FR-BO-1001).",
            "adancime": "Aparatele încorporabile au cel mult 600 mm adâncime.",
        }
        error_messages = {
            "cod_model": {
                "required": "Codul modelului este obligatoriu.",
                "max_length": "Codul modelului are cel mult 30 de caractere.",
                "unique": "Există deja un produs cu acest cod de model.",
            },
            "categorie": {"required": "Alegeți categoria.", "invalid_choice": "Categoria aleasă nu există."},
            "brand": {"required": "Alegeți brandul.", "invalid_choice": "Brandul ales nu există."},
            "clasa_energetica": {"invalid_choice": "Clasa energetică trebuie să fie între A și G."},
            "latime": {"required": "Lățimea este obligatorie.", "invalid": "Lățimea e un număr întreg de milimetri.",
                       "min_value": "Lățimea nu poate fi negativă."},
            "inaltime": {"required": "Înălțimea este obligatorie.", "invalid": "Înălțimea e un număr întreg de milimetri.",
                         "min_value": "Înălțimea nu poate fi negativă."},
            "adancime": {"required": "Adâncimea este obligatorie.", "invalid": "Adâncimea e un număr întreg de milimetri.",
                         "min_value": "Adâncimea nu poate fi negativă."},
            "culoare": {"required": "Alegeți culoarea.", "invalid_choice": "Alegeți o culoare din listă."},
            "garantie_luni": {"required": "Garanția este obligatorie.", "invalid": "Garanția e un număr întreg de luni.",
                              "min_value": "Garanția nu poate fi negativă."},
            "stoc": {"required": "Stocul este obligatoriu.", "invalid": "Stocul e un număr întreg de bucăți.",
                     "min_value": "Stocul nu poate fi negativ."},
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # al doilea câmp care folosește validatorul incepe_cu_litera_mare
        self.fields["cod_model"].validators.append(incepe_cu_litera_mare)

    # validări proprii pe câmpuri (Cursul 5, slide 31)

    def clean_cod_model(self):
        cod = self.cleaned_data["cod_model"].upper()
        if not re.fullmatch(r"[A-Z]{2}-[A-Z]{2}-\d{4}", cod):  # BP POST /magazin/produse/adauga: cod e deja cu majuscule (.upper()); trebuie să fie ca 'FR-BO-1001'
            raise forms.ValidationError("Codul are forma XX-YY-1234, de exemplu FR-BO-1001.")
        return cod

    def clean_pret_achizitie(self):
        pret = self.cleaned_data["pret_achizitie"]
        if pret <= 0:
            raise forms.ValidationError("Prețul de achiziție trebuie să fie mai mare decât 0.")
        return pret

    def clean_adaos_procent(self):
        adaos = self.cleaned_data["adaos_procent"]
        if not 5 <= adaos <= 200:
            raise forms.ValidationError("Adaosul comercial e între 5% și 200%.")
        return adaos

    # validare pe tot formularul: încorporabil și adâncime
    def clean(self):
        date_form = super().clean()
        if date_form.get("incorporabil") and date_form.get("adancime") and date_form["adancime"] > 600:  # BP POST /magazin/produse/adauga: incorporabil=True și adancime > 600 → eroare pe adancime
            self.add_error("adancime", "Un aparat încorporabil are cel mult 600 mm adâncime, ca să încapă în mobilă.")
        return date_form


# ---- Laboratorul 6, Task 2: înregistrarea, login-ul, datele contului ----


# Mesajul comun al câmpurilor obligatorii din formularele contului
OBLIGATORIU = {"required": "Câmpul este obligatoriu."}
JUDETE_FORMULAR = [("", "alegeți județul")] + [(j, j) for j in JUDETE]


def verifica_email_unic(email, utilizator=None):
    """Un e-mail poate fi al unui singur cont. La editare, contul propriu (utilizator) nu se pune la socoteală.
    O folosesc clean_email din ambele formulare, ca regula să fie scrisă o singură dată."""
    conturi = Utilizator.objects.filter(email__iexact=email)
    if utilizator is not None:
        conturi = conturi.exclude(id=utilizator.id)
    if conturi.exists():
        raise forms.ValidationError("Există deja un cont cu acest e-mail.")
    return email


def salveaza_profil(utilizator, date_form):
    """Câmpurile din Profil (opționale), după un formular de cont valid (îl apelează view-urile). Dacă profilul există, se actualizează; dacă nu, se creează
    doar când e completat măcar un câmp, ca un utilizator fără profil să nu aibă rând în tabel (fișa)."""
    date_profil = {camp: date_form.get(camp) or None for camp in ("strada", "cod_postal", "ocupatie")}
    if hasattr(utilizator, "profil"):
        for camp, valoare in date_profil.items():
            setattr(utilizator.profil, camp, valoare)
        utilizator.profil.save()
    elif any(date_profil.values()):
        Profil.objects.create(utilizator=utilizator, **date_profil)


class InregistrareForm(UserCreationForm):
    """Înregistrarea (Cursul 6, slide-urile 20-26): câmpurile utilizatorului, obligatorii aici
    (în model admit null, pentru superuserul creat cu createsuperuser), plus cele opționale din Profil."""

    first_name = forms.CharField(label="Prenume", max_length=150, error_messages=OBLIGATORIU,
                                 validators=[incepe_cu_majuscula, majuscula_dupa_separator])
    last_name = forms.CharField(label="Nume", max_length=150, error_messages=OBLIGATORIU,
                                validators=[incepe_cu_majuscula, majuscula_dupa_separator])
    email = forms.EmailField(label="E-mail", error_messages={**OBLIGATORIU, "invalid": "Introduceți o adresă de e-mail validă."})
    # validările pe câmpurile noi (minim 3 din 5): telefonul, data nașterii, codul poștal
    telefon = forms.CharField(max_length=15, validators=[telefon_valid], help_text="Format: 07xxxxxxxx sau +407xxxxxxxx.",
                              error_messages={**OBLIGATORIU, "max_length": "Telefonul are cel mult 15 caractere."})
    data_nasterii = forms.DateField(label="Data nașterii", widget=forms.DateInput(attrs={"type": "date"}), validators=[major],
                                    error_messages={**OBLIGATORIU, "invalid": "Data nașterii nu e validă."})
    judet = forms.ChoiceField(label="Județ", choices=JUDETE_FORMULAR,
                              error_messages={**OBLIGATORIU, "invalid_choice": "Alegeți un județ din listă."})
    # câmpurile din Profil, opționale
    strada = forms.CharField(label="Stradă", max_length=100, required=False,
                             error_messages={"max_length": "Strada are cel mult 100 de caractere."})
    cod_postal = forms.CharField(label="Cod poștal", max_length=6, required=False, validators=[cod_postal_valid],
                                 error_messages={"max_length": "Codul poștal are exact 6 cifre."})
    ocupatie = forms.CharField(label="Ocupație", max_length=50, required=False,
                               error_messages={"max_length": "Ocupația are cel mult 50 de caractere."})

    class Meta(UserCreationForm.Meta):
        model = Utilizator
        fields = ("username", "first_name", "last_name", "email", "telefon", "data_nasterii", "judet")

    def clean_username(self):
        # Laboratorul 7, Task 3: nimeni nu se poate înregistra ca „admin”. Codul erorii îl recunoaște
        # view-ul, care anunță administratorii.
        username = self.cleaned_data["username"]
        if username.lower() == "admin":  # BP POST /magazin/inregistrare: username așa cum l-ai scris; 'Admin' sau 'admin' → eroare code='admin'
            raise forms.ValidationError("Nu puteți folosi username-ul admin. Alegeți alt nume.", code="admin")
        return username

    def clean_email(self):
        return verifica_email_unic(self.cleaned_data["email"])


class LoginForm(AuthenticationForm):
    """Login cu „ține-mă minte” (Cursul 6, slide 14)."""

    ramane_logat = forms.BooleanField(required=False, initial=False, label="Ține-mă logat o zi")
    error_messages = {
        "invalid_login": "Numele de utilizator sau parola sunt greșite.",
        "inactive": "Contul este dezactivat.",
        "email_neconfirmat": "Nu v-ați confirmat încă adresa de e-mail. Deschideți linkul din mailul de confirmare "
                             "(căutați și în Spam), apoi încercați din nou.",
        "blocat": "Contul dumneavoastră a fost blocat de un moderator. Pentru detalii, scrieți-ne din pagina de contact.",
    }

    def confirm_login_allowed(self, user):
        """AuthenticationForm o apelează după ce username-ul și parola sunt corecte: aici refuzăm
        un cont cu e-mailul neconfirmat (laboratorul 7, Task 1). Codul erorii îl recunoaște view-ul,
        ca să arate butonul de retrimitere a mailului."""
        super().confirm_login_allowed(user)
        # Laboratorul 8, Task 4: un cont blocat de moderator nu se poate loga
        if user.blocat:  # BP POST /magazin/login cu parola corectă: user=Utilizator; user.blocat, user.email_confirmat decid eroarea
            raise forms.ValidationError(self.error_messages["blocat"], code="blocat")
        if not user.email_confirmat:
            raise forms.ValidationError(self.error_messages["email_neconfirmat"], code="email_neconfirmat")


class EditareDateForm(forms.ModelForm):
    """Schimbarea datelor contului și ale profilului. Profilul se creează pe loc dacă lipsește."""

    first_name = forms.CharField(label="Prenume", max_length=150, error_messages=OBLIGATORIU,
                                 validators=[incepe_cu_majuscula, majuscula_dupa_separator])
    last_name = forms.CharField(label="Nume", max_length=150, error_messages=OBLIGATORIU,
                                validators=[incepe_cu_majuscula, majuscula_dupa_separator])
    email = forms.EmailField(label="E-mail", error_messages={**OBLIGATORIU, "invalid": "Introduceți o adresă de e-mail validă."})
    telefon = forms.CharField(max_length=15, validators=[telefon_valid], help_text="Format: 07xxxxxxxx sau +407xxxxxxxx.",
                              error_messages={**OBLIGATORIU, "max_length": "Telefonul are cel mult 15 caractere."})
    # format: valoarea existentă apare în calendarul HTML, care cere AAAA-LL-ZZ
    data_nasterii = forms.DateField(label="Data nașterii", widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
                                    validators=[major], error_messages={**OBLIGATORIU, "invalid": "Data nașterii nu e validă."})
    judet = forms.ChoiceField(label="Județ", choices=JUDETE_FORMULAR,
                              error_messages={**OBLIGATORIU, "invalid_choice": "Alegeți un județ din listă."})
    strada = forms.CharField(label="Stradă", max_length=100, required=False,
                             error_messages={"max_length": "Strada are cel mult 100 de caractere."})
    cod_postal = forms.CharField(label="Cod poștal", max_length=6, required=False, validators=[cod_postal_valid],
                                 error_messages={"max_length": "Codul poștal are exact 6 cifre."})
    ocupatie = forms.CharField(label="Ocupație", max_length=50, required=False,
                               error_messages={"max_length": "Ocupația are cel mult 50 de caractere."})

    class Meta:
        model = Utilizator
        fields = ("first_name", "last_name", "email", "telefon", "data_nasterii", "judet")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # câmpurile din Profil nu sunt în model, deci valorile lor existente le punem noi
        profil = getattr(self.instance, "profil", None)
        if profil is not None:
            self.initial.update(strada=profil.strada, cod_postal=profil.cod_postal, ocupatie=profil.ocupatie)

    def clean_email(self):
        return verifica_email_unic(self.cleaned_data["email"], self.instance)


# ---- Laboratorul 7, Task 2: ofertele trimise prin mail ----


class OfertaForm(forms.Form):
    """Formularul de pe /promotii. Câmpurile subiect și mesaj intră doar în mail; celelalte devin o Oferta."""

    subiect = forms.CharField(max_length=100, error_messages={
        "required": "Subiectul este obligatoriu.", "max_length": "Subiectul are cel mult 100 de caractere."})
    mesaj = forms.CharField(widget=forms.Textarea(attrs={"rows": 4}), error_messages={"required": "Mesajul este obligatoriu."})
    nume = forms.CharField(label="Numele ofertei", max_length=100, error_messages={
        "required": "Numele ofertei este obligatoriu.", "max_length": "Numele are cel mult 100 de caractere."})
    zile = forms.IntegerField(label="Durata ofertei (zile)", min_value=1, max_value=90, error_messages={
        "required": "Durata este obligatorie.", "invalid": "Durata e un număr întreg de zile.",
        "min_value": "Oferta durează cel puțin o zi.", "max_value": "Oferta durează cel mult 90 de zile."})
    # alegere multiplă, doar categoriile cu template de mail; implicit toate bifate (initial, în __init__)
    categorii = forms.ModelMultipleChoiceField(
        queryset=Categorie.objects.all(),  # restrâns în __init__ la categoriile cu template
        widget=forms.CheckboxSelectMultiple,
        error_messages={"required": "Alegeți cel puțin o categorie.", "invalid_choice": "Categoria aleasă nu are template de mail.",
                        "invalid_pk_value": "Categoria aleasă nu există."},
    )
    # câmpurile pentru coloanele alese de noi
    procent_reducere = forms.IntegerField(label="Reducere (%)", min_value=1, max_value=90, error_messages={
        "required": "Reducerea este obligatorie.", "invalid": "Reducerea e un număr întreg.",
        "min_value": "Reducerea e de cel puțin 1%.", "max_value": "Reducerea e de cel mult 90%."})
    cod_oferta = forms.CharField(label="Codul ofertei", max_length=20, validators=[cod_oferta_valid], error_messages={
        "required": "Codul ofertei este obligatoriu.", "max_length": "Codul are cel mult 20 de caractere."})

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        categorii = Categorie.objects.filter(nume__in=settings.TEMPLATE_OFERTA_PE_CATEGORIE)
        self.fields["categorii"].queryset = categorii
        self.fields["categorii"].initial = categorii
