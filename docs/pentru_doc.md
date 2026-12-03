# Pachetul pentru Doc

Fișier generat din cod; nu se editează de mână. Textele se lipesc în Google Doc, la laboratorul lor. Liniile din liste sunt cele din codul actual.

## Ce faci tu în Doc

1. Partajează Doc-ul cu linkul („Oricine are linkul poate vedea”) și pune linkul în sheet-ul de prezență, în locul lui „wip”.
2. La Laboratorul 2, înlocuiește cele patru pasaje cu `tehnologii` cu textele de mai jos (atributul se numește acum `taguri`).
3. Lipește notele și capitolele fiecărui laborator la etapa lor, cu imaginile diagramelor din `docs/`.
4. Înlocuiește bibliografia cu cea de la final (imaginile produselor și sursele lor).
5. Lista paginilor din secțiunea „Conținut” e din Laboratorul 1: Produse, Contact și Promoții nu mai sunt „în lucru”. Actualizeaz-o dacă vrei ca Doc-ul să arate starea de acum.
6. Lista „cerință → fișier → linie” de la fiecare laborator e opțională în Doc; la prezentare o ai oricum în `docs/implementare.md`.

## Laboratorul 1

### Notă: metoda calculeaza_data() și secțiunea „Data și ora” (cerința 1.13)

Fișa Lab 1 cere ca `calculeaza_data()` să întoarcă stringul HTML al secțiunii, concatenat la textul paginii. Fișa Lab 2 (Task 2) cere apoi ca /info să folosească un template care extinde `baza.html`. De aceea HTML-ul secțiunii („Data și ora”, cu titlul și paragraful) e acum în `info.html`, iar `calculeaza_data(format, ce)` întoarce doar textul datei: data și ora, doar data (`ce="zi"`) sau doar ora (`ce="timp"`). Parametrul `ce` e opțional, cu valoarea implicită șir vid, cum cere fișa.

### Cerință → fișier → linie

**Laboratorul 1**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 1.1 | Temă comercială dintr-o categorie restrânsă | tema: magazin de electrocasnice mari | Lab 1 | /magazin/ |  |
| 1.2 | Google Doc „Nume Prenume Grupa”, cu subtitlul temei, descriere, share cu link și linkul în sheet | Google Doc și sheet-ul de prezență | Lab 1 |  | ⚠️ share-ul și linkul în sheet le face studentul (acum în sheet scrie „wip”) |
| 1.3 | Django instalat cu pip, în mediu virtual | `requirements.txt` 1; `.venv` | Curs 1 |  |  |
| 1.4 | Proiect nou și aplicație cu nume potrivit temei; toate paginile în aplicație | `electrocasnice/settings.py` 54; `electrocasnice/urls.py` 10, 12; `views.py` 155, 157 | Curs 1, slide 23 (include); Curs 3, slide 4 (INSTALLED_APPS); Curs 5 (redirect) | /magazin/ |  |
| 1.5 | Pagina principală cu descrierea; /info cu titlul „Informații despre server” în tab și ca h1 | `views.py` 160; `index.html` 19; `info.html` 3, 6 | Lab 1; Curs 2, slide 14 (extends, block) | /magazin/info |  |
| 1.6 | Secțiunea „Data și ora” cu data serverului în română: „Joi, 2 Octombrie 2025” | `views.py` 59, 60, 67, 72, 82; `info.html` 9 | Lab 1; Curs 3, slide 20 (strftime) | /magazin/info |  |
| 1.7 | Clasa Accesare: id autoincrementat, ip_client, url, parametri (implicit dicționar vid), data | `views.py` 85, 88, 90, 92, 98, 99; `middleware.py` 25 | Lab 1 | /magazin/log?tabel=tot |  |
| 1.8 | lista_parametri(): listă de tupluri (nume, valoare), None dacă nu e setat | `views.py` 85, 101, 107 | Lab 1 | /magazin/accesare1 |  |
| 1.9 | string_url() (URL-ul cu query string) și pagina() (doar pagina, / sau /info) | `views.py` 85, 114, 119, 121, 125 | Lab 1 | /magazin/accesare1 | peste curs: urlencode(doseq=True) refă query string-ul din dicționar; urlsplit și removeprefix scot domeniul și prefixul aplicației |
| 1.10 | calculeaza_data(format): text în română, formatul implicit cel cerut, fără cod duplicat; data din /info prin Accesare | `views.py` 85, 127, 136, 165, 173 | Lab 1 | /magazin/info |  |
| 1.11 | Middleware pentru IP-ul utilizatorilor | `middleware.py` 6, 20; `electrocasnice/settings.py` 66 | Lab 1 (get_ip); Curs 1, slide-urile 32-34 | /magazin/ |  |
| 1.12 | __str__(): „camp: valoare” cu metodele de mai sus, plus id și IP; afișat în consolă la fiecare accesare | `views.py` 85, 138; `middleware.py` 32; fereastra neagră a serverului | Lab 1 |  |  |
| 1.13 | /info?data=zi doar data, ?data=timp doar ora, prin calculeaza_data(); parametru opțional, implicit șir vid | `views.py` 85, 127, 132, 171 | Lab 1 | /magazin/info?data=zi | notă în Doc: Lab 1 cere ca metoda să întoarcă HTML-ul secțiunii; Lab 2 cere ca /info să folosească un template care extinde baza.html, deci HTML-ul secțiunii e în info.html, iar metoda întoarce textul datei |

## Laboratorul 2

### Textul corectat: `tehnologii` devine `taguri`

Laboratorul 4 cere ca atributul vector să fie un `ArrayField` numit `taguri`, așa că atributul `tehnologii` din diagrama de la Laboratorul 2 s-a redenumit. În Doc se înlocuiesc patru pasaje:

**În „Entități”, la Produs:**

> **Produs** este aparatul vândut. Atribute: nume, cod_model (unic), pret, clasa_energetica, latime, inaltime, adancime, capacitate, culoare, incorporabil, garantie_luni, stoc, taguri, imagine, data_adaugare.

**În „Tipuri de atribute”, ultimul rând:**

> vector (valori multiple): taguri

**Secțiunea „Atributul cu valori multiple”:**

> taguri este lista etichetelor unui produs, de exemplu Inverter, NoFrost, abur sau WiFi. Un produs poate avea oricâte. În baza de date PostgreSQL este un câmp ArrayField, iar pe pagina produselor fiecare tag e un link care arată produsele cu același tag.

**În „Forma normală 3”, ultima propoziție:**

> Singura abatere este atributul vector taguri, permis de cerință.


### Cerință → fișier → linie

**Laboratorul 2, Task 1**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.1.1 | /log afișează toate cererile (inclusiv /log) | `views.py` 212; `log.html` 13 | Lab 2 | /magazin/log |  |
| 2.1.2 | ?ultimele=n: ultimele n; eroare dacă nu e număr; peste numărul de accesări: toate și „Exista doar k accesari fata de n accesari cerute” | `views.py` 212, 239, 241, 246; `log.html` 38 | Lab 2 | /magazin/log?ultimele=999 |  |
| 2.1.3 | ?accesari=nr: secțiune cu numărul de accesări de la pornirea serverului | `views.py` 279; `log.html` 46 | Lab 2 | /magazin/log?accesari=nr |  |
| 2.1.4 | iduri (repetabil, separat prin virgulă) și dubluri (implicit false): iduri=2,3&iduri=5&iduri=4,2,1 dă 2,3,5,4,1 | `views.py` 190, 194, 212, 224, 227 | Lab 2 | /magazin/log?iduri=2,3&iduri=5&iduri=4,2,1 |  |
| 2.1.5 | ?accesari=detalii: listă neordonată cu data și ora fiecărei accesări | `views.py` 280; `log.html` 53 | Lab 2 | /magazin/log?accesari=detalii |  |
| 2.1.6 | Secțiunea „Parametri”: câți parametri și numele lor | `views.py` 282; `log.html` 65 | Lab 2 | /magazin/log?ultimele=3&accesari=nr |  |
| 2.1.7 | ?tabel=tot (toate proprietățile) sau ?tabel=id,url (doar coloanele cerute) | `views.py` 181, 212, 255; `log.html` 15 | Lab 2 | /magazin/log?tabel=id,url |  |
| 2.1.8 | Încă două pagini, /istoric și /despre | `urls.py` 11, 12 | Lab 2 | /magazin/istoric |  |
| 2.1.9 | Sub listă sau tabel: pagina cea mai puțin accesată și cea mai accesată | `views.py` 204, 209, 212, 268, 283, 284; `log.html` 42 | Lab 2 | /magazin/log | peste curs: ruta.pattern: fiecare path() din urlpatterns își ține calea în atributul pattern; lista paginilor se face din urls.py, ca o pagină nouă să intre singură în socoteală |
| 2.1.10 | /accesare[id] cu re_path, cu toate informațiile accesării | `urls.py` 10; `views.py` 288, 290, 297 | Curs 2, slide-urile 6-7 (re_path) | /magazin/accesare1 | peste curs: raise Http404 dă pagina 404 a lui Django pentru un id de accesare care nu există; cursul pomenește doar codul 404 (Curs 1) și „trimiterea unei pagini 404” (Curs 4, slide 27), fără construcție |

**Laboratorul 2, Task 2**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.2.1 | Secțiunea „Conținut” în Doc: paginile site-ului cu descriere (principala, despre, istoric, produse, contact, cos_virtual și încă două) | Google Doc, secțiunea „Conținut” | Lab 2 |  |  |
| 2.2.2 | baza.html cu header, main și footer | `baza.html` 15, 97, 109 | Curs 2, slide 14 (moștenirea template-urilor) | /magazin/ |  |
| 2.2.3 | Template pentru pagina principală care extinde baza, cu conținutul din Lab 1 | `index.html` 1 | Curs 2, slide 14 | /magazin/ |  |
| 2.2.4 | Meniu cu submeniuri spre toate paginile din Doc, un submeniu spre secțiuni de pagină, linkuri cu {% url %} | `baza.html` 21, 26 | Curs 2, slide 15 ({% url %}) | /magazin/ |  |
| 2.2.5 | nav.css în static: meniu derulant și alte reguli (fundal, responsive) | `static/css/nav.css` 118, 59, 245, 316 | Curs 2, slide-urile 18-21 (fișierele statice) | /magazin/ |  |
| 2.2.6 | Footer: IP-ul utilizatorului, prin middleware | `baza.html` 111 | Curs 1, slide-urile 32-34 | /magazin/ |  |
| 2.2.7 | Footer: copyright și datele firmei prin context processor propriu, din dicționarul FIRMA din settings | `ctx_processors.py` 6; `electrocasnice/settings.py` 84, 161, 166, 167; `baza.html` 117 | Curs 2, slide-urile 23-28 (context processors) | /magazin/ |  |
| 2.2.8 | /info, /log, /despre și celelalte extind baza.html | `info.html` 1; `log.html` 1; `despre.html` 1 | Curs 2, slide 14 | /magazin/despre |  |
| 2.2.9 | Câte o imagine în principală și în despre, din static, cu {% static %}; static împărțit pe subfoldere | `index.html` 21; `despre.html` 11 | Curs 2, slide 19 ({% static %}) | /magazin/despre |  |
| 2.2.10 | in_lucru.html extinde baza, cu titlul „In lucru” și un paragraf | `in_lucru.html` 1, 6 | Curs 2, slide 14 | /magazin/cos_virtual |  |
| 2.2.11 | Linkurile din meniu încă neimplementate au un view care randează in_lucru.html | `views.py` 313, 318, 323 | Lab 2 | /magazin/servicii |  |

