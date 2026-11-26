"""Formularele aplicației (Cursul 5, slide 9: forms.py din folderul aplicației)."""
import re
from datetime import date

from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Brand, Categorie, Departament, Produs, Profil, TipMesaj, Utilizator
from .validatori import (
    cod_cerere_valid,
    cod_postal_valid,
    cuvinte,
    data_din_cnp,
    este_major,
    fara_caractere_speciale,
    fara_linkuri,
    incepe_cu_litera_mare,
    incepe_cu_majuscula,
    majuscula_dupa_separator,
    telefon_valid,
)

EMAILURI_TEMPORARE = ("guerillamail.com", "yopmail.com")


# ---------- Laboratorul 5, Task 3: pagina de contact ----------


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
    # (0.1) tipul mesajului și (0.3) departamentul: valorile vin din tabele; „neselectat” e opțiunea goală
    tip_mesaj = forms.ModelChoiceField(
        label="Tip mesaj",
        queryset=TipMesaj.objects.all(),
        empty_label="neselectat",
        error_messages={
            "required": "Alegeți tipul mesajului (nu poate rămâne „neselectat”).",
            "invalid_choice": "Tipul de mesaj ales nu există.",
        },
    )
    departament = forms.ModelChoiceField(
        label="Departament destinație",
        queryset=Departament.objects.all(),
        empty_label="neselectat",
        error_messages={
            "required": "Alegeți departamentul (nu poate rămâne „neselectat”).",
            "invalid_choice": "Departamentul ales nu există.",
        },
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
        if not este_major(data):
            raise forms.ValidationError("Expeditorul trebuie să fie major (cel puțin 18 ani).")
        return data

    def clean_mesaj(self):
        mesaj = self.cleaned_data["mesaj"]
        lista = cuvinte(mesaj)
        if not 5 <= len(lista) <= 100:
            raise forms.ValidationError(f"Mesajul trebuie să aibă între 5 și 100 de cuvinte (are {len(lista)}).")
        lungi = [c for c in lista if len(c) > 15]
        if lungi:
            raise forms.ValidationError(f"Cuvintele pot avea cel mult 15 caractere: {', '.join(lungi)}.")
        return mesaj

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
        if email.rsplit("@", 1)[-1].lower() in EMAILURI_TEMPORARE:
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
        email, confirmare = date_form.get("email"), date_form.get("confirmare_email")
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


# ---------- Laboratorul 5, Task 2: filtrarea produselor ----------

# Câte produse pe pagină se pot alege: toate se împart exact la 1, 2 și 3 coloane, ca rândurile să fie pline
PRODUSE_PE_PAGINA = [6, 12, 18, 24]


class FiltruProduseForm(forms.Form):
    """Filtre pentru toate câmpurile produselor. Formularul e GET, deci filtrele ajung în URL, ca sortarea."""

    nume = forms.CharField(
        required=False,
        max_length=100,
        label="Numele conține",
        error_messages={"max_length": "Textul căutat are cel mult 100 de caractere."},
    )
    cod_model = forms.CharField(required=False, max_length=30, label="Codul modelului conține")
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
    )
    culoare = forms.ChoiceField(required=False, choices=[("", "oricare")] + Produs.Culoare.choices)
    incorporabil = forms.ChoiceField(required=False, label="Încorporabil", choices=[("", "oricare"), ("da", "da"), ("nu", "nu")])
    capacitate_min = forms.IntegerField(required=False, min_value=0, label="Capacitate minimă",
                                        error_messages={"min_value": "Capacitatea nu poate fi negativă."})
    garantie_min = forms.IntegerField(required=False, min_value=0, label="Garanție minimă (luni)",
                                      error_messages={"min_value": "Garanția nu poate fi negativă."})
    stoc_min = forms.IntegerField(required=False, min_value=0, label="Stoc minim (bucăți)",
                                  error_messages={"min_value": "Stocul nu poate fi negativ."})
    latime_max = forms.IntegerField(required=False, min_value=1, label="Lățime maximă (mm)",
                                    error_messages={"min_value": "Lățimea trebuie să fie pozitivă."})
    inaltime_max = forms.IntegerField(required=False, min_value=1, label="Înălțime maximă (mm)",
                                      error_messages={"min_value": "Înălțimea trebuie să fie pozitivă."})
    adancime_max = forms.IntegerField(required=False, min_value=1, label="Adâncime maximă (mm)",
                                      error_messages={"min_value": "Adâncimea trebuie să fie pozitivă."})
    adaugat_dupa = forms.DateField(required=False, label="Adăugat după", widget=forms.DateInput(attrs={"type": "date"}),
                                   error_messages={"invalid": "Data nu e validă."})
    # afișarea: câte produse pe pagină și pe câte coloane
    # opționale: dacă lipsesc din URL (de exemplu un link cu ?brand=3), se folosesc valorile implicite
    pe_pagina = forms.TypedChoiceField(
        label="Produse pe pagină", coerce=int, required=False, empty_value=None,
        choices=[(n, n) for n in PRODUSE_PE_PAGINA],
        error_messages={"invalid_choice": "Alegeți 6, 12, 18 sau 24 de produse pe pagină."},
    )
    coloane = forms.TypedChoiceField(
        label="Coloane", coerce=int, required=False, empty_value=None, choices=[(3, 3), (2, 2), (1, 1)],
        error_messages={"invalid_choice": "Alegeți 1, 2 sau 3 coloane."},
    )
    # valoarea anterioară a lui pe_pagina, ca să observăm când utilizatorul o schimbă
    pe_pagina_anterior = forms.IntegerField(required=False, widget=forms.HiddenInput)

    def __init__(self, *args, categorie=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.categorie_pagina = categorie
        if categorie is not None:
            # Pe pagina unei categorii: câmpul e setat la ea, ascuns și readonly
            self.fields["categorie"].widget = forms.HiddenInput(attrs={"readonly": True})
            self.fields["categorie"].initial = categorie.id

    # validările pe câmpuri (minim 3), cu mesajele noastre

    def clean_nume(self):
        nume = self.cleaned_data["nume"]
        if nume and not re.fullmatch(r"[^\W_][\w .-]*", nume):
            raise forms.ValidationError("Numele căutat poate conține doar litere, cifre, spații, punct și cratimă.")
        return nume

    def clean_cod_model(self):
        cod = self.cleaned_data["cod_model"]
        if cod and not re.fullmatch(r"[A-Za-z0-9-]+", cod):
            raise forms.ValidationError("Codul modelului conține doar litere, cifre și cratimă (de exemplu FR-BO).")
        return cod.upper()

    def clean_adaugat_dupa(self):
        data = self.cleaned_data["adaugat_dupa"]
        if data and data > date.today():
            raise forms.ValidationError("Data nu poate fi în viitor.")
        return data

    def clean(self):
        date_form = super().clean()
        pret_min, pret_max = date_form.get("pret_min"), date_form.get("pret_max")
        if pret_min is not None and pret_max is not None and pret_min > pret_max:
            self.add_error("pret_max", "Prețul maxim trebuie să fie cel puțin cât prețul minim.")
        return date_form


# ---------- Laboratorul 5, Task 4: adăugarea produselor cu ModelForm ----------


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
        if not re.fullmatch(r"[A-Z]{2}-[A-Z]{2}-\d{4}", cod):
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
        if date_form.get("incorporabil") and date_form.get("adancime") and date_form["adancime"] > 600:
            self.add_error("adancime", "Un aparat încorporabil are cel mult 600 mm adâncime, ca să încapă în mobilă.")
        return date_form


# ---------- Laboratorul 6: înregistrarea, login-ul, datele contului ----------


class CampuriProfil(forms.Form):
    """Câmpurile opționale din Profil, comune formularului de înregistrare și celui de editare."""

    strada = forms.CharField(label="Stradă", max_length=100, required=False)
    cod_postal = forms.CharField(label="Cod poștal", max_length=6, required=False, validators=[cod_postal_valid],
                                 error_messages={"max_length": "Codul poștal are exact 6 cifre."})
    ocupatie = forms.CharField(label="Ocupație", max_length=50, required=False)

    CAMPURI_PROFIL = ("strada", "cod_postal", "ocupatie")

    def pregateste_campurile_contului(self):
        """Câmpurile noi ale utilizatorului devin obligatorii în formular și primesc validările lor.
        (În model admit null, pentru superuserul creat cu createsuperuser.)"""
        for camp in ("first_name", "last_name", "email", "telefon", "data_nasterii", "judet"):
            self.fields[camp].required = True
            self.fields[camp].error_messages["required"] = "Câmpul este obligatoriu."
        self.fields["first_name"].label = "Prenume"
        self.fields["last_name"].label = "Nume"
        self.fields["first_name"].validators += [incepe_cu_majuscula, majuscula_dupa_separator]
        self.fields["last_name"].validators += [incepe_cu_majuscula, majuscula_dupa_separator]
        self.fields["telefon"].validators.append(telefon_valid)
        self.fields["data_nasterii"].widget = forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d")

    def clean_data_nasterii(self):
        data = self.cleaned_data["data_nasterii"]
        if data and not este_major(data):
            raise forms.ValidationError("Contul se poate face doar de la 18 ani.")
        return data

    def salveaza_profilul(self, utilizator):
        """Profilul se creează doar dacă e completat măcar un câmp; dacă există, se actualizează."""
        date_profil = {camp: self.cleaned_data.get(camp) or None for camp in self.CAMPURI_PROFIL}
        if hasattr(utilizator, "profil"):
            for camp, valoare in date_profil.items():
                setattr(utilizator.profil, camp, valoare)
            utilizator.profil.save()
        elif any(date_profil.values()):
            Profil.objects.create(utilizator=utilizator, **date_profil)


class InregistrareForm(CampuriProfil, UserCreationForm):
    """Înregistrarea (Cursul 6, slide-urile 23-25): câmpurile contului plus cele opționale din Profil."""

    class Meta(UserCreationForm.Meta):
        model = Utilizator
        fields = ("username", "first_name", "last_name", "email", "telefon", "data_nasterii", "judet")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pregateste_campurile_contului()

    def clean_email(self):
        email = self.cleaned_data["email"]
        if Utilizator.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Există deja un cont cu acest e-mail.")
        return email

    def save(self, commit=True):
        utilizator = super().save(commit=commit)
        if commit:
            self.salveaza_profilul(utilizator)
        return utilizator


class LoginForm(AuthenticationForm):
    """Login cu „ține-mă minte” (Cursul 6, slide 14)."""

    ramane_logat = forms.BooleanField(required=False, initial=False, label="Ține-mă logat o zi")
    error_messages = {
        "invalid_login": "Numele de utilizator sau parola sunt greșite.",
        "inactive": "Contul este dezactivat.",
    }


class EditareDateForm(CampuriProfil, forms.ModelForm):
    """Schimbarea datelor contului și ale profilului (Profilul se creează pe loc dacă lipsește)."""

    class Meta:
        model = Utilizator
        fields = ("first_name", "last_name", "email", "telefon", "data_nasterii", "judet")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pregateste_campurile_contului()
        profil = getattr(self.instance, "profil", None)
        if profil is not None:
            for camp in self.CAMPURI_PROFIL:
                self.initial[camp] = getattr(profil, camp)

    def clean_email(self):
        email = self.cleaned_data["email"]
        if Utilizator.objects.filter(email__iexact=email).exclude(id=self.instance.id).exists():
            raise forms.ValidationError("Există deja un cont cu acest e-mail.")
        return email

    def save(self, commit=True):
        utilizator = super().save(commit=commit)
        if commit:
            self.salveaza_profilul(utilizator)
        return utilizator
