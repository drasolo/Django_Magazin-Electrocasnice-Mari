# Texte pentru Doc: Laboratorul 5

Două secțiuni cerute de fișa Laboratorului 5, de lipit în Google Doc.

---

## Mesaje

Site-ul folosește framework-ul de mesaje din Django. Un mesaj apare o singură dată, sus pe pagina următoare, iar fiecare tip are stilul lui (culoare, chenar, icon).

**success**: confirmă o acțiune reușită, ca utilizatorul să știe că nu trebuie să o repete.
- După trimiterea formularului de contact: mesajul a ajuns la departament.
- După adăugarea unui produs: produsul există, cu prețul de vânzare calculat.
- După crearea contului, după schimbarea parolei și după actualizarea datelor.

**error**: acțiunea nu s-a făcut, iar utilizatorul trebuie să corecteze ceva.
- Formularul de contact are câmpuri greșite: mesajul nu a fost trimis.
- Filtrele produselor au erori, deci se arată toate produsele.
- Categoria din filtru a fost modificată (de exemplu din Developer Tools): se ignoră.
- Parola nu a fost schimbată.

**warning**: acțiunea s-a făcut, dar are o consecință de care utilizatorul trebuie să știe.
- Schimbarea numărului de produse pe pagină: poate sări peste produse sau le poate revedea.
- Profilul necompletat: adresa lipsește, deci comenzile vor cere adresa de fiecare dată.

**info**: informații utile, fără nimic de corectat.
- La deschiderea formularului de adăugare a produselor: prețul de vânzare nu se scrie, se calculează.
- După resetarea filtrelor: se văd din nou toate produsele.
- După logout.

**debug**: detalii pentru dezvoltator, afișate doar pentru că `MESSAGE_LEVEL` e `DEBUG` în `settings.py`.
- Câte produse au rămas după filtrare.
- În ce fișier s-a salvat mesajul de contact.

---

## Formularul de adăugare a produselor (ModelForm)

Formularul `ProdusForm` (în `magazin/forms.py`) extinde `ModelForm` și are `Meta.model = Produs`. Pagina e `/magazin/produse/adauga`.

**Inputuri care corespund coloanelor din tabel:** `nume`, `cod_model`, `categorie`, `brand`, `clasa_energetica`, `latime`, `inaltime`, `adancime`, `culoare`, `incorporabil`, `garantie_luni`, `stoc`.

**Coloane care nu au input:** `pret` (se calculează), `data_adaugare` (se pune automat la salvare), plus cele opționale `capacitate`, `taguri`, `imagine` și serviciile, care se completează din admin.

**Inputuri suplimentare (nu sunt coloane):**
- `pret_achizitie`: cât plătește magazinul furnizorului;
- `adaos_procent`: adaosul comercial, între 5% și 200%.

**Coloana calculată:** `pret = pret_achizitie × (1 + adaos_procent / 100)`, rotunjit la bani. Formularul se salvează întâi cu `commit=False`, se completează prețul, apoi se salvează produsul.

**Validarea pe tot formularul:** câmpurile `incorporabil` și `adancime`. Un aparat încorporabil are cel mult 600 mm adâncime, ca să încapă în mobilă.

**Alte validări:**
- `cod_model` are forma XX-YY-1234;
- prețul de achiziție e mai mare decât 0;
- adaosul e între 5% și 200%;
- `nume` trece prin două funcții externe, în ordinea din `validators`: `incepe_cu_litera_mare`, apoi `fara_caractere_speciale`. Prima e folosită și la `cod_model`.
