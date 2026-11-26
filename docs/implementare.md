# Unde e implementată fiecare cerință

Fișierul și linia de început pentru fiecare cerință din laboratoarele 1-4. Când un rând are mai multe fișiere, liniile lor sunt despărțite cu `;`, în ordinea fișierelor.

| Etapă | Cerință | Fișier | Linia |
|---|---|---|---|
| Lab 1 | Aplicația în `INSTALLED_APPS` | `electrocasnice/settings.py` | 54 |
| Lab 1 | Aplicația montată la `/magazin/` | `electrocasnice/urls.py` | 9 |
| Lab 1 | Pagina principală cu descrierea | `magazin/templates/magazin/index.html` | 9 |
| Lab 1 | Data în română (`formateaza_data`, zilele și lunile) | `magazin/views.py` | 24, 37 |
| Lab 1 | Clasa `Accesare` | `magazin/views.py` | 50 |
| Lab 1 | `id` autoincrementat (`contor`) | `magazin/views.py` | 53, 56 |
| Lab 1 | `lista_parametri()` | `magazin/views.py` | 66 |
| Lab 1 | `string_url()` | `magazin/views.py` | 79 |
| Lab 1 | `pagina()` | `magazin/views.py` | 86 |
| Lab 1 | `calculeaza_data(format, ce)` | `magazin/views.py` | 92 |
| Lab 1 | `__str__()` | `magazin/views.py` | 103 |
| Lab 1 | Middleware pentru IP | `magazin/middleware.py` | 6, 20 |
| Lab 1 | O accesare la fiecare cerere, afișată în consolă | `magazin/middleware.py` | 24, 32 |
| Lab 1 | Middleware-ul înregistrat | `electrocasnice/settings.py` | 66 |
| Lab 1 | `/info` și `?data=zi` / `?data=timp` | `magazin/views.py`, `info.html` | 133; 11 |
| Lab 2 T1 | `/log` | `magazin/views.py` | 141 |
| Lab 2 T1 | `iduri` și `dubluri` | `magazin/views.py` | 148 |
| Lab 2 T1 | `ultimele` și mesajul "Exista doar k accesari" | `magazin/views.py` | 171 |
| Lab 2 T1 | `tabel=tot` / `tabel=id,url` | `magazin/views.py`, `log.html` | 186; 14 |
| Lab 2 T1 | Pagina cea mai / cea mai puțin accesată | `magazin/views.py` | 200 |
| Lab 2 T1 | `accesari=nr` / `accesari=detalii`, secțiunea Parametri | `magazin/templates/magazin/log.html` | 46, 53, 65 |
| Lab 2 T1 | Ruta `/accesare<id>` cu `re_path` | `magazin/urls.py`, `views.py` | 10; 218 |
| Lab 2 T2 | `baza.html` cu header, main, footer | `magazin/templates/magazin/baza.html` | 15, 93, 105 |
| Lab 2 T2 | Meniu cu submeniuri, `{% url %}` | `magazin/templates/magazin/baza.html` | 21 |
| Lab 2 T2 | Submeniu spre secțiuni din pagină | `magazin/templates/magazin/baza.html` | 25 |
| Lab 2 T2 | Meniu derulant | `magazin/static/css/nav.css` | 76, 118 |
| Lab 2 T2 | Imagine de fundal și reguli responsive | `magazin/static/css/nav.css` | 59, 245 |
| Lab 2 T2 | IP în footer | `magazin/templates/magazin/baza.html` | 107 |
| Lab 2 T2 | Dicționarul `FIRMA` | `electrocasnice/settings.py` | 159 |
| Lab 2 T2 | Context processor propriu | `magazin/ctx_processors.py`, `settings.py` | 7; 84 |
| Lab 2 T2 | Imagini cu `{% static %}` | `index.html`, `despre.html` | 11; 11 |
| Lab 2 T2 | `in_lucru.html` și view-urile lui | `magazin/views.py` | 234 |
| Lab 2 T3 | Diagrama | `docs/diagrama.drawio`, `docs/diagrama.png` | |
| Lab 3 T1 | Modelele (6) | `magazin/models.py` | 12, 67, 100, 135, 266, 311 |
| Lab 3 T1 | Câmpuri care admit null (10) | `magazin/models.py` | 26, 42, 75, 77, 81, 108, 114, 182, 190, 209 |
| Lab 3 T1 | Câmpuri unice (5) | `magazin/models.py` | 23, 72, 105, 162, 271 |
| Lab 3 T1 | `URLField` (`site_oficial`) | `magazin/models.py` | 76 |
| Lab 3 T1 | Ordonare implicită (5 modele) | `magazin/models.py` | 50, 86, 221, 287, 342 |
| Lab 3 T1 | `choices` (5 câmpuri) | `magazin/models.py` | 41, 181, 194, 335, 337 |
| Lab 3 T1 | `default` (9 câmpuri); `taguri` are și `blank=True` | `magazin/models.py` | 29, 35, 109, 194, 195, 196, 198, 205, 337 |
| Lab 3 T1 | `help_text` (11 câmpuri) | `magazin/models.py` | 30, 36, 44, 116, 163, 184, 192, 200, 207, 280, 333 |
| Lab 3 T1 | `DateTimeField` cu data adăugării (`auto_now_add`, ca în Cursul 3 slide 18); în admin e doar de citit | `magazin/models.py`; `magazin/admin.py` | 210; 122, 128 |
| Lab 3 T1 | Mesaje de eroare proprii (9 câmpuri: unic, URL invalid, lungime maximă, cifrele prețului, stoc negativ); adminul le afișează prin `AdminCuMesajeDinModel` | `magazin/models.py`; `magazin/admin.py` | 24, 73, 79, 106, 157, 164, 173, 199, 272; 35 |
| Lab 3 T1 | Constrângeri cu `models.Q` (10) | `magazin/models.py` | 52, 89, 124, 223, 228, 233, 238, 290, 295, 349 |
| Lab 3 T1 | Indexuri (6 câmpuri, unul GIN pe `taguri`) | `magazin/models.py` | 246-251, 304 |
| Lab 3 T1 | `ImageField` și `FileField` | `magazin/models.py` | 209, 336 |
| Lab 3 T1 | Vectorul `taguri` (`ArrayField`) | `magazin/models.py` | 203 |
| Lab 3 T1 | Entitatea slabă: `CASCADE` și `UniqueConstraint(produs, nr)` | `magazin/models.py` | 330, 344 |
| Lab 3 T2 | `creare_user.sql` | `creare_user.sql` | |
| Lab 3 T2 | `django.contrib.postgres` pentru `ArrayField` | `electrocasnice/settings.py` | 53 |
| Lab 3 T2 | `verbose_name_plural` | `magazin/models.py` | 49, 85, 121, 220, 286, 341 |
| Lab 3 T2 | `__str__` pentru listarea din admin | `magazin/models.py` | 59, 96, 131, 254, 307, 356 |
| Lab 3 T2 | Modelele înregistrate în admin | `magazin/admin.py` | 54, 71, 78, 85, 100, 195 |
| Lab 4 admin | Altă ordine a coloanelor (`list_display`) și a câmpurilor (`fieldsets`) | `magazin/admin.py` | 103, 126 |
| Lab 4 admin | Câmp din entitatea legată one-to-many | `magazin/admin.py` | 147, 197 |
| Lab 4 admin | `@admin.display` și `format_html` | `magazin/admin.py` | 60, 152 |
| Lab 4 admin | `search_fields` și `search_help_text` la toate modelele | `magazin/admin.py` | 56, 73, 80, 87, 114, 199 |
| Lab 4 admin | Ordonare după o coloană (preț crescător) | `magazin/admin.py` | 116 |
| Lab 4 admin | Filtre laterale | `magazin/admin.py` | 113 |
| Lab 4 admin | 5 rânduri pe pagină | `magazin/admin.py` | 117 |
| Lab 4 admin | Secțiuni în formular, una colapsabilă | `magazin/admin.py` | 126, 141 |
| Lab 4 admin | Titlul tab-ului, antetul, titlul paginii principale, "View site" | `magazin/admin.py` | 29-32 |
| Lab 4 admin | Culori, meniul din stânga, sigla din antet | `templates/admin/base_site.html` | 16-22, 26, 47 |
| Lab 4 admin | `templates/` în `DIRS`, ca să fie găsit `base_site.html` | `electrocasnice/settings.py` | 76 |
| Lab 4 admin | Acțiuni: export CSV, export JSON, stoc 0 | `magazin/admin.py` | 123, 158, 169, 188 |
| Lab 4 bonus | Scriptul cu comenzi `INSERT` | `magazin/management/commands/genereaza_produse.py` | 98, 128, 147, 154 |
| Lab 4 QS | Pagina cu toate produsele | `magazin/views.py`, `produse.html` | 377; 83 |
| Lab 4 QS | Chenarul produsului, cu imaginea implicită `imagine_indisponibila.svg` | `magazin/templates/magazin/produs_card.html` | 3, 5 |
| Lab 4 QS | `get_absolute_url()` | `magazin/models.py` | 62, 257 |
| Lab 4 QS | Pagina produsului și pagina de eroare | `magazin/views.py` | 390, 264 |
| Lab 4 QS | "Produse din aceeași categorie", K aleator | `magazin/views.py`, `produs.html` | 261, 400; 71 |
| Lab 4 QS | Sortare după coloană și sens | `magazin/views.py`, `produse.html` | 254, 314; 19 |
| Lab 4 QS | `stoc` și `taguri` | `magazin/models.py` | 197, 203 |
| Lab 4 QS | `STOC_MIN` și `PROD_PER_PAG` | `electrocasnice/settings.py` | 172, 174 |
| Lab 4 QS | Marcajul de stoc limitat | `magazin/models.py`, `stoc.html`, `produse.css` | 261; 4; 174 |
| Lab 4 QS | Tagurile ca linkuri care adaugă un filtru | `magazin/templatetags/magazin_taguri.py`, `produs_card.html`, `produs.html` | 18; 23; 42 |
| Lab 4 QS | Filtrare după toate tagurile active | `magazin/views.py` | 280 |
| Lab 4 QS | Tagurile active, cu "x" | `produse.html`, `magazin_taguri.py` | 73; 28 |
| Lab 4 QS | `Paginator` | `magazin/views.py` | 317, 319 |
| Lab 4 QS | "Pagina X din Y" sus și jos, linkuri care păstrează filtrele | `magazin/templates/magazin/paginare.html` | 5, 9 |
| Lab 4 QS | "Se afișează produsele între k și k+n" | `magazin/templates/magazin/produse.html` | 80 |
| Lab 4 QS | `/categorii/nume_categorie` | `magazin/urls.py`, `views.py` | 19; 381 |
| Lab 4 QS | Același template și cod refolosit (`lista_produse`) | `magazin/views.py` | 269 |
| Lab 4 QS | Meniul "Categorii" din baza de date, doar cu produse | `magazin/ctx_processors.py`, `baza.html` | 12; 45 |
| Lab 4 QS | Culoarea și sigla categoriei în afișaj | `produs_card.html`, `produse.html`, `produse.css` | 3, 9; 9, 10; 8, 104, 143 |
| Lab 4 QS | Numele categoriei e link spre pagina ei | `produs_card.html` | 8 |