**Laboratorul 2, Task 3**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.3.1 | Diagrama bazei: 5-8 entități, produs cu minim 7 atribute, categorie cu nume/descriere/culoare/siglă, 1-n și n-n, 6 tipuri de atribute, un vector, o entitate slabă, FN3 | `docs/diagrama.png`, `docs/diagrama.drawio`; secțiunea din Doc | Lab 2 |  |  |

## Laboratorul 3

### Cerință → fișier → linie

**Laboratorul 3, Task 1**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.1.1 | Modelele din diagramă | `models.py` 11, 66, 99, 134, 263, 308, 327, 341 | Curs 3, slide-urile 10-44 | /admin/ |  |
| 3.1.2 | [5%] Minim 5 câmpuri care admit null | `models.py` 25, 41, 74, 76, 80, 89, 107, 113, 181, 189, 208, 238, 368, 374, 439, 440, 441, 444, 447, 450, 453, 457, 468, 469, 470, 518, 558, 581, 668 | Curs 3, slide 12 | /admin/magazin/produs/add/ |  |
| 3.1.3 | [5%] Minim un câmp unic, altul decât id | `models.py` 22, 71, 104, 161, 268, 365, 394, 597 | Curs 3, slide 13 | /admin/magazin/categorie/add/ |  |
| 3.1.4 | [5%] Minim un EmailField, URLField sau SlugField | `models.py` 75 | Curs 3, slide 24 | /admin/magazin/brand/add/ |  |
| 3.1.5 | [5%] Ordonare implicită la minim 2 modele | `models.py` 49, 85, 220, 284, 339, 383, 407, 525, 564, 587, 632, 654, 674 | Curs 3, slide 33 (Meta.ordering) | /admin/magazin/brand/ |  |
| 3.1.6 | [10%] Minim un câmp cu choices | `models.py` 40, 180 | Curs 3, slide-urile 29-30 | /admin/magazin/produs/add/ |  |
| 3.1.7 | [10%] Minim 4 câmpuri cu default, unul admite loc liber în formularul din admin | `models.py` 28, 193, 204 | Curs 3, slide 14 | /admin/magazin/produs/add/ |  |
| 3.1.8 | [5%] Minim 5 câmpuri cu help_text (arăți unde se afișează) | `models.py` 29, 35, 43, 115, 162, 183, 191, 199, 206, 277, 330, 399, 557 | Curs 3, slide 26 | /admin/magazin/produs/add/ |  |
| 3.1.9 | [5%] Minim un DateTimeField cu valoarea implicită data adăugării | `models.py` 134, 209; `admin.py` 129 | Curs 3, slide 18 (auto_now_add) | /admin/magazin/produs/ |  |
| 3.1.10 | [10%] Mesaje de eroare proprii în minim 5 câmpuri | `models.py` 23, 72, 78, 105, 156, 163, 172, 198, 269, 366, 395, 598; `admin.py` 42 | Curs 3, slide-urile 14-15 (error_messages) | /admin/magazin/brand/add/ | peste curs: AdminCuMesajeDinModel face ca mesajele din model să apară și în formularele din admin (decizia 0001) |
| 3.1.11 | [25%] Minim 5 constrângeri cu models.Q | `models.py` 52, 89, 124, 223, 228, 233, 238, 288, 293, 347, 410, 494, 544, 567, 608 | Curs 3, slide-urile 36 și 41 (CheckConstraint cu Q) | /admin/magazin/produs/add/ |  |
| 3.1.12 | [10%] Minim 4 câmpuri indexate | `models.py` 245, 246, 247, 301, 675; pgAdmin: indexurile tabelelor | Curs 3, slide-urile 37-38 (Meta.indexes) |  |  |
| 3.1.13 | [5%] Minim un ImageField sau FileField | `models.py` 208, 333 | Curs 3, slide-urile 19-23 | /admin/magazin/produs/add/ |  |

**Laboratorul 3, Task 2**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.2.1 | Baza de date și un user nou, creat cu comenzile din creare_user.sql | `creare_user.sql` 14; `electrocasnice/settings.py` 101; pgAdmin | Lab 3 |  |  |
| 3.2.2 | Superuser nou și logare în admin | contul `admin` (createsuperuser) | Curs 3 | /admin/ |  |
| 3.2.3 | Minim 10 produse și minim 5 rânduri în celelalte tabele, introduse din admin | `admin.py` 92, 96, 107, 126; baza de date; `date/backup.sql` | Lab 3 | /admin/magazin/produs/ | peste curs: filter_horizontal afișează două liste cu căutare pentru a alege produsele unei promoții și serviciile unui produs |
| 3.2.4 | Numele la plural corecte | `models.py` 48, 84, 120, 219, 283, 338, 382, 406, 461, 474, 491, 524, 540, 563, 586, 605, 631, 653, 673 | Curs 3, slide 33 (verbose_name_plural) | /admin/ |  |
| 3.2.5 | Afișare relevantă în admin (__str__) pentru fiecare model | `models.py` 58, 95, 130, 251, 304, 353, 385, 416, 476, 500, 527, 550, 573, 589, 614, 634, 656, 677; `admin.py` 60, 77, 84, 91, 106, 182, 194, 201, 212, 277, 284, 297, 306, 313, 320, 330, 338, 346 | Curs 3, slide 39 (__str__) | /admin/magazin/promotie/ |  |

**Laboratorul 3, Task 3**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.3.1 | Proiectul pe GitHub, linkul în tabel, câte un commit pe etapă, cu -m | GitHub; `git log` | Lab 3 |  |  |

## Laboratorul 4

### Cerință → fișier → linie

**Laboratorul 4, Task admin**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.1.1 | Altă ordine a coloanelor la minim un model; o caracteristică a entității legate 1-n | `admin.py` 107, 110, 117, 154 | Curs 4, slide 3 (list_display, notația cu __) | /admin/magazin/produs/ |  |
| 4.1.2 | @admin.display și format_html: o coloană formatată | `admin.py` 11, 159, 67 | Curs 4, slide 6 | /admin/magazin/produs/ |  |
| 4.1.3 | Câmp de căutare după două câmpuri la fiecare model, cu search_help_text | `admin.py` 63, 80, 87, 94, 121, 187, 197, 204, 219, 280, 288, 301, 309, 316, 323, 334, 341, 349, 64, 81, 88, 95, 122, 188, 198, 205, 220, 281, 289, 302, 310, 317, 324, 335, 342, 350 | Curs 4, slide 4 | /admin/magazin/produs/?q=bosch |  |
| 4.1.4 | La un model, ordonare crescătoare sau descrescătoare după o coloană aleasă | `admin.py` 123 | Curs 4, slide 4 (ordering) | /admin/magazin/produs/ |  |
| 4.1.5 | Filtre laterale la minim un model | `admin.py` 120, 287, 300, 333 | Curs 4, slide 3 (list_filter) | /admin/magazin/produs/ |  |
| 4.1.6 | 5 itemi pe pagină la un tabel cu mai mult de 5 intrări | `admin.py` 124 | Curs 4, slide 4 (list_per_page) | /admin/magazin/produs/ |  |
| 4.1.7 | Formular în minim 2 secțiuni, una colapsabilă (doar câmpuri opționale) | `admin.py` 107, 133, 148 | Curs 4, slide 11 (fieldsets) | /admin/magazin/produs/add/ |  |
| 4.1.8 | Titlul tab-ului, textul din antet, titlul paginii principale, „View site” spre aplicație | `admin.py` 36, 37, 38, 39 | Curs 4, slide 15 | /admin/ |  |
| 4.1.9 | Stilizarea adminului: fundalul paginii, al meniului, sigla din header, rândul selectat, breadcrumbs | `templates/admin/base_site.html` 20, 22, 21, 51; `electrocasnice/settings.py` 76 | Curs 4, slide 17 (base_site.html) | /admin/ |  |
| 4.1.10 | Minim 2 acțiuni la un model (export CSV sau JSON, actualizarea unui câmp) | `admin.py` 107, 130, 165, 176 | Curs 4, slide 9 (actions) | /admin/magazin/produs/ |  |

**Laboratorul 4, Task bonus**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.2.1 | Bonus: script care generează INSERT-uri cu date aleatoare, dar valide, pentru produse | `management/commands/genereaza_produse.py` 116, 128, 154; `python manage.py genereaza_produse`; `date/produse_generate.sql` | Curs 5, slide 36 (comenzi manage.py) |  | peste curs: BaseCommand: comanda proprie pentru manage.py |

