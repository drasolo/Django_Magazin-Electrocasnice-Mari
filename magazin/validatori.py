"""Funcții de validare și de calcul refolosite de mai multe formulare (Cursul 5, slide 22).

Validatoarele primesc valoarea câmpului și aruncă ValidationError cu mesajul nostru.
Se dau câmpurilor prin parametrul validators, în ordinea în care trebuie aplicate.
"""
import random
import re
from datetime import date

from django.core.exceptions import ValidationError

LITERE_MARI = "A-ZĂÂÎȘȚ"
LITERE = "A-Za-zĂÂÎȘȚăâîșț"


def cuvinte(text):
    """Cuvintele unui text: secvențe de litere și cifre, separate de orice altceva."""
    return re.findall(r"[^\W_]+", text)


# ---------- Validatoare (laboratorul 5, Task 3 și Task 4; laboratorul 6) ----------


def incepe_cu_majuscula(text):
    """Textul începe cu literă mare și conține doar litere, spații și cratimă."""
    if not re.fullmatch(rf"[{LITERE_MARI}][{LITERE} -]*", text):  # BP POST /magazin/contact: text=numele, prenumele sau subiectul (gol nu ajunge aici); 'ana' intră în if
        raise ValidationError("Textul trebuie să înceapă cu literă mare și să conțină doar litere, spații și cratimă.")


def majuscula_dupa_separator(text):
    """După un spațiu sau o cratimă urmează literă mare (Ana-Maria, nu Ana-maria)."""
    if re.search(rf"[ -][^{LITERE_MARI}]", text):
        raise ValidationError("După spațiu sau cratimă trebuie să urmeze o literă mare.")


def fara_linkuri(text):
    """Fără cuvinte care încep cu http:// sau https:// și fără șiruri de tipul cuv1.cuv2.cuv3."""
    if any(bucata.startswith(("http://", "https://")) for bucata in text.split()):  # BP POST /magazin/contact: text=subiectul sau mesajul; o bucată care începe cu http:// intră în if
        raise ValidationError("Textul nu poate conține linkuri (http:// sau https://).")
    if re.search(r"[^\W_]+(\.[^\W_]+){2,}", text):
        raise ValidationError("Textul nu poate conține adrese de forma cuvant1.cuvant2.cuvant3.")


def incepe_cu_litera_mare(text):
    """Doar prima literă contează (folosit la numele și la codul produsului)."""
    if not re.match(rf"[{LITERE_MARI}]", text):
        raise ValidationError("Textul trebuie să înceapă cu o literă mare.")


def fara_caractere_speciale(text):
    """Doar litere, cifre, spații, cratimă și punct (pentru numele produselor)."""
    if not re.fullmatch(rf"[{LITERE}0-9 .-]+", text):
        raise ValidationError("Numele poate conține doar litere, cifre, spații, cratimă și punct.")


def cod_oferta_valid(text):
    """Codul unei oferte: litere mari și cifre, de exemplu VARA25 (laboratorul 7)."""
    if not re.fullmatch(r"[A-Z0-9]+", text):
        raise ValidationError("Codul ofertei conține doar litere mari și cifre, de exemplu VARA25.")


def telefon_valid(text):
    """Telefon românesc: 07xxxxxxxx sau +407xxxxxxxx (laboratorul 6)."""
    if not re.fullmatch(r"(07|\+407)\d{8}", text):  # BP POST /magazin/inregistrare: text=telefonul scris; '0712345678' trece, '712345678' intră în if
        raise ValidationError("Telefonul are forma 07xxxxxxxx sau +407xxxxxxxx.")


def cod_postal_valid(text):
    """Codul poștal românesc are exact 6 cifre (laboratorul 6)."""
    if not re.fullmatch(r"\d{6}", text):
        raise ValidationError("Codul poștal are exact 6 cifre.")


# ---------- Vârsta și CNP-ul ----------


def varsta(data_nasterii, azi=None):
    """Vârsta în (ani, luni) împlinite. Cineva cu 34 de ani, 8 luni și 25 de zile are (34, 8)."""
    azi = azi or date.today()
    luni = (azi.year - data_nasterii.year) * 12 + (azi.month - data_nasterii.month)
    if azi.day < data_nasterii.day:
        luni -= 1  # luna curentă nu s-a împlinit încă
    return luni // 12, luni % 12


def este_major(data_nasterii):
    return varsta(data_nasterii)[0] >= 18


def major(data_nasterii):
    """Validator pentru data nașterii din formularele contului: titularul are cel puțin 18 ani (laboratorul 6)."""
    if not este_major(data_nasterii):
        raise ValidationError("Contul se poate face doar de la 18 ani.")


def data_din_cnp(cnp):
    """Data nașterii din CNP (cifrele 2-7, AALLZZ), sau None dacă nu e o dată reală.

    Prima cifră dă secolul: 1 și 2 pentru 1900-1999, 5 și 6 pentru 2000-2099.
    """
    secol = {"1": 1900, "2": 1900, "5": 2000, "6": 2000}.get(cnp[0])
    if secol is None:
        return None
    try:
        return date(secol + int(cnp[1:3]), int(cnp[3:5]), int(cnp[5:7]))
    except ValueError:
        return None


# ---------- Codul cererii de contact (algoritmul nostru) ----------
# "EM" + 7 cifre aleatoare + o cifră de control = suma celor 7 cifre modulo 10.
# De exemplu EM4821037 are suma 25, deci cifra de control e 5: EM48210375.


def genereaza_cod_cerere():
    cifre = [random.randint(0, 9) for _ in range(7)]
    return "EM" + "".join(map(str, cifre)) + str(sum(cifre) % 10)


def cod_cerere_valid(cod):
    if not re.fullmatch(r"EM\d{8}", cod):  # BP POST /magazin/contact: cod=câmpul ascuns cod_cerere, 'EM' + 8 cifre; ultima = suma primelor 7 % 10
        return False
    cifre = [int(c) for c in cod[2:9]]
    return sum(cifre) % 10 == int(cod[9])