## Laboratoarele 5 și 6

Liniile sunt cele din `studiu/lab5_6_detaliat.md` la data scrierii. Backup-ul: `backup.bat` (Lab 6, primul pas).

| Lab | Cerința | Unde |
|---|---|---|
| Lab 5 T1 | Setările mesajelor și stilul fiecărui tip | `electrocasnice/settings.py` 201, 209; `magazin/static/css/nav.css` 352, 361, 368, 375, 382; `magazin/templates/magazin/baza.html` 98 |
| Lab 5 T2 | Formularul de filtrare (forms.Form) pe produse și pe categorii | `magazin/forms.py` 224; `magazin/views.py` 283, 291; `magazin/templates/magazin/produse.html` 41 |
| Lab 5 T2 | Filtrele aplicate înainte de sortare și paginare | `magazin/views.py` 291, 314, 317; `magazin/templates/magazin/produse.html` 36 |
| Lab 5 T2 | Validările formularului de filtrare | `magazin/forms.py` 224, 295, 301, 307, 313 |
| Lab 5 T2 | Filtrul pe ForeignKey (brand) | `magazin/forms.py` 224, 248; `magazin/views.py` 353 |
| Lab 5 T2 | Produse pe pagină și avertismentul de repaginare | `magazin/forms.py` 273; `magazin/views.py` 296 |
| Lab 5 T2 | 1-3 coloane | `magazin/forms.py` 278; `magazin/templates/magazin/produse.html` 82; `magazin/static/css/produse.css` 290 |
| Lab 5 T2 | Categoria ascunsă, readonly, verificată la server | `magazin/forms.py` 290; `magazin/views.py` 341 |
| Lab 5 T2 | Resetarea cu confirmare | `magazin/templates/magazin/produse.html` 64; `magazin/views.py` 288 |
| Lab 5 T3 | ContactForm și view-ul contact | `magazin/forms.py` 29; `magazin/views.py` 474; `magazin/templates/magazin/contact.html` 11 |
| Lab 5 T3 | Departament, TipMesaj și legătura lor; dropdown dinamic | `magazin/models.py` 363, 392, 405; `magazin/migrations/0002_departamente_tipuri_mesaje.py` 19; `magazin/static/js/contact.js` 35 |
| Lab 5 T3 | Validatoarele comune (literă mare, separator, fără linkuri) | `magazin/validatori.py` 24, 30, 36; `magazin/forms.py` 35 |
| Lab 5 T3 | Validările generale (clean) | `magazin/forms.py` 29, 192 |
| Lab 5 T3 | Folderul Mesaje_nerezolvate, creat cu try | `magazin/views.py` 413, 416, 421 |
| Lab 5 T3 | Salvarea în JSON | `magazin/views.py` 447, 470 |
| Lab 5 T3 | Ruta /mesaje | `magazin/urls.py` 25; `magazin/views.py` 495; `magazin/templates/magazin/mesaje.html` 33 |
| Lab 5 T4 | ProdusForm (ModelForm) și view-ul adauga_produs | `magazin/forms.py` 324, 366; `magazin/views.py` 535; `magazin/urls.py` 17 |
| Lab 5 T4 | Câmpurile suplimentare și prețul calculat | `magazin/forms.py` 324, 338, 351; `magazin/views.py` 544 |
| Lab 5 T4 | Două validatoare externe în validators | `magazin/forms.py` 324, 334, 406; `magazin/validatori.py` 44, 50 |
| Lab 5 T4 | save(commit=False) | `magazin/views.py` 541, 545 |
| Lab 6 | Modelele noi și AUTH_USER_MODEL | `magazin/models.py` 434, 451, 467, 491, 518, 541, 564, 580; `electrocasnice/settings.py` 190 |
| Lab 6 | Înregistrarea, cu Profil doar dacă e completat | `magazin/forms.py` 439, 449, 462, 468, 479; `magazin/validatori.py` 56, 62; `magazin/views.py` 578 |
| Lab 6 | Login cu „ține-mă logat o zi”, logout | `magazin/forms.py` 503, 506; `magazin/views.py` 590, 597, 605; `magazin/templates/magazin/baza.html` 67, 72 |
| Lab 6 | Profilul din sesiune, schimbarea parolei și a datelor | `magazin/views.py` 559, 575, 612, 623, 628, 638; `magazin/forms.py` 513; `magazin/templates/magazin/profil.html` 11 |