**Laboratorul 4, Task QuerySets**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.3.1 | Namespacing: template-urile în templates/magazin/, render("magazin/sablon.html") | `views.py` 162 | Curs 2, slide 9 | /magazin/ |  |
| 4.3.2 | Pagina cu toate produsele: chenar, nume, câteva specificații, imagine (implicit „imagine indisponibilă”), categoria | `views.py` 425; `produs_card.html` 5, 13 | Curs 4, slide-urile 19-23 (QuerySet) | /magazin/produse |  |
| 4.3.3 | Link în nume spre pagina produsului (get_absolute_url); pagină de eroare pentru produs inexistent | `models.py` 256; `views.py` 440, 445, 340, 344; `produs.html` 11 | Curs 4, slide 27 (DoesNotExist) | /magazin/produse/1 | peste curs: render(..., status=404) trimite pagina de eroare cu codul 404; cursul pomenește codul 404, dar nu argumentul status al lui render |
| 4.3.4 | „Produse din aceeași categorie”: K aleatoare (nume, imagine, preț), click duce la produs | `electrocasnice/settings.py` 178; `views.py` 463; `produs.html` 70 | Curs 4, slide 22 (order_by("?")) | /magazin/produse/1 |  |
| 4.3.5 | Parametru de sortare a/d și parametru pentru coloană (o singură coloană) | `views.py` 332, 388, 392; `produse.html` 21 | Curs 4, slide 22 (order_by) | /magazin/produse?coloana=pret&sort=d |  |
| 4.3.6 | stoc și taguri (ArrayField); STOC_MIN în setări; produsele cu stoc limitat marcate | `models.py` 196, 202, 258; `electrocasnice/settings.py` 53, 174; `stoc.html` 4 | Curs 3, slide 44 (ArrayField) | /magazin/produse?coloana=stoc&sort=a |  |
| 4.3.7 | Tagurile ca linkuri (în listă și în pagina produsului); click adaugă un parametru în URL | `templatetags/magazin_taguri.py` 18; `produs_card.html` 23 | Lab 4 | /magazin/produse?tag=NoFrost | peste curs: tagul simplu adauga_tag construiește linkul cu tagul în plus, păstrând restul parametrilor |
| 4.3.8 | Filtrare după mai multe taguri (toate cele active); tagurile active deasupra, cu „x” | `views.py` 517; `produse.html` 70; `templatetags/magazin_taguri.py` 28 | Curs 4, slide 21 (__contains) | /magazin/produse?tag=NoFrost&tag=Inverter | peste curs: tagul simplu scoate_tag face linkul fără tagul pe care s-a dat „x” |
| 4.3.9 | Paginator cu PROD_PER_PAG; „pagina X din Y” sus și jos; anterior/următor; „Se afișează produsele între k și k+n din x”; linkurile păstrează sortarea și filtrarea | `views.py` 400, 404, 405, 407; `electrocasnice/settings.py` 176; `paginare.html` 1, 5, 9; `produse.html` 77 | Curs 4, slide-urile 29-31 (Paginator, page, EmptyPage, PageNotAnInteger) | /magazin/produse?coloana=pret&sort=d&pagina=2 | peste curs: {% querystring %} schimbă doar parametrul pagina și îi păstrează pe ceilalți |
| 4.3.10 | /categorii/nume_categorie: produsele categoriei, același template, detalii despre categorie | `urls.py` 19; `views.py` 430, 437; `produse.html` 9 | Lab 4 | /magazin/categorii/Frigidere |  |
| 4.3.11 | Meniul „Categorii” generat din tabel, doar categoriile cu produse | `ctx_processors.py` 11, 14; `baza.html` 46 | Curs 2, slide-urile 23-28 (context processors); Curs 3, slide 35 (__isnull) | /magazin/ | peste curs: distinct() scoate categoria repetată: filtrul pe relația inversă dă câte un rând pentru fiecare produs al ei |
| 4.3.12 | Culoarea și iconul categoriei din baza de date, vizibile în afișarea produselor | `produs_card.html` 3, 9; `static/css/produse.css` 143 | Lab 4 | /magazin/produse |  |
| 4.3.13 | Pagina categoriei cu culoarea și iconul; paginare, sortare și taguri doar în categorie; categoria din produs e link spre ea | `produse.html` 9; `views.py` 347; `produs_card.html` 8 | Lab 4 | /magazin/categorii/Frigidere?coloana=pret&sort=a |  |

## Laboratorul 5

Două secțiuni cerute de fișa Laboratorului 5, de lipit în Google Doc.

---

### Mesaje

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

### Formularul de adăugare a produselor (ModelForm)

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

### Notă: fișierul JSON al unui mesaj de contact (cerințele 5.3.24 și 5.3.29)

Fiecare câmp al formularului devine o proprietate în JSON, cu numele câmpului, mai puțin confirmarea e-mailului. Două proprietăți diferă de numele câmpurilor, pentru că așa cer celelalte subpuncte ale fișei: în locul datei nașterii se salvează vârsta (proprietatea `varsta`, de exemplu „34 ani și 8 luni”), iar textul mesajului e salvat ca HTML (`mesaj`). Imaginile (`imagine1`, `imagine2`, `imagine3`) se salvează ca fișiere lângă JSON, iar proprietatea are numele fișierului sau `null` dacă imaginea lipsește. În plus apar `urgent`, `ip`, `data_sosire` și `ora_sosire`.

### Cerință → fișier → linie

**Laboratorul 5, Task 1: mesajele**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.1.1 | Fiecare tip de mesaj de minim 2 ori, justificat în Doc | `views.py` 360, 366, 377, 379, 383, 619, 621, 622, 625, 711, 715, 754, 760, 818, 830, 842, 844, 859, 941, 963, 994, 1012, 1021, 1024 | Curs 5, slide-urile 3-7 (setările, inclusiv `MESSAGE_LEVEL` pe slide-ul 4, `messages.add_message`, afișarea în template, redirect cu mesaje) | /magazin/contact |  |
| 5.1.2 | Stil CSS propriu pentru fiecare tip | `electrocasnice/settings.py` 195, 203; `static/css/nav.css` 352, 361, 368, 375, 382; `baza.html` 102 | Curs 5, slide 6 (`message.tags` în template) | /magazin/contact |  |

**Laboratorul 5, Task 2: filtrarea produselor**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.2.1 | Filtre pentru toate câmpurile, cu forms.Form, pe ambele pagini | `forms.py` 34, 107, 136, 142; `views.py` 355, 368, 480, 517; `produse.html` 20 | Curs 5, slide-urile 9-13 (clasa Form, view cu formular, afișarea în template) | /magazin/produse?pret_min=1000&pret_max=3000 | peste curs: MultipleChoiceField cu CheckboxSelectMultiple: tagurile (ArrayField) se aleg ca o listă de căsuțe, câte una pentru fiecare tag existent |
| 5.2.2 | Produsele filtrate, mesaj dacă nu există | `views.py` 480; `produse.html` 87 | Curs 5, slide-urile 11-12; filtrele pe QuerySet din Lab 4 | /magazin/produse?nume=Inexistent |  |
| 5.2.3 | Tot ce mergea înainte merge în continuare | `views.py` 368, 397, 400; `produse.html` 24, 70; `paginare.html` 1, 5, 9 | Lab 4 (paginare, sortare, taguri) | /magazin/produse?coloana=pret&sort=d&pret_min=500&pagina=2 |  |
| 5.2.4 | Widgetul potrivit tipului de câmp | `forms.py` 34, 60, 64, 101, 112, 116, 117 | Curs 5, slide 10 și 16 (widget) și 21 (proprietățile câmpurilor) | /magazin/produse |  |
| 5.2.5 | Minim 3 validări pe câmpuri, cu mesaje proprii | `forms.py` 34, 150, 156, 166, 172 | Curs 5, slide-urile 16-19 (validarea, `clean_<camp>`, erorile în template) | /magazin/produse?nume=%3F%3F&adaugat_dupa=2099-01-01&pret_min=5&pret_max=1 |  |
| 5.2.6 | Un filtru pe un ForeignKey | `forms.py` 34, 60; `views.py` 493 | Curs 5, slide 9; relațiile din Lab 3 | /magazin/produse?brand=1 |  |
| 5.2.7 | Produse pe pagină, cu avertisment la repaginare | `forms.py` 34, 122, 131; `views.py` 372, 377 | Curs 5, slide-urile 3-7 (mesaje) | /magazin/produse?pe_pagina=12&pe_pagina_anterior=6 |  |
| 5.2.8 | 1, 2 sau 3 coloane; grid complet | `forms.py` 34, 126; `views.py` 374; `produse.html` 79; `static/css/produse.css` 290 | Curs 5, slide 9 (ChoiceField) | /magazin/produse?coloane=2 |  |
| 5.2.9 | Categoria: setată, ascunsă, readonly, verificată la server | `forms.py` 145; `views.py` 347, 365, 366 | Curs 5, slide 10 (widget); câmpurile ascunse din `produse.html` | /magazin/categorii/Frigidere?categorie=999999 |  |
| 5.2.10 | Reset cu confirmare | `produse.html` 60; `views.py` 360 | HTML/JS simplu | /magazin/produse?resetat=1 |  |

**Laboratorul 5, Task 3: pagina de contact**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.3.0 | Pagina de contact, fără model | `forms.py` 186; `views.py` 601; `contact.html` 11 | Curs 5, slide-urile 9-13 | /magazin/contact |  |
| 5.3.1 | Nume și prenume (0.1) | `forms.py` 186, 190, 198 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.2 | CNP cu contor de cifre (0.2) | `forms.py` 206; `static/js/contact.js` 6 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.3 | Data nașterii cu calendar (0.1) | `forms.py` 186, 217 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.4 | E-mail și confirmare (0.1) | `forms.py` 186, 223, 227 | Curs 5, slide 17 (exemplul de la curs cu e-mailul, în `clean()`) | /magazin/contact |  |
| 5.3.5 | Telefon (0.1) | `forms.py` 186, 232 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.6 | Tipul mesajului (0.1) | `forms.py` 240 | Curs 5, slide 9 | /magazin/contact | peste curs: ModelChoiceField cu empty_label: valorile vin din tabel, iar „neselectat” e opțiunea goală |
| 5.3.7 | Departamentul, dependent de tip (0.3) | `models.py` 360, 389, 402; `migrations/0002_departamente_tipuri_mesaje.py` 19; `admin.py` 202, 206; `static/js/contact.js` 35 | Curs 3 (modele, M:N); Curs 5, slide 9 | /magazin/contact | peste curs: json_script trimite legăturile tip → departamente către contact.js. filter_horizontal afișează în admin două liste cu căutare pentru departamentele unui tip de mesaj |
| 5.3.8 | Subiect, zile de așteptare, mesaj (0.05 fiecare) | `forms.py` 186, 255, 264, 277 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.9 | Trei imagini care apar pe rând (0.35) | `forms.py` 284; `static/js/contact.js` 15; `contact.html` 11 | Curs 5, slide 21; `request.FILES` | /magazin/contact |  |
| 5.3.10 | Acord GDPR, submit blocat (0.2) | `forms.py` 288; `static/js/contact.js` 27 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.11 | Codul cererii, ascuns (0.2) | `forms.py` 293; `validatori.py` 115; `views.py` 627 | Curs 5, slide 10 (widget-urile; aici `HiddenInput`) | /magazin/contact |  |
| 5.3.12 | Butoane și eticheta de semnătură (0.1) | `contact.html` 33, 34; `forms.py` 278 | HTML | /magazin/contact |  |
| 5.3.13 | Cum se scriu validările | `validatori.py` 24, 30, 36; `forms.py` 192, 202, 537, 539, 600, 602 | Curs 5, slide-urile 16-18 și 22 (validatoare personalizate) | /magazin/contact |  |
| 5.3.14 | Expeditorul e major (0.1) | `forms.py` 186, 297; `validatori.py` 77, 86 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.15 | Mesajul: cuvinte și linkuri (0.3) | `forms.py` 303; `validatori.py` 16, 36 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.16 | Tip și departament din tabel, nu „neselectat” (0.2) | `forms.py` 186, 240, 245, 247, 252, 313, 318, 321, 324 | Curs 5, slide 18 (`error_messages` în câmpurile formularului) | /magazin/contact |  |
| 5.3.17 | CNP valid (0.2) | `forms.py` 327; `validatori.py` 96 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.18 | E-mail temporar respins (0.1) | `forms.py` 183, 186, 339 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.19 | Literă mare la început, doar litere, spații, cratimă (0.2) | `validatori.py` 24; `forms.py` 186, 190, 192, 198, 202, 257 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.20 | Literă mare după spațiu sau cratimă (0.1) | `validatori.py` 30 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.21 | Acordul GDPR verificat la server (0.1) | `forms.py` 345 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.22 | Codul cererii verificat (0.2) | `forms.py` 352; `validatori.py` 120 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.23 | Validările din clean() | `forms.py` 186, 360 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23a | E-mailul și confirmarea coincid (0.1) | `forms.py` 364 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact | peste curs: add_error pune eroarea lângă câmpul greșit, nu deasupra formularului |
| 5.3.23b | Semnătura (0.1) | `forms.py` 370 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23c | Zilele de așteptare după tip (0.4) | `forms.py` 374 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23d | CNP-ul și data nașterii (0.1) | `forms.py` 378 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23e | Tipul și departamentul se potrivesc (0.3) | `forms.py` 382 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.24 | Vârsta în loc de data nașterii (0.1) | `views.py` 563, 576 |  | /magazin/contact |  |
| 5.3.25 | Mesajul în HTML (0.2) | `views.py` 551, 557 |  | /magazin/contact |  |
| 5.3.26 | Literă mare după . ? ! ... (0.1) | `views.py` 555 |  | /magazin/contact | peste curs: re.sub cu o funcție lambda face litera mare după . ? ! |
| 5.3.27 | Câmpul urgent (0.1) | `views.py` 564 |  | /magazin/contact |  |
| 5.3.28 | Folderul Mesaje_nerezolvate (0.2) | `views.py` 531, 534, 536, 538, 542, 546 | Python, modulul `os` | /magazin/contact |  |
| 5.3.29 | Fișierul JSON (0.1) | `views.py` 560, 572, 573, 578, 597 | Curs 5, slide-urile 38-41 (json) | /magazin/contact |  |
| 5.3.30 | Numele fișierului (0.1) | `views.py` 595 |  | /magazin/contact |  |
| 5.3.31 | IP-ul, data și ora (0.1) | `views.py` 591, 592 |  | /magazin/contact |  |
| 5.3.32 | Ruta /mesaje (0.3) | `urls.py` 25; `views.py` 637, 641; `mesaje.html` 33 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |
| 5.3.33 | Marcaje vizuale (0.2) | `mesaje.html` 28; `static/css/nav.css` 495, 515 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |

**Laboratorul 5, Task 4: ModelForm**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.4.1 | ModelForm cu Meta.model = Produs | `forms.py` 389, 431; `views.py` 696; `urls.py` 17 | Curs 5, slide-urile 23-25 | /magazin/produse/adauga |  |
| 5.4.2 | Unele coloane, nu toate | `forms.py` 389, 433 | Curs 5, slide 24 | /magazin/produse/adauga |  |
| 5.4.3 | Două câmpuri suplimentare care calculează o coloană | `forms.py` 389, 403, 416; `views.py` 709 | Curs 5, slide 33 (câmpuri suplimentare) | /magazin/produse/adauga |  |
| 5.4.4 | Etichete proprii la minim 2 câmpuri | `forms.py` 389, 437 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.5 | Minim 3 câmpuri cu validare proprie | `forms.py` 389, 475, 481, 487 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.6 | Minim o validare pe tot formularul | `forms.py` 389, 494, 497 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.7 | Două funcții externe prin validators, una refolosită | `forms.py` 389, 399, 471; `validatori.py` 44, 50 | Curs 5, slide 22 | /magazin/produse/adauga |  |
| 5.4.8 | Toate mesajele de eroare proprii | `forms.py` 389, 446 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.9 | Minim 2 câmpuri cu help_text | `forms.py` 389, 407, 442 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.10 | Salvare cu commit=False | `views.py` 706, 710 | Curs 5, slide 29 | /magazin/produse/adauga |  |
| 5.4.11 | Documentația | `docs/capitol_lab5.md` 37, 49, 51 |  | /magazin/produse/adauga |  |

## Laboratorul 6

### Capitolul „Utilizatori”

Diagrama de mai jos completează diagrama bazei de date de la capitolul anterior, care rămâne neschimbată. Conține toate entitățile vechi (cu albastru) și entitățile noi pentru utilizatori, comenzi și angajați (cu verde).

[Imaginea: docs/diagrama_utilizatori.png. Fișierul editabil e docs/diagrama_utilizatori.drawio.]

#### Entitățile noi

**Utilizator** extinde modelul de utilizator din Django (`AbstractUser`), deci are deja `id`, `username`, `first_name`, `last_name`, `email` și `password`. Adaugă trei câmpuri obligatorii:
- `telefon`: numărul de telefon, pentru livrare și pentru confirmarea comenzii;
- `data_nasterii`: pentru a verifica dacă utilizatorul e major;
- `judet`: județul, ales dintr-o listă, folosit la calculul livrării.

**Profil** e legat 1:1 de Utilizator și conține datele opționale. Un utilizator care nu le completează nu are rând în Profil.
- `strada`: adresa de livrare implicită;
- `cod_postal`: codul poștal (6 cifre);
- `ocupatie`: ocupația, pentru recomandări de produse.

**Comanda** e plasată de un utilizator (1:N). Câmpurile ei:
- `utilizator_id`: cine a plasat comanda;
- `data_inregistrarii`: data și ora la care a fost plasată;
- `prin_curier`: livrare prin curier (adevărat) sau ridicare din magazin (fals);
- `status`: înregistrată, în livrare, livrată sau anulată;
- `adresa_livrare`: adresa pentru comanda respectivă, care poate fi alta decât cea din profil.

Produsele comenzii sunt o relație M:N între Comanda și Produs: o comandă are mai multe produse, iar un produs apare în mai multe comenzi. Legătura are un atribut propriu, `cantitate` (câte bucăți din produs sunt în comandă), de aceea apare în diagramă ca entitatea **ProdusComanda**, cu `comanda_id`, `produs_id` și `cantitate`.

**Angajat** e legat 1:1 de Utilizator și conține doar datele care țin de statutul de angajat: `functie`, `data_angajarii` și `salariu`. Lucrează într-un departament (`departament_id`).

**Departament** (creat la Laboratorul 5) are `nume`, `descriere` și `sef_id`: șeful departamentului, un angajat. Câmpul poate fi gol (un departament nou nu are încă șef).

**TipMesaj** (Laboratorul 5) are `nume` (reclamație, întrebare, review, cerere, programare) și `zile_minime`, minimul de zile de așteptare pentru acel tip de mesaj. Fiecare tip ajunge la mai multe departamente, iar un departament primește mai multe tipuri (M:N).

**Review**: un utilizator dă o notă unui produs (`nota`, de la 1 la 5), cu un `comentariu` și `data` la care a fost scris.

**IntrebareProdus**: un utilizator pune o întrebare despre un produs (`text`, `data`), iar magazinul îi răspunde în `raspuns` (gol până la răspuns).

**Voucher**: un cod de reducere primit de un utilizator, cu `cod` (unic), `procent_reducere` și `data_expirare`.

#### Relațiile noi

| Relație | Tip |
|---|---|
| Utilizator are Profil | 1:1 (profilul poate lipsi) |
| Utilizator este Angajat | 1:1 (doar unii utilizatori sunt angajați) |
| Utilizator plasează Comanda | 1:N |
| Comanda conține ProdusComanda, Produs apare în ProdusComanda | împreună, M:N între Comanda și Produs, cu cantitatea |
| Departament are Angajați | 1:N |
| Angajat conduce Departament | 1:1, opțional |
| TipMesaj ajunge la Departament | M:N |
| Utilizator scrie Review, Produs primește Review | 1:N, 1:N |
| Utilizator întreabă IntrebareProdus, Produs are IntrebareProdus | 1:N, 1:N |
| Utilizator primește Voucher | 1:N |

### Cerință → fișier → linie

**Laboratorul 6: diagrama**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 6.1.1 | Diagrama finală păstrează entitățile vechi | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.2 | Utilizator și Profil | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc | Curs 6, slide 35 (Profil 1:1) și 36 (AbstractUser) |  |  |
| 6.1.3 | Comanda și produsele ei | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc | Curs 3 (M:N; aici cu `through`) |  |  |
| 6.1.4 | Angajat și Departament | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.5 | Încă 3 entități | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.6 | Capitolul „Utilizatori” din Doc | `docs/capitol_utilizatori.md`, de lipit în Doc |  |  | ⚠️ textul e scris; îl lipește studentul în Doc, cu imaginea |

**Laboratorul 6: utilizatorii**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 6.2.1 | Backup-ul, primul pas | `backup.bat` 23, 25; `date/backup.sql` | Curs 6, slide-urile 3-5 |  |  |
| 6.2.2 | Modelele noi, resetarea bazei, migrările | `models.py` 431, 464, 480, 504, 531, 554, 577, 593; `electrocasnice/settings.py` 184 | Curs 6, slide-urile 6 și 36 | /admin/ |  |
| 6.2.3 | Formularul de înregistrare | `forms.py` 532, 542, 544, 549, 551, 568, 509, 520, 528; `validatori.py` 90, 62, 68; `views.py` 744, 750 | Curs 6, slide-urile 20-26 | /magazin/inregistrare |  |
| 6.2.4 | Login și logout | `forms.py` 572, 575; `views.py` 775, 799, 815; `baza.html` 68, 73 | Curs 6, slide-urile 14-16 (checkbox-ul „rămâneți logat” e chiar exemplul de la curs), 17-18 (login, logout) și 44 (durata sesiunii) | /magazin/login |  |
| 6.2.5 | Profilul, din sesiune; schimbarea parolei și a datelor | `views.py` 725, 741, 823, 835, 841, 851, 857; `forms.py` 596, 622, 629; `profil.html` 11 | Curs 6, slide-urile 27-31 (parola) și 42-43 (`request.session`) | /magazin/profil |  |

## Laboratorul 7

### Notă: linkul de confirmare și conturile vechi (cerințele 7.1.3 și 7.1.11)

Linkul de confirmare are forma `/confirma_mail/cod/`, cu `/` la final, cum e scris formatul în fișă; exemplul din fișă (`/confirma_mail/mdj0iSSA1957a1pQ`) nu are bara finală. Conturile create înainte de acest laborator (de exemplu `admin`) n-au primit mail de confirmare; o migrare le marchează confirmate, altfel n-ar mai putea intra pe site după ce login-ul a început să refuze e-mailurile neconfirmate.

### Notă: tabelul ofertelor și pagina /promotii (cerințele 7.2.5-7.2.9)

Tabelul cerut de fișă se numește `Oferta` și e separat de `Promotie` (din Lab 3), pentru că `Promotie` face parte din diagrama acceptată la Lab 2. Câmpurile alese de noi sunt procentul de reducere și codul ofertei. Caracteristica după care se fac ofertele e categoria. Doar Frigidere, Mașini de spălat rufe și Cuptoare au template de mail și apar în formular. K = 2 produse diferite vizualizate într-o categorie, N = 5 produse diferite păstrate în istoricul fiecărui utilizator. Ambele valori sunt în `settings.py`. La fiecare vizită se păstrează cea mai nouă vizualizare pentru fiecare dintre ultimele N produse diferite. Doar membrii grupului `Administratori_site` pot trimite oferte din `/promotii`. Ofertele ajung la utilizatorii care ating pragul K și au e-mailul confirmat.

Mailurile ofertei pleacă printr-un singur `send_mass_mail`, cu câte un mesaj pentru fiecare categorie, cum cere fișa („grupați userii pentru fiecare categorie”). Lista de destinatari a unui mesaj e câmpul „To:”, așa că fiecare destinatar vede adresele celorlalți clienți din aceeași categorie. Un magazin adevărat ar trimite câte un mesaj pentru fiecare destinatar (tot printr-un singur `send_mass_mail`, cu câte un tuplu pentru fiecare adresă), ca adresele clienților să nu ajungă la alți clienți. Aici am păstrat varianta din fișă, un mesaj pe categorie.

### Notă: eroarea trimisă administratorilor (cerința 7.3.13)

Zona de cod pusă în `try...except` e salvarea unui mesaj de contact în folderul `Mesaje_nerezolvate` (view-ul `contact`). Dacă scrierea pe disc eșuează (disc plin, folder fără drept de scriere, folder șters), mesajul clientului nu ajunge nicăieri: nu e în baza de date, iar clientul vede doar că trebuie să încerce mai târziu. Fără mail, nimeni din firmă n-ar afla că mesajele se pierd, iar reclamațiile și cererile ar rămâne fără răspuns zile întregi. Mailul către administratori conține cine a scris, subiectul, departamentul și eroarea exactă (pe fundal roșu), ca problema să poată fi reparată imediat, iar clientul să fie contactat.

### Cerință → fișier → linie

**Laboratorul 7, Task 1: confirmarea e-mailului**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.1.1 | Câmpurile cod (șir de maxim 100, poate fi null) și email_confirmat (boolean, nenul, implicit fals) în Utilizator | `models.py` 431, 444, 445; `migrations/0003_confirmare_email.py` 27 | Curs 3 (câmpuri, null, default); Curs 6, slide 36 (modelul de utilizator) | /admin/magazin/utilizator/ |  |
| 7.1.2 | La înregistrare, un șir aleator alfanumeric pus în câmpul cod | `views.py` 869, 877, 744, 753 | Lab 7 | /magazin/inregistrare | peste curs: get_random_string din django.utils.crypto dă un șir aleator de litere și cifre |
| 7.1.3 | Template-ul mailului: „bun venit”, numele, prenumele, username-ul și linkul /confirma_mail/cod/ | `emailuri/confirmare.txt` 1, 6; `emailuri/confirmare.html` 16; `views.py` 869, 885, 892; `urls.py` 34 | Curs 7, slide-urile 14-16 (render_to_string, EmailMultiAlternatives) | /magazin/inregistrare | peste curs: build_absolute_uri pune http://127.0.0.1:8000 în fața căii, ca linkul să meargă din clientul de e-mail · notă în Doc: linkul are / la final (/confirma_mail/cod/), cum scrie formatul din fișă; exemplul din fișă nu îl are |
| 7.1.4 | O imagine cu sigla site-ului în mail | `emailuri/confirmare.html` 7; `views.py` 869, 896, 897, 899 | Curs 7, slide 17 (MIMEImage, cid) | /magazin/inregistrare |  |
| 7.1.5 | Click pe link: utilizatorul cu acel cod are email_confirmat = True | `views.py` 916, 918, 920, 927; linkul din mail | Lab 7; Curs 4 (filter) |  | peste curs: raise Http404 răspunde cu 404 la un cod de confirmare inexistent; cursul nu are o construcție pentru pagina 404 |
| 7.1.6 | Pagina de după confirmare: bun venit, ce poate face utilizatorul, link spre profil | `confirma_mail.html` 20, 25; linkul din mail | Lab 7 |  |  |
| 7.1.7 | A doua vizită pe același link: mesajul că e-mailul a fost deja confirmat | `views.py` 916, 922; `confirma_mail.html` 17; linkul din mail, deschis a doua oară | Lab 7 |  |  |
| 7.1.8 | Login înainte de confirmarea e-mailului: mesaj de eroare | `forms.py` 572, 579, 584, 592 | Curs 6, slide-urile 12-15 (AuthenticationForm) | /magazin/login | peste curs: confirm_login_allowed e metoda prin care AuthenticationForm refuză un cont valid (ca la conturile inactive) |
| 7.1.9 | Lângă eroare, butonul care retrimite mailul de confirmare | `views.py` 775, 811, 933, 939; `login.html` 30; `urls.py` 36 | Lab 7 | /magazin/login | peste curs: form.has_error(câmp, code=...) recunoaște o eroare după codul ei, ca butonul să apară doar la e-mailul neconfirmat |
| 7.1.10 | cod_generat_la: linkul e valabil 24 de ore; după expirare, se poate cere un cod nou | `models.py` 431, 447; `electrocasnice/settings.py` 262; `views.py` 910, 912, 916, 924; `confirma_mail.html` 13; linkul din mail, după 24 de ore | Lab 7; datetime.timedelta |  |  |
| 7.1.11 | Conturile create înainte de Lab 7 sunt marcate confirmate, ca să se poată loga | `migrations/0005_conturi_vechi_confirmate.py` 6, 7, 8, 14; migrarea 0005 | Curs 6, slide-ul 6 (migrări) |  | peste curs: RunPython execută funcția la migrare. apps.get_model folosește modelul așa cum exista la pasul respectiv al migrării · notă în Doc: nu e o cerință din fișă: fără ea, contul admin n-ar mai putea intra pe site după Task 1 |

**Laboratorul 7, Task 2: vizualizări și oferte**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.2.1 | Tabelul vizualizări: utilizatorul (foreign key), produsul (foreign key) și data vizualizării | `models.py` 621, 625, 626, 627; `migrations/0006_vizualizari.py` 16 | Curs 3 (ForeignKey, auto_now_add) | /admin/magazin/vizualizare/ |  |
| 7.2.2 | Vizualizarea se salvează doar pe pagina proprie a produsului | `views.py` 440, 449, 453 | Lab 7; Curs 6 (request.user.is_authenticated) | /magazin/produse/1 |  |
| 7.2.3 | Doar ultimele N produse vizualizate de fiecare utilizator (un produs redeschis rămâne un singur rând); N în settings.py, importat de acolo | `electrocasnice/settings.py` 234; `views.py` 440, 452, 456 | Lab 7; Curs 4 (filter, delete) | /magazin/produse/1 |  |
| 7.2.4 | La o vizualizare nouă, peste N se șterge cea mai veche | `views.py` 440, 455, 457 | Curs 4 (order_by, first, delete) | /magazin/produse/1 |  |
| 7.2.5 | Tabelul de oferte: nume, data_creare, data_expirare și încă 2 câmpuri (procentul și codul) | `models.py` 638, 642, 643, 644, 646, 647, 649; `admin.py` 339, 343 | Curs 3 (modele); decizia 0002 (tabel separat de Promotie) | /admin/magazin/oferta/ | peste curs: filter_horizontal afișează în admin două liste cu căutare pentru categoriile unei oferte · notă în Doc: tabelul se numește Oferta, separat de Promotie din Lab 3, care e în diagrama acceptată |
| 7.2.6 | O ofertă e valabilă pentru mai multe categorii; minim 2 template-uri de mail text, cu subiectul, data expirării și alte date | `electrocasnice/settings.py` 238; `emailuri/oferta_frigidere.txt` 1, 9; `emailuri/oferta_masini_de_spalat_rufe.txt` 8; `emailuri/oferta_cuptoare.txt` 7; templates/magazin/emailuri/oferta_*.txt | Curs 7, slide-urile 14 și 23 (render_to_string, text simplu) |  |  |
| 7.2.7 | Pagina /promotii: subiect, mesaj, nume, timp, categoriile ca alegere multiplă (doar cele cu template, implicit toate) și câmpurile procent și cod | `forms.py` 636, 639, 641, 642, 644, 648, 655, 658, 663, 665; `views.py` 959, 962; `promotii.html` 9 | Curs 5 (formulare); Curs 8, slide-ul 19 (apartenența la grup) | /magazin/promotii | peste curs: ModelMultipleChoiceField cu CheckboxSelectMultiple: alegerea multiplă din tabelul de categorii |
| 7.2.8 | La submit, oferta se salvează și, pe fiecare categorie, se aleg utilizatorii care au văzut minim K produse diferite (K < N) | `electrocasnice/settings.py` 235; `views.py` 948, 950, 954, 959, 969, 971, 975 | Lab 7; Curs 4 (filter pe relații, values, count) | /magazin/promotii | peste curs: distinct() numără fiecare produs o singură dată după ce order_by() scoate sortarea implicită după dată. timezone.localdate() dă data de azi în fusul orar al site-ului. oferta.categorii.set() salvează lista categoriilor alese |
| 7.2.9 | Utilizatorii grupați pe categorii; toate mailurile trimise printr-un singur send_mass_mail() | `views.py` 959, 980, 990, 992 | Curs 7, slide-urile 21-23 (send_mass_mail) | /magazin/promotii |  |

**Laboratorul 7, Task 3: securitate**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.3.1 | mail_admins(), minim 2 administratori în settings.py, mailuri în text și HTML, subiectul într-un h1 roșu | `electrocasnice/settings.py` 245, 246, 247, 250, 252; `securitate.py` 22, 27; `emailuri/admini.html` 5; settings.py; mailurile din emailuri/ | Curs 7, slide-urile 24-27 (mail_admins, ADMINS, SERVER_EMAIL) |  |  |
| 7.3.2 | K1 logări eșuate în mai puțin de MIN minute: mail „Logari suspecte” la administratori, cu username-ul și IP-ul | `securitate.py` 62, 69, 72; `views.py` 775, 804, 807 | Curs 7, slide-urile 24-27 (mail_admins) | /magazin/login | peste curs: form.has_error cu codul invalid_login numără doar autentificările eșuate (vezi și 7.1.9) |
| 7.3.3 | În același timp, utilizatorul primește un mail să își schimbe parola | `securitate.py` 62, 78; `emailuri/schimba_parola.txt` 4 | Curs 7, slide-urile 6-10 (send_mail) | /magazin/login |  |
| 7.3.4 | Încercările eșuate se detectează și după repornirea serverului: stau în baza de date | `models.py` 663, 667, 668, 669; `securitate.py` 62, 65 | Curs 3 (modele) | /admin/magazin/incercarelogin/ | peste curs: GenericIPAddressField: câmpul care acceptă doar o adresă IPv4 sau IPv6 validă |
| 7.3.5 | Peste K2 încercări contul e suspendat și se deblochează automat la prima încercare de login după T; mesaj lângă formular | `models.py` 431, 450; `securitate.py` 62, 87, 88, 48, 52, 15, 18, 19; `views.py` 775, 780, 783, 788, 792; `login.html` 10 | Lab 7; datetime.timedelta | /magazin/login | peste curs: UsernameField.to_python elimină spațiile de la capete și normalizează Unicode ca la autentificare, înainte de verificarea suspendării. _meta.get_field citește limita de lungime a numelui din model |
| 7.3.6 | Deblocarea la cererea utilizatorului: butonul din mesajul de lângă formular trimite un mail cu link de confirmare | `login.html` 16; `views.py` 1004, 1010; `securitate.py` 113, 115, 117; `urls.py` 38, 44 | Curs 7, slide-urile 6-10 (send_mail cu html_message) | /magazin/login |  |
| 7.3.7 | Contul suspendat: mesaj clar cu data și ora deblocării automate și opțiunea de deblocare prin mail; în mail, linkul „cere deblocare” | `login.html` 11; `securitate.py` 62, 94; `emailuri/suspendare.html` 8 | Curs 7, slide-urile 6-10 (send_mail cu html_message) | /magazin/login |  |
| 7.3.8 | Linkul de deblocare e de unică folosință și expiră și odată cu deblocarea automată (după T) | `models.py` 431, 453; `views.py` 1016, 1018, 1019, 1023; `securitate.py` 104, 108; linkul din mailul de deblocare | Lab 7 |  |  |
| 7.3.9 | K1, K2, MIN și T în settings.py, preluate de acolo | `electrocasnice/settings.py` 256, 257, 258, 259; settings.py | Lab 7 |  |  |
| 7.3.10 | Un login reușit resetează încercările eșuate | `securitate.py` 57, 59; `views.py` 775, 796 | Lab 7 | /magazin/login |  |
| 7.3.11 | Încercările prea vechi se șterg la următoarea încercare de login a aceluiași utilizator | `securitate.py` 41, 45; `views.py` 775, 781 | Curs 4 (filter cu __lt, delete) | /magazin/login |  |
| 7.3.12 | Înregistrarea cu username-ul admin: refuzată cu mesaj în formular și mail „cineva incearca sa ne preia site-ul” cu e-mailul folosit | `forms.py` 532, 560, 564, 565; `views.py` 744, 763, 766 | Curs 5, slide 16 (clean_<camp>); Curs 7, slide 27 | /magazin/inregistrare | peste curs: form.has_error("username", code="admin") recunoaște eroarea după cod, ca mailul să plece doar pentru username-ul admin |
| 7.3.13 | O zonă de cod în try...except trimite eroarea administratorilor, pe fundal roșu în HTML; motivul e în Doc | `views.py` 601, 607, 609, 613; `emailuri/admini.html` 8 | Curs 7, slide-ul 27 (try/except cu mail_admins) | /magazin/contact | notă în Doc: de ce trebuie să afle administratorii: textul e în docs/note_doc.md |

**Laboratorul 7, Task 4: logging**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.4.1 | Sistem de logging cu formatele verbose și simple din curs | `electrocasnice/settings.py` 298, 302, 306, 307; settings.py | Curs 7, slide-urile 29-31 (LOGGING, formatters) |  |  |
| 7.4.2 | Toate cele 5 niveluri: DEBUG, INFO, WARNING, ERROR, CRITICAL | `electrocasnice/settings.py` 276, 298, 319, 321; `views.py` 53; settings.py, views.py | Curs 7, slide-urile 32 și 35 |  |  |
| 7.4.3 | WARNING, ERROR și CRITICAL în consolă, în formatul simple | `electrocasnice/settings.py` 314; fereastra neagră a serverului | Curs 7, slide-urile 30-31 (StreamHandler) |  |  |
| 7.4.4 | Câte un fișier pentru fiecare nivel (debug.log ... critical.log), în formatul verbose | `electrocasnice/settings.py` 279, 285, 286, 288, 293, 294; `.gitignore` 28; folderul loguri/ (nu intră în git) | Curs 7, slide-urile 30 și 33 (FileHandler) |  | peste curs: filtrul CallbackFilter păstrează în fiecare fișier doar nivelul lui; fără el, debug.log ar primi toate nivelurile |
| 7.4.5 | Formatul verbose afișează și funcția, linia și id-ul procesului | `electrocasnice/settings.py` 303; loguri/*.log | Curs 7, slide-ul 31 (atributele LogRecord) |  |  |
| 7.4.6 | DEBUG în 2 locuri: filtrele primite și produsele rămase; un cod de confirmare nou (fără codul în sine) | `views.py` 381, 882 | Curs 7, slide-ul 35 | /magazin/produse?pret_min=10 |  |
| 7.4.7 | INFO în 2 locuri: un cont nou; un login reușit | `views.py` 752, 802, 993 | Curs 7, slide-urile 28 și 35 | /magazin/login |  |
| 7.4.8 | WARNING în 2 locuri: un login eșuat; o pagină de produs sau categorie inexistentă | `views.py` 343, 806 | Curs 7, slide-urile 28 și 35 | /magazin/login |  |
| 7.4.9 | ERROR în 2 locuri: mailul de confirmare care nu pleacă; un mesaj de contact salvat stricat | `views.py` 677, 905, 902 | Curs 7, slide-urile 28 și 35 | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 | peste curs: smtplib.SMTPException (biblioteca standard Python) e eroarea serverului de mail; prinsă, un mail care nu pleacă nu mai strică înregistrarea |
| 7.4.10 | CRITICAL în 2 locuri: un mesaj de contact care nu se poate salva; folderul mesajelor care nu se poate folosi | `views.py` 611, 668 | Curs 7, slide-urile 28 și 35 | /magazin/contact |  |

## Laboratorul 8

### Notă: grupurile și utilizatorul de demonstrație (cerințele 8.2.1-8.2.5)

Grupurile `Administratori_produse` (toate permisiunile pe produse: add, change, delete, view) și `Administratori_site` (toate permisiunile) sunt create prin program, într-o migrare de date (`0010_grupuri_lab8`). Tot ea creează utilizatorul `produse_demo` (parola `Produse2026!`) în `Administratori_produse` și pune superuserii existenți (`admin`) în `Administratori_site`, ca să poată deschide /log și /info. Fără drept, /produse/adauga răspunde cu pagina 403 („Eroare adaugare produse”, „Nu ai voie să adaugi electrocasnice”), iar /log, /info și /mesaje (mesajele de contact au date personale) cu pagina 403 și un mesaj potrivit. Meniul arată linkurile spre ele doar celor care au dreptul.

### Notă: moderatorii și blocarea (cerințele 8.4.1-8.4.7)

Grupul `Moderatori` e creat prin program (migrarea `0013_grup_moderatori`), cu permisiunile `view_utilizator` și `change_utilizator`; moderatorul de demonstrație `moderator_demo` (parola `Moderator2026!`) are `is_staff`, deci poate intra în admin. În formularul unui utilizator, moderatorul poate schimba doar numele, prenumele, e-mailul și `blocat`; restul îi apar doar de citit (`get_readonly_fields`). Nu vede deloc codurile din mailuri (`cod`, `cod_generat_la`, `cod_deblocare`), pentru că cu ele ar putea confirma sau debloca un cont străin, iar pagina de schimbare a parolei unui utilizator îi răspunde cu 403: fișa nu-i dă voie să editeze alte informații. `data_blocarii` nu se scrie de mână: la blocare primește data și ora curentă, la deblocare devine NULL. Blocarea de către moderator e separată de suspendarea automată din Lab 7 (după prea multe logări eșuate): are alte câmpuri, alt mesaj la login și nu expiră singură.

### Cerință → fișier → linie

**Laboratorul 8, Task 1: pagina 403**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.1.1 | Template pentru eroarea 403, cu mesajul că accesul la resursa curentă nu e permis | `403.html` 9; `views.py` 1031, 1038 | Curs 8, slide-urile 26-27 (HttpResponseForbidden cu template) | /magazin/interzis | peste curs: render_to_string în loc de render (slide-ul 27): un răspuns întreg pus în HttpResponseForbidden închide conexiunea la baza de date |
| 8.1.2 | „Salut [username]” pentru un utilizator logat, „Salut preastimate anonim” altfel, decis în template | `403.html` 7 | Curs 6 (user.is_authenticated în template) | /magazin/interzis |  |
| 8.1.3 | Variabila titlu într-un h1; dacă e vidă, „Eroare 403” | `403.html` 8 | Curs 2 (if în template) | /magazin/interzis |  |
| 8.1.4 | Variabila mesaj_personalizat, după motivul erorii 403 | `403.html` 10; `views.py` 1046, 1048 | Lab 8 | /magazin/interzis |  |
| 8.1.5 | N_MAX_403 în settings.py, mai mare strict ca 1 | `electrocasnice/settings.py` 267; settings.py | Lab 8 |  |  |
| 8.1.6 | Numărul de accesări ale paginii 403 din sesiunea curentă; peste N_MAX_403, un avertisment roșu | `views.py` 1031, 1034; `403.html` 12; `static/css/nav.css` 530 | Curs 6 (request.session) | /magazin/interzis |  |
| 8.1.7 | Calea /interzis duce direct la pagina 403 | `urls.py` 40; `views.py` 1046 | Lab 8 | /magazin/interzis |  |

**Laboratorul 8, Task 2: grupuri și permisiuni**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.2.1 | Utilizatorul personalizat în admin: după username și parolă, ecranul următor arată câmpurile suplimentare; un astfel de utilizator creat | `admin.py` 213, 222, 223, 225 | Curs 8, slide-ul 25 (UserAdmin); Curs 4 (fieldsets) | /admin/magazin/utilizator/add/ |  |
| 8.2.2 | Grupul „Administratori_produse” cu toate drepturile pe produse și un utilizator cu parolă cunoscută în el | `migrations/0010_grupuri_lab8.py` 11, 15, 16, 17, 19, 23, 24, 34, 42, 8, 57 | Curs 8, slide-urile 16-17 (Group, permissions.add, groups.add); Curs 6, slide-ul 6 (migrări) | /admin/auth/group/ | peste curs: RunPython și apps.get_model aplică migrarea de date pe modelele istorice (vezi 7.1.11). Setăm temporar models_module ca create_permissions să creeze permisiunile înainte de atribuirea lor grupurilor. make_password salvează parola de demonstrație sub formă de hash |
| 8.2.3 | /produse/adauga fără drept: HttpResponseForbidden cu pagina 403, „Eroare adaugare produse” și „Nu ai voie să adaugi electrocasnice” | `views.py` 696, 699, 700 | Curs 8, slide-urile 10 (has_perm) și 26-27 (HttpResponseForbidden) | /magazin/produse/adauga |  |
| 8.2.4 | Grupul „Administratori_site” cu toate drepturile. Doar membrii lui pot deschide /log, detaliile accesărilor și /info | `migrations/0010_grupuri_lab8.py` 26, 27; `views.py` 1054, 1057, 165, 167, 212, 214, 288, 290, 637, 641 | Curs 8, slide-urile 16 și 19 (groups.filter(name=...).exists()) | /magazin/log | notă în Doc: superuserii existenți (admin) sunt puși în Administratori_site de aceeași migrare, ca să poată deschide /log și /info |
| 8.2.5 | În meniu, linkurile spre /info, /log și adăugarea produselor apar doar celor care au dreptul | `baza.html` 37, 84; `ctx_processors.py` 21; `electrocasnice/settings.py` 88 | Curs 8 (has_perm); Curs 2 (context processors, if în template) | /magazin/ |  |

**Laboratorul 8, Task 3: oferta**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.3.1 | Permisiunea vizualizeaza_oferta, creată în program, cu o descriere | `migrations/0011_permisiune_oferta.py` 6, 8, 10, 11, 12, 13, 26 | Curs 8, slide-urile 6-7 (Permission.objects.create, ContentType); Curs 6, slide-ul 6 (migrări) | /admin/auth/group/ | peste curs: RunPython și apps.get_model aplică migrarea de date pe modelele istorice (vezi 7.1.11). get_or_create găsește sau creează tipul modelului Oferta în timpul migrării |
| 8.3.2 | Pe o pagină, cu JavaScript, un banner animat „oferta reducere 50%” apare aleator (30%), doar pentru utilizatorii logați | `index.html` 7, 13; `static/js/banner_oferta.js` 4; `static/css/nav.css` 558 | Lab 8; JavaScript (Math.random), CSS @keyframes | /magazin/ |  |
| 8.3.3 | Click pe banner: utilizatorul logat primește permisiunea și e redirecționat spre pagina „oferta” | `views.py` 1063, 1068, 1072, 1073; `urls.py` 43; `index.html` 11, 12; `oferta.html` 7 | Curs 8, slide-urile 8-9 (user_permissions.add); Curs 5 (formular POST cu {% csrf_token %}) | /magazin/ |  |
| 8.3.4 | Permisiunea dispare automat la delogare | `views.py` 1083, 1084, 1088; logout | Curs 6, slide-ul 18 (semnalul user_logged_out); Curs 8, slide-ul 8 (user_permissions.remove) |  | peste curs: @receiver leagă funcția de semnalul user_logged_out, deci merge și la logout din admin |
| 8.3.5 | Fără permisiune, pagina ofertei dă HttpResponseForbidden cu „Eroare afisare oferta” și „Nu ai voie să vizualizezi oferta” | `views.py` 1076, 1078, 1079; `urls.py` 42 | Curs 8, slide-urile 10 și 26-27 | /magazin/oferta |  |

**Laboratorul 8, Task 4: blocarea**

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.4.1 | Câmpurile blocat (implicit fals) și data_blocarii în modelul utilizatorului, nu în Profil | `models.py` 431, 456, 457; `migrations/0012_blocare_moderator.py` 15 | Curs 3 (BooleanField, DateTimeField) | /admin/magazin/utilizator/ |  |
| 8.4.2 | Grupul Moderatori: accesul în admin și dreptul de vizualizare a utilizatorilor | `migrations/0013_grup_moderatori.py` 11, 14, 15, 16, 18, 22, 25, 29, 34, 8, 47 | Curs 8, slide-urile 3 și 16-17 (permisiunile implicite, grupuri); Curs 6, slide-ul 6 (migrări) | /admin/auth/group/ | peste curs: RunPython și apps.get_model aplică migrarea de date pe modelele istorice. Setăm temporar models_module pentru a crea permisiunile înainte de atribuirea lor, iar make_password salvează parola de demonstrație sub formă de hash (vezi 8.2.2) |
| 8.4.3 | Moderatorul poate edita doar numele, prenumele, e-mailul și blocarea; restul doar le vede | `admin.py` 213, 218, 230, 235, 243, 248, 251, 255 | Curs 8, slide-urile 23 și 25 (get_readonly_fields), 13 (PermissionDenied) | /admin/magazin/utilizator/ | peste curs: get_fieldsets ascunde de moderator codurile din mailuri (cu ele ar putea confirma sau debloca un cont străin); user_change_password e pagina de schimbare a parolei din UserAdmin, refuzată moderatorului cu 403 |
| 8.4.4 | data_blocarii e NULL implicit, primește automat data și ora la blocare și redevine NULL la deblocare | `admin.py` 213, 260, 263, 264, 254 | Curs 4 (ModelAdmin); django.utils.timezone | /admin/magazin/utilizator/ | peste curs: save_model e metoda ModelAdmin care salvează obiectul din formular; o suprascriem ca să punem data. form.changed_data e lista câmpurilor schimbate: data și mailul se schimbă doar când s-a schimbat „blocat” |
| 8.4.5 | Mail de înștiințare la blocare și la deblocare | `admin.py` 213, 260, 267; `securitate.py` 30, 33; `emailuri/blocare.txt` 3 | Curs 7, slide-urile 6-10 (send_mail) | /admin/magazin/utilizator/ |  |
| 8.4.6 | În listarea utilizatorilor, rândurile celor blocați au altă culoare (gri) | `admin.py` 213, 270, 271; `templates/admin/base_site.html` 37 | Curs 4, slide-urile 6 și 17 (format_html, base_site.html) | /admin/magazin/utilizator/ | peste curs: selectorul CSS :has colorează tot rândul care conține marcajul „blocat” |
| 8.4.7 | Un utilizator blocat nu se poate loga; primește un mesaj că i-a fost blocat contul | `forms.py` 572, 581, 590, 591 | Curs 6, slide-urile 12-15 (AuthenticationForm) | /magazin/login | notă în Doc: blocarea de către moderator e separată de suspendarea automată din Lab 7: alte câmpuri și alt mesaj |

## Bibliografie

- Sigla și ilustrațiile din pagina principală și din „Despre noi” sunt desenate de noi, în format SVG.
- Cursurile și laboratoarele de Dezvoltarea Aplicațiilor Web în Django.
- Documentația Django: https://docs.djangoproject.com/
- Iconurile (categorii, mesaje, stoc): Font Awesome Free 6.5.2, Fonticons, Inc., https://fontawesome.com, descărcat de la https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/ și copiat în `magazin/static/fontawesome/`. Licența (https://fontawesome.com/license/free): iconurile CC BY 4.0, fonturile SIL OFL 1.1, codul MIT; textul complet e în `magazin/static/fontawesome/LICENSE.txt`.

### Imaginile produselor (50)

Imaginile produselor sunt preluate de pe altex.ro. Fiecare rând dă codul produsului din magazin, produsul de pe altex.ro și linkul imaginii.

- FR-BO-1001: Combina frigorifica BOSCH KGE39AICA, Low Frost, 343 l, H 201 cm, Clasa C, inox. https://lcdn.altex.ro/media/catalog/product/C/B/CBFKGE39AICA_1.jpg
- FR-SA-1002: Side by Side SAMSUNG RF50C530EB1/EO, No Frost, 495 l, H 177 cm, Clasa E, Dozator apa, negru. https://lcdn.altex.ro/media/catalog/product/s/b/sbsrf50c530eb1_1_54bd95cd.jpg
- MS-WH-2001: Masina de spalat rufe verticala WHIRLPOOL TDLR 7251BS EU/N, 6th Sense, 7 kg, 1200rpm, Clasa B, alb. https://lcdn.altex.ro/media/catalog/product/t/d/tdlr7251bseun_01_6e7e31b0.jpg
- MS-SA-2002: Masina de spalat rufe frontala SAMSUNG WW10FG5U34AELE, AI EcoBubble, 10 kg, 1400rpm, Clasa A, alb. https://lcdn.altex.ro/media/catalog/product/w/w/ww10fg5u34aele_1_59b89715.jpg
- US-EL-3001: Uscator de rufe ELECTROLUX 700 DelicateCare EW7D494RCE, Pompa de caldura, 9 kg, 12 programe, Clasa B, alb. https://lcdn.altex.ro/media/catalog/product/e/w/ew7d494rce_1_782bf235.jpg
- MV-BO-4001: Masina de spalat vase independenta BOSCH SMS4HVI14E, 14 seturi, 6 programe, 60 cm, Clasa C, inox anti-amprenta. https://lcdn.altex.ro/media/catalog/product/s/m/sms4hvi14e_01_39c6c50a.jpg
- MV-BE-4002: Masina de spalat vase incorporabila BEKO BDIS35030, 10 seturi, 6 programe, 45 cm, Clasa D, panou comanda negru. https://lcdn.altex.ro/media/catalog/product/b/d/bdis35030_01_655093e1.jpg
- CU-GO-5001: Cuptor incorporabil GORENJE BSA6138B, Electric, SteamAssist Pro, 77 l, Clasa A+, Wi-Fi, negru. https://lcdn.altex.ro/media/catalog/product/b/s/bsa6138b_01_2e30d8b6.jpg
- PL-EL-6001: Plita incorporabila ELECTROLUX CIS62450, Inductie, 4 arzatoare, Touch control, negru. https://lcdn.altex.ro/media/catalog/product/c/i/cis62450_01_d8ee4df2.jpg
- HO-BE-7001: Hota decorativa BEKO BHCB66641BBHS, 1 motor, 700 m3/h, L 60 cm, inox. https://lcdn.altex.ro/media/catalog/product/h/o/hotbhcb66641bbh_1_986973fa.jpg
- MV-EL-7625: Masina de spalat vase independenta ELECTROLUX E52SD110SW, AirDry, 13 seturi, 8 programe, 60 cm, Clasa D, alb. https://lcdn.altex.ro/media/catalog/product/e/5/e52sd110sw_01_0627a5c7.jpg
- US-GO-8485: Uscator de rufe GORENJE DG2P8D, Pompa de caldura, 8 kg, 15 programe, Clasa D, alb. https://lcdn.altex.ro/media/catalog/product/d/g/dg2p8d_01_8d5da7e3.jpg
- PL-GO-6575: Plita incorporabila GORENJE ECT643BX, Vitroceramica, 4 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/p/l/pltect643bx_1_d241d0bc.jpg
- CU-BE-6190: Cuptor incorporabil BEKO BBIM13300ZGCSE, Electric, Autocuratare SteamShine, 72 l, Clasa A+, AeroPerfect, gri inchis. https://lcdn.altex.ro/media/catalog/product/c/p/cpbbbim13300zgc_1_da20bfb9.jpg
- FR-BO-8766: Frigider cu o usa BOSCH KSV33NWEP, 324 l, H 176 cm, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/K/S/KSV33NWEP_1.jpg
- MV-SA-3445: Masina de spalat vase independenta SAMSUNG DW60M6040FW, 13 seturi, 6 programe, 60 cm, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/M/S/MSVDW60M6040FW__253dd0de.jpg
- HO-BE-1709: Hota decorativa BEKO BHCA66641BBHS, 1 motor, 720 m3/h, L 60 cm, negru. https://lcdn.altex.ro/media/catalog/product/h/o/hotbhca66641bbh_1_303a0245.jpg
- MV-WH-3085: Masina de spalat vase incorporabila WH7IA115B2M3TUS0, 6th Sense, 15 seturi, 8 programe, 60 cm, Clasa A, panou comanda negru. https://lcdn.altex.ro/media/catalog/product/w/h/wh7ia115b2m3tus0_01_73b47ca4.jpg
- US-BO-7301: Uscator de rufe BOSCH WQG24591BY, Condensare si pompa de caldura, 9 kg, 14 programe, Clasa D, alb. https://lcdn.altex.ro/media/catalog/product/w/q/wqg24591by_01_30e851c5.jpg
- CU-BE-1865: Cuptor incorporabil BEKO BCBIE17300KSB, Electric, Autocuratare SteamShine, 72 l, Clasa A, negru. https://lcdn.altex.ro/media/catalog/product/b/c/bcbie17300ksb_06_832ad091.jpg
- CU-GO-8821: Cuptor incorporabil GORENJE BOS6737E13WG, Electric, Autocuratare Hidrolitica, 77 l, Clasa A, alb. https://lcdn.altex.ro/media/catalog/product/C/P/CPBBOS6737E13WG_2e4b1211.jpg
- PL-WH-2237: Plita incorporabila WHIRLPOOL AKT 8090/NE, Vitroceramica, 4 arzatoare, negru. https://lcdn.altex.ro/media/catalog/product/p/l/pltakt8090ne_new_1_82bca190.jpg
- HO-SA-7475: Hota decorativa GORENJE WHT643E4XBG, 1 motor, 650 m3/h, L 60 cm, inox. https://lcdn.altex.ro/media/catalog/product/w/h/wht643e4xbg_1_757272c7.jpg
- US-GO-4006: Uscator de rufe GORENJE DG2P7E, Pompa de caldura, 7 kg, 15 programe, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/d/g/dg2p7e_01_f757b77b.jpg
- HO-BE-4639: Hota decorativa CATA VK 6000 WH, 1 motor, 395 m3/h, L 60 cm, alb. https://lcdn.altex.ro/media/catalog/product/v/k/vk6000wh_01_e8cfffd8.jpg
- HO-BO-1693: Hota decorativa BOSCH DWB67FM50, 1 motor, 752 m3/h, L 60 cm, inox. https://lcdn.altex.ro/media/catalog/product/H/O/HOTDWB67FM50_f13b6765.jpg
- HO-GO-3711: Hota incorporabila telescopica GORENJE BHP62CLI, 1 motor, 435 m3/h, L 60 cm, bej. https://lcdn.altex.ro/media/catalog/product/h/o/hotbhp62cli_11_94548e34.jpg
- PL-BE-1674: Plita incorporabila BEKO XHII64600SAFT, Inductie, 4 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/x/h/xhii64600saft_01_e2480e1c.jpg
- CU-BE-9698: Cuptor incorporabil BEKO BBIM11300XMPC, Electric, Autocuratare SteamShine, 72 l, Clasa A+, inox. https://lcdn.altex.ro/media/catalog/product/b/b/bbim11300xmpc_1_cfc67760.jpg
- MV-GO-7332: Masina de spalat vase incorporabila GORENJE GV642C65, 14 seturi, 6 programe, 60 cm, Clasa C, panou comanda negru. https://lcdn.altex.ro/media/catalog/product/g/v/gv642c65_01_76b51a7c.jpg
- MV-EL-1512: Masina de spalat vase incorporabila ELECTROLUX EEG63430L, 10 seturi, 8 programe, 45 cm, Clasa C, panou comanda negru. https://lcdn.altex.ro/media/catalog/product/e/e/eeg63430l_01_0525dc66.jpg
- MV-GO-9691: Masina de spalat vase independenta GORENJE GS620C10W, 14 seturi, 5 programe, 60 cm, Clasa C, alb. https://lcdn.altex.ro/media/catalog/product/m/s/msvgs620c10w_41_d4cac509.jpg
- MV-GO-9084: Masina de spalat vase independenta GORENJE GS520E15W, 9 seturi, 5 programe, 45 cm, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/m/s/msvgs520e15w_1_86e1cb8d.jpg
- US-GO-1866: Uscator de rufe GORENJE DG2P8E, Pompa de caldura, 8 kg, 15 programe, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/d/g/dg2p8e_01_98d78b37.jpg
- US-GO-3790: Uscator de rufe GORENJE DG2P9D, Pompa de caldura, 9 kg, 15 programe, Clasa D, alb. https://lcdn.altex.ro/media/catalog/product/d/g/dg2p9d_01_42e3a7fd.jpg
- FR-BE-5031: Frigider cu o usa BEKO B1RMLNE444W, No Frost, 365 l, H 186.5 cm, Clasa E, alb. https://lcdn.altex.ro/media/catalog/product/f/r/frgb1rmlne444w_1_ec756b9e.jpg
- HO-EL-3138: Hota decorativa ELECTROLUX LFV616K, 1 motor, 700 m3/h, L 60 cm, negru. https://lcdn.altex.ro/media/catalog/product/H/O/HOTLFV616K_02cb2b44.jpg
- PL-SA-6059: Plita incorporabila BOSCH PKF375FP2E, Vitroceramica, 2 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/p/k/pkf375fp2e_01_5eaa127a.jpg
- HO-WH-6923: Hota decorativa WHIRLPOOL AKR 62F LT K, 1 motor, 650 m3/h, L 60 cm, negru. https://lcdn.altex.ro/media/catalog/product/H/O/HOTAKR62FLTK_1_new.jpg
- MS-BE-5377: Masina de spalat rufe frontala BEKO B7WFU610418MB2 ES, EnergySpin, SteamCure, 10 kg, 1400rpm, Clasa A, Wi-Fi, gri inchis. https://lcdn.altex.ro/media/catalog/product/7/0/7007140003_b7wfu610418mb2_es_mdm2_low_1_f6131314.jpg
- FR-WH-5805: Combina frigorifica incorporabila WHIRLPOOL WHK2 5322 B4E, No Frost, 6th Sense, 300 l, H 193.5 cm, Clasa E. https://lcdn.altex.ro/media/catalog/product/w/h/whk25322b4e_02_b7b50e86.jpg
- US-GO-8820: Uscator de rufe GORENJE DG2P9CP, Pompa de caldura, 9 kg, 15 programe, Clasa C, alb. https://lcdn.altex.ro/media/catalog/product/d/g/dg2p9cp_01_04c8d5a4.jpg
- PL-GO-3994: Plita incorporabila GORENJE ECT322BSC, Vitroceramica, 2 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/P/L/PLTECT322BSC_cea2f89a.png
- PL-WH-1420: Plita incorporabila HANSA BHC66506, Vitroceramica, 4 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/p/l/pltbhci66377_001_dca19e32.jpg
- FR-WH-6094: Frigider cu o usa HISENSE RL5K370GSFC, No Frost, 372 l, H 185.6 cm, Clasa C, Wi-Fi, negru. https://lcdn.altex.ro/media/catalog/product/r/l/rl5k370gsfc_01_fa1a76d3.jpg
- CU-WH-9545: Cuptor incorporabil WHIRLPOOL WOI4S8PM2ST, Electric, Autocuratare pirolitica + hidrolitica, 73 l, Clasa A+, negru mat. https://lcdn.altex.ro/media/catalog/product/w/o/woi4s8pm2st_01_d7072b46.jpg
- MV-WH-6615: Masina de spalat vase incorporabila WHIRLPOOL WH4IFC14BN6, 6th Sense, 14 seturi, 8 programe, 60 cm, Clasa C, panou comanda alb. https://lcdn.altex.ro/media/catalog/product/w/h/wh4ifc14bn6_1_fd21fe45.jpg
- MS-WH-2667: Masina de spalat rufe frontala WHIRLPOOL WAM 762WB EE, 6th Sense, 7 kg, 1200rpm, Clasa A, alb. https://lcdn.altex.ro/media/catalog/product/w/a/wam762wbee_02_7d4f2cbc.jpg
- HO-WH-8011: Hota decorativa WHIRLPOOL WHVP 62F LT SD, 1 motor, 650 m3/h, L 60 cm, argintiu. https://lcdn.altex.ro/media/catalog/product/H/O/HOTWHVP62FLTSD-1.jpg
- PL-SA-1669: Plita incorporabila ELECTROLUX EHF46547XK, Vitroceramica, 4 arzatoare, Touch Control, negru. https://lcdn.altex.ro/media/catalog/product/e/h/ehf46547xk_01_b75e420a.jpg
