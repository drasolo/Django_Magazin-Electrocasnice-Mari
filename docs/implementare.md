# Unde e implementată fiecare cerință

Generat de `docs/genereaza_implementare.py` din registrul `magazin/registru_cerinte.py`. Liniile sunt calculate din codul actual, la fiecare rulare.

Numărul cerinței e etapa, taskul și ordinea cerinței în fișă (5.2.3 = Laboratorul 5, Task 2, a treia cerință). „Sursa din curs” spune de unde vine construcția folosită; „peste curs” marchează ce nu apare în curs, cu motivul. ⚠️ marchează ce nu e încă exact ca în fișă.


## Laboratorul 1

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 1.1 | Temă comercială dintr-o categorie restrânsă | tema: magazin de electrocasnice mari | Lab 1 | /magazin/ |  |
| 1.2 | Google Doc „Nume Prenume Grupa”, cu subtitlul temei, descriere, share cu link și linkul în sheet | Google Doc și sheet-ul de prezență | Lab 1 |  | ⚠️ share-ul și linkul în sheet le face studentul (acum în sheet scrie „wip”) |
| 1.3 | Django instalat cu pip, în mediu virtual | `requirements.txt` 1; `.venv` | Curs 1 |  |  |
| 1.4 | Proiect nou și aplicație cu nume potrivit temei; toate paginile în aplicație | `electrocasnice/settings.py` 54; `electrocasnice/urls.py` 9 | Curs 1, slide 23 (include); Curs 3, slide 4 (INSTALLED_APPS) | /magazin/ |  |
| 1.5 | Pagina principală cu descrierea; /info cu titlul „Informații despre server” în tab și ca h1 | `views.py` 159; `index.html` 15; `info.html` 3, 6 | Lab 1; Curs 2, slide 14 (extends, block) | /magazin/info |  |
| 1.6 | Secțiunea „Data și ora” cu data serverului în română: „Joi, 2 Octombrie 2025” | `views.py` 54, 55, 62, 67, 77; `info.html` 9 | Lab 1; Curs 3, slide 20 (strftime) | /magazin/info |  |
| 1.7 | Clasa Accesare: id autoincrementat, ip_client, url, parametri (implicit dicționar vid), data | `views.py` 80, 83, 85, 87, 93, 94; `middleware.py` 25 | Lab 1 | /magazin/log?tabel=tot |  |
| 1.8 | lista_parametri(): listă de tupluri (nume, valoare), None dacă nu e setat | `views.py` 80, 96, 102 | Lab 1 | /magazin/accesare1 |  |
| 1.9 | string_url() (URL-ul cu query string) și pagina() (doar pagina, / sau /info) | `views.py` 80, 109, 114, 116, 120 | Lab 1 | /magazin/accesare1 | peste curs: urlencode(doseq=True) refă query string-ul din dicționar; urlsplit și removeprefix scot domeniul și prefixul aplicației |
| 1.10 | calculeaza_data(format): text în română, formatul implicit cel cerut, fără cod duplicat; data din /info prin Accesare | `views.py` 80, 122, 131, 168, 175 | Lab 1 | /magazin/info |  |
| 1.11 | Middleware pentru IP-ul utilizatorilor | `middleware.py` 6, 20; `electrocasnice/settings.py` 66 | Lab 1 (get_ip); Curs 1, slide-urile 32-34 | /magazin/ |  |
| 1.12 | __str__(): „camp: valoare” cu metodele de mai sus, plus id și IP; afișat în consolă la fiecare accesare | `views.py` 80, 133; `middleware.py` 32; fereastra neagră a serverului | Lab 1 |  |  |
| 1.13 | /info?data=zi doar data, ?data=timp doar ora, prin calculeaza_data(); parametru opțional, implicit șir vid | `views.py` 80, 122, 127, 173 | Lab 1 | /magazin/info?data=zi | notă în Doc: Lab 1 cere ca metoda să întoarcă HTML-ul secțiunii; Lab 2 cere ca /info să folosească un template care extinde baza.html, deci HTML-ul secțiunii e în info.html, iar metoda întoarce textul datei |

## Laboratorul 2, Task 1

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.1.1 | /log afișează toate cererile (inclusiv /log) | `views.py` 201; `log.html` 13 | Lab 2 | /magazin/log |  |
| 2.1.2 | ?ultimele=n: ultimele n; eroare dacă nu e număr; peste numărul de accesări: toate și „Exista doar k accesari fata de n accesari cerute” | `views.py` 201, 227, 229, 234; `log.html` 38 | Lab 2 | /magazin/log?ultimele=999 |  |
| 2.1.3 | ?accesari=nr: secțiune cu numărul de accesări de la pornirea serverului | `views.py` 267; `log.html` 46 | Lab 2 | /magazin/log?accesari=nr |  |
| 2.1.4 | iduri (repetabil, separat prin virgulă) și dubluri (implicit false): iduri=2,3&iduri=5&iduri=4,2,1 dă 2,3,5,4,1 | `views.py` 179, 183, 201, 212, 215 | Lab 2 | /magazin/log?iduri=2,3&iduri=5&iduri=4,2,1 |  |
| 2.1.5 | ?accesari=detalii: listă neordonată cu data și ora fiecărei accesări | `views.py` 268; `log.html` 53 | Lab 2 | /magazin/log?accesari=detalii |  |
| 2.1.6 | Secțiunea „Parametri”: câți parametri și numele lor | `views.py` 270; `log.html` 65 | Lab 2 | /magazin/log?ultimele=3&accesari=nr |  |
| 2.1.7 | ?tabel=tot (toate proprietățile) sau ?tabel=id,url (doar coloanele cerute) | `views.py` 150, 201, 243; `log.html` 15 | Lab 2 | /magazin/log?tabel=id,url |  |
| 2.1.8 | Încă două pagini, /istoric și /despre | `urls.py` 11, 12 | Lab 2 | /magazin/istoric |  |
| 2.1.9 | Sub listă sau tabel: pagina cea mai puțin accesată și cea mai accesată | `views.py` 193, 201, 256, 271, 272; `log.html` 42 | Lab 2 | /magazin/log |  |
| 2.1.10 | /accesare[id] cu re_path, cu toate informațiile accesării | `urls.py` 10; `views.py` 276 | Curs 2, slide-urile 6-7 (re_path) | /magazin/accesare1 |  |

## Laboratorul 2, Task 2

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.2.1 | Secțiunea „Conținut” în Doc: paginile site-ului cu descriere (principala, despre, istoric, produse, contact, cos_virtual și încă două) | Google Doc, secțiunea „Conținut” | Lab 2 |  |  |
| 2.2.2 | baza.html cu header, main și footer | `baza.html` 15, 97, 109 | Curs 2, slide 14 (moștenirea template-urilor) | /magazin/ |  |
| 2.2.3 | Template pentru pagina principală care extinde baza, cu conținutul din Lab 1 | `index.html` 1 | Curs 2, slide 14 | /magazin/ |  |
| 2.2.4 | Meniu cu submeniuri spre toate paginile din Doc, un submeniu spre secțiuni de pagină, linkuri cu {% url %} | `baza.html` 21, 26 | Curs 2, slide 15 ({% url %}) | /magazin/ |  |
| 2.2.5 | nav.css în static: meniu derulant și alte reguli (fundal, responsive) | `static/css/nav.css` 118, 59, 245, 316 | Curs 2, slide-urile 18-21 (fișierele statice) | /magazin/ |  |
| 2.2.6 | Footer: IP-ul utilizatorului, prin middleware | `baza.html` 111 | Curs 1, slide-urile 32-34 | /magazin/ |  |
| 2.2.7 | Footer: copyright și datele firmei prin context processor propriu, din dicționarul FIRMA din settings | `ctx_processors.py` 6; `electrocasnice/settings.py` 84, 163, 168, 169; `baza.html` 117 | Curs 2, slide-urile 23-28 (context processors) | /magazin/ |  |
| 2.2.8 | /info, /log, /despre și celelalte extind baza.html | `info.html` 1; `log.html` 1; `despre.html` 1 | Curs 2, slide 14 | /magazin/despre |  |
| 2.2.9 | Câte o imagine în principală și în despre, din static, cu {% static %}; static împărțit pe subfoldere | `index.html` 17; `despre.html` 11 | Curs 2, slide 19 ({% static %}) | /magazin/despre |  |
| 2.2.10 | in_lucru.html extinde baza, cu titlul „In lucru” și un paragraf | `in_lucru.html` 1, 6 | Curs 2, slide 14 | /magazin/cos_virtual |  |
| 2.2.11 | Linkurile din meniu încă neimplementate au un view care randează in_lucru.html | `views.py` 292, 297, 352 | Lab 2 | /magazin/servicii |  |

## Laboratorul 2, Task 3

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.3.1 | Diagrama bazei: 5-8 entități, produs cu minim 7 atribute, categorie cu nume/descriere/culoare/siglă, 1-n și n-n, 6 tipuri de atribute, un vector, o entitate slabă, FN3 | `docs/diagrama.png`, `docs/diagrama.drawio`; secțiunea din Doc | Lab 2 |  |  |

## Laboratorul 3, Task 1

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.1.1 | Modelele din diagramă | `models.py` 11, 66, 99, 134, 264, 309, 328, 342 | Curs 3, slide-urile 10-44 | /admin/ |  |
| 3.1.2 | [5%] Minim 5 câmpuri care admit null | `models.py` 25, 41, 74, 76, 80, 89, 107, 113, 181, 189, 208, 238, 369, 375, 440, 441, 442, 445, 448, 451, 454, 458, 469, 470, 471, 519, 559, 582, 669 | Curs 3, slide 12 | /admin/magazin/produs/add/ |  |
| 3.1.3 | [5%] Minim un câmp unic, altul decât id | `models.py` 22, 71, 104, 161, 269, 366, 395, 598 | Curs 3, slide 13 | /admin/magazin/categorie/add/ |  |
| 3.1.4 | [5%] Minim un EmailField, URLField sau SlugField | `models.py` 75 | Curs 3, slide 24 | /admin/magazin/brand/add/ |  |
| 3.1.5 | [5%] Ordonare implicită la minim 2 modele | `models.py` 49, 85, 220, 285, 340, 384, 408, 526, 565, 588, 633, 655, 675 | Curs 3, slide 33 (Meta.ordering) | /admin/magazin/brand/ |  |
| 3.1.6 | [10%] Minim un câmp cu choices | `models.py` 40, 180 | Curs 3, slide-urile 29-30 | /admin/magazin/produs/add/ |  |
| 3.1.7 | [10%] Minim 4 câmpuri cu default, unul admite loc liber în formularul din admin | `models.py` 28, 193, 204 | Curs 3, slide 14 | /admin/magazin/produs/add/ |  |
| 3.1.8 | [5%] Minim 5 câmpuri cu help_text (arăți unde se afișează) | `models.py` 29, 35, 43, 115, 162, 183, 191, 199, 206, 278, 331, 400, 558 | Curs 3, slide 26 | /admin/magazin/produs/add/ |  |
| 3.1.9 | [5%] Minim un DateTimeField cu valoarea implicită data adăugării | `models.py` 134, 209; `admin.py` 128 | Curs 3, slide 18 (auto_now_add) | /admin/magazin/produs/ |  |
| 3.1.10 | [10%] Mesaje de eroare proprii în minim 5 câmpuri | `models.py` 23, 72, 78, 105, 156, 163, 172, 198, 270, 367, 396, 599; `admin.py` 41 | Curs 3, slide-urile 14-15 (error_messages) | /admin/magazin/brand/add/ | peste curs: AdminCuMesajeDinModel face ca mesajele din model să apară și în formularele din admin (decizia 0001) |
| 3.1.11 | [25%] Minim 5 constrângeri cu models.Q | `models.py` 52, 89, 124, 223, 228, 233, 238, 289, 294, 348, 411, 495, 545, 568, 609 | Curs 3, slide-urile 36 și 41 (CheckConstraint cu Q) | /admin/magazin/produs/add/ |  |
| 3.1.12 | [10%] Minim 4 câmpuri indexate | `models.py` 245, 246, 247, 302, 676; pgAdmin: indexurile tabelelor | Curs 3, slide-urile 37-38 (Meta.indexes) |  |  |
| 3.1.13 | [5%] Minim un ImageField sau FileField | `models.py` 208, 334 | Curs 3, slide-urile 19-23 | /admin/magazin/produs/add/ |  |

## Laboratorul 3, Task 2

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.2.1 | Baza de date și un user nou, creat cu comenzile din creare_user.sql | `creare_user.sql` 14; `electrocasnice/settings.py` 103; pgAdmin | Lab 3 |  |  |
| 3.2.2 | Superuser nou și logare în admin | contul `admin` (createsuperuser) | Curs 3 | /admin/ |  |
| 3.2.3 | Minim 10 produse și minim 5 rânduri în celelalte tabele, introduse din admin | baza de date; `date/backup.sql` | Lab 3 | /admin/magazin/produs/ |  |
| 3.2.4 | Numele la plural corecte | `models.py` 48, 84, 120, 219, 284, 339, 383, 407, 462, 475, 492, 525, 541, 564, 587, 606, 632, 654, 674 | Curs 3, slide 33 (verbose_name_plural) | /admin/ |  |
| 3.2.5 | Afișare relevantă în admin (__str__) pentru fiecare model | `models.py` 58, 95, 130, 252, 305, 354, 386, 417, 477, 501, 528, 551, 574, 590, 615, 635, 657, 678; `admin.py` 59, 76, 83, 90, 105, 181, 193, 200, 211, 257, 264, 277, 286, 293, 300, 310, 318, 326 | Curs 3, slide 39 (__str__) | /admin/magazin/promotie/ |  |

## Laboratorul 3, Task 3

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.3.1 | Proiectul pe GitHub, linkul în tabel, câte un commit pe etapă, cu -m | GitHub; `git log` | Lab 3 |  |  |

## Laboratorul 4, Task admin

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.1.1 | Altă ordine a coloanelor la minim un model; o caracteristică a entității legate 1-n | `admin.py` 106, 109, 116, 153 | Curs 4, slide 3 (list_display, notația cu __) | /admin/magazin/produs/ |  |
| 4.1.2 | @admin.display și format_html: o coloană formatată | `admin.py` 10, 158, 66 | Curs 4, slide 6 | /admin/magazin/produs/ |  |
| 4.1.3 | Câmp de căutare după două câmpuri la fiecare model, cu search_help_text | `admin.py` 62, 79, 86, 93, 120, 186, 196, 203, 218, 260, 268, 281, 289, 296, 303, 314, 321, 329, 63, 80, 87, 94, 121, 187, 197, 204, 219, 261, 269, 282, 290, 297, 304, 315, 322, 330 | Curs 4, slide 4 | /admin/magazin/produs/?q=bosch |  |
| 4.1.4 | La un model, ordonare crescătoare sau descrescătoare după o coloană aleasă | `admin.py` 122 | Curs 4, slide 4 (ordering) | /admin/magazin/produs/ |  |
| 4.1.5 | Filtre laterale la minim un model | `admin.py` 119, 267, 280, 313 | Curs 4, slide 3 (list_filter) | /admin/magazin/produs/ |  |
| 4.1.6 | 5 itemi pe pagină la un tabel cu mai mult de 5 intrări | `admin.py` 123 | Curs 4, slide 4 (list_per_page) | /admin/magazin/produs/ |  |
| 4.1.7 | Formular în minim 2 secțiuni, una colapsabilă (doar câmpuri opționale) | `admin.py` 106, 132, 147 | Curs 4, slide 11 (fieldsets) | /admin/magazin/produs/add/ |  |
| 4.1.8 | Titlul tab-ului, textul din antet, titlul paginii principale, „View site” spre aplicație | `admin.py` 35, 36, 37, 38 | Curs 4, slide 15 | /admin/ |  |
| 4.1.9 | Stilizarea adminului: fundalul paginii, al meniului, sigla din header, rândul selectat, breadcrumbs | `templates/admin/base_site.html` 20, 22, 21, 51; `electrocasnice/settings.py` 76 | Curs 4, slide 17 (base_site.html) | /admin/ |  |
| 4.1.10 | Minim 2 acțiuni la un model (export CSV sau JSON, actualizarea unui câmp) | `admin.py` 106, 129, 164, 175 | Curs 4, slide 9 (actions) | /admin/magazin/produs/ |  |

## Laboratorul 4, Task bonus

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.2.1 | Bonus: script care generează INSERT-uri cu date aleatoare, dar valide, pentru produse | `management/commands/genereaza_produse.py` 116, 128, 154; `python manage.py genereaza_produse`; `date/produse_generate.sql` | Curs 5, slide 36 (comenzi manage.py) |  | peste curs: BaseCommand: comanda proprie pentru manage.py |

## Laboratorul 4, Task QuerySets

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.3.1 | Namespacing: template-urile în templates/magazin/, render("magazin/sablon.html") | `views.py` 160 | Curs 2, slide 9 | /magazin/ |  |
| 4.3.2 | Pagina cu toate produsele: chenar, nume, câteva specificații, imagine (implicit „imagine indisponibilă”), categoria | `views.py` 495; `produs_card.html` 5, 13 | Curs 4, slide-urile 19-23 (QuerySet) | /magazin/produse |  |
| 4.3.3 | Link în nume spre pagina produsului (get_absolute_url); pagină de eroare pentru produs inexistent | `models.py` 257; `views.py` 508, 512; `produs.html` 11 | Curs 4, slide 27 (DoesNotExist) | /magazin/produse/1 |  |
| 4.3.4 | „Produse din aceeași categorie”: K aleatoare (nume, imagine, preț), click duce la produs | `electrocasnice/settings.py` 180; `views.py` 527; `produs.html` 70 | Curs 4, slide 22 (order_by("?")) | /magazin/produse/1 |  |
| 4.3.5 | Parametru de sortare a/d și parametru pentru coloană (o singură coloană) | `views.py` 361, 417, 421; `produse.html` 21 | Curs 4, slide 22 (order_by) | /magazin/produse?coloana=pret&sort=d |  |
| 4.3.6 | stoc și taguri (ArrayField); STOC_MIN în setări; produsele cu stoc limitat marcate | `models.py` 196, 202, 259; `electrocasnice/settings.py` 53, 176; `stoc.html` 4 | Curs 3, slide 44 (ArrayField) | /magazin/produse?coloana=stoc&sort=a |  |
| 4.3.7 | Tagurile ca linkuri (în listă și în pagina produsului); click adaugă un parametru în URL | `templatetags/magazin_taguri.py` 18; `produs_card.html` 23 | Lab 4 | /magazin/produse?tag=NoFrost | peste curs: tagul simplu adauga_tag construiește linkul cu tagul în plus, păstrând restul parametrilor |
| 4.3.8 | Filtrare după mai multe taguri (toate cele active); tagurile active deasupra, cu „x” | `views.py` 387; `produse.html` 74; `templatetags/magazin_taguri.py` 28 | Curs 4, slide 21 (__contains) | /magazin/produse?tag=NoFrost&tag=Inverter | peste curs: tagul simplu scoate_tag face linkul fără tagul pe care s-a dat „x” |
| 4.3.9 | Paginator cu PROD_PER_PAG; „pagina X din Y” sus și jos; anterior/următor; „Se afișează produsele între k și k+n din x”; linkurile păstrează sortarea și filtrarea | `views.py` 429, 431; `electrocasnice/settings.py` 178; `paginare.html` 1, 5, 9; `produse.html` 81 | Curs 4, slide-urile 29-31 (Paginator) | /magazin/produse?coloana=pret&sort=d&pagina=2 | peste curs: {% querystring %} schimbă doar parametrul pagina și îi păstrează pe ceilalți |
| 4.3.10 | /categorii/nume_categorie: produsele categoriei, același template, detalii despre categorie | `urls.py` 19; `views.py` 499, 505; `produse.html` 9 | Lab 4 | /magazin/categorii/Frigidere |  |
| 4.3.11 | Meniul „Categorii” generat din tabel, doar categoriile cu produse | `ctx_processors.py` 11, 14; `baza.html` 46 | Curs 2, slide-urile 23-28 (context processors); Curs 3, slide 35 (__isnull) | /magazin/ | peste curs: distinct() scoate categoria repetată: filtrul pe relația inversă dă câte un rând pentru fiecare produs al ei |
| 4.3.12 | Culoarea și iconul categoriei din baza de date, vizibile în afișarea produselor | `produs_card.html` 3, 9; `static/css/produse.css` 143 | Lab 4 | /magazin/produse |  |
| 4.3.13 | Pagina categoriei cu culoarea și iconul; paginare, sortare și taguri doar în categorie; categoria din produs e link spre ea | `produse.html` 9; `views.py` 376; `produs_card.html` 8 | Lab 4 | /magazin/categorii/Frigidere?coloana=pret&sort=a |  |

## Laboratorul 5, Task 1: mesajele

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.1.1 | Fiecare tip de mesaj de minim 2 ori, justificat în Doc | `views.py` 314, 345, 395, 406, 408, 412, 453, 627, 629, 630, 633, 714, 718, 755, 761, 847, 890, 899, 902, 908, 919, 930, 932, 946 | Curs 5, slide-urile 3-7 (setările, inclusiv `MESSAGE_LEVEL` pe slide-ul 4, `messages.add_message`, afișarea în template, redirect cu mesaje) | /magazin/contact |  |
| 5.1.2 | Stil CSS propriu pentru fiecare tip | `electrocasnice/settings.py` 197, 205; `static/css/nav.css` 352, 361, 368, 375, 382; `baza.html` 102 | Curs 5, slide 6 (`message.tags` în template) | /magazin/contact |  |

## Laboratorul 5, Task 2: filtrarea produselor

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.2.1 | Filtre pentru toate câmpurile, cu forms.Form, pe ambele pagini | `forms.py` 238; `views.py` 390, 398; `produse.html` 20 | Curs 5, slide-urile 9-13 (clasa Form, view cu formular, afișarea în template) | /magazin/produse?pret_min=1000&pret_max=3000 |  |
| 5.2.2 | Produsele filtrate, mesaj dacă nu există | `views.py` 448; `produse.html` 91 | Curs 5, slide-urile 11-12; filtrele pe QuerySet din Lab 4 | /magazin/produse?nume=Inexistent |  |
| 5.2.3 | Tot ce mergea înainte merge în continuare | `views.py` 398, 426, 429; `produse.html` 24, 39; `paginare.html` 1, 5, 9 | Lab 4 (paginare, sortare, taguri) | /magazin/produse?coloana=pret&sort=d&pret_min=500&pagina=2 |  |
| 5.2.4 | Widgetul potrivit tipului de câmp | `forms.py` 238, 264, 268, 305, 309, 313, 314 | Curs 5, slide 10 și 16 (widget) și 21 (proprietățile câmpurilor) | /magazin/produse |  |
| 5.2.5 | Minim 3 validări pe câmpuri, cu mesaje proprii | `forms.py` 238, 342, 348, 354, 360 | Curs 5, slide-urile 16-19 (validarea, `clean_<camp>`, erorile în template) | /magazin/produse?nume=%3F%3F&adaugat_dupa=2099-01-01&pret_min=5&pret_max=1 |  |
| 5.2.6 | Un filtru pe un ForeignKey | `forms.py` 238, 264; `views.py` 465 | Curs 5, slide 9; relațiile din Lab 3 | /magazin/produse?brand=1 |  |
| 5.2.7 | Produse pe pagină, cu avertisment la repaginare | `forms.py` 238, 319, 328; `views.py` 401, 406 | Curs 5, slide-urile 3-7 (mesaje) | /magazin/produse?pe_pagina=12&pe_pagina_anterior=6 |  |
| 5.2.8 | 1, 2 sau 3 coloane; grid complet | `forms.py` 238, 323; `views.py` 403; `produse.html` 83; `static/css/produse.css` 290 | Curs 5, slide 9 (ChoiceField) | /magazin/produse?coloane=2 |  |
| 5.2.9 | Categoria: setată, ascunsă, readonly, verificată la server | `forms.py` 337; `views.py` 453 | Curs 5, slide 10 (widget); câmpurile ascunse din `produse.html` | /magazin/categorii/Frigidere?categorie=999999 |  |
| 5.2.10 | Reset cu confirmare | `produse.html` 64; `views.py` 395 | HTML/JS simplu | /magazin/produse?resetat=1 |  |

## Laboratorul 5, Task 3: pagina de contact

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.3.0 | Pagina de contact, fără model | `forms.py` 32; `views.py` 610; `contact.html` 11 | Curs 5, slide-urile 9-13 | /magazin/contact |  |
| 5.3.1 | Nume și prenume (0.1) | `forms.py` 32, 36, 44 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.2 | CNP cu contor de cifre (0.2) | `forms.py` 52; `static/js/contact.js` 6 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.3 | Data nașterii cu calendar (0.1) | `forms.py` 32, 63 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.4 | E-mail și confirmare (0.1) | `forms.py` 32, 69, 73 | Curs 5, slide 17 (exemplul de la curs cu e-mailul, în `clean()`) | /magazin/contact |  |
| 5.3.5 | Telefon (0.1) | `forms.py` 32, 78 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.6 | Tipul mesajului (0.1) | `forms.py` 86 | Curs 5, slide 9 | /magazin/contact | peste curs: ModelChoiceField cu empty_label: valorile vin din tabel, iar „neselectat” e opțiunea goală |
| 5.3.7 | Departamentul, dependent de tip (0.3) | `models.py` 361, 390, 403; `migrations/0002_departamente_tipuri_mesaje.py` 19; `static/js/contact.js` 35 | Curs 3 (modele, M:N); Curs 5, slide 9 | /magazin/contact | peste curs: json_script trimite legăturile tip → departamente către contact.js |
| 5.3.8 | Subiect, zile de așteptare, mesaj (0.05 fiecare) | `forms.py` 32, 101, 110, 123 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.9 | Trei imagini care apar pe rând (0.35) | `forms.py` 130; `static/js/contact.js` 15; `contact.html` 11 | Curs 5, slide 21; `request.FILES` | /magazin/contact |  |
| 5.3.10 | Acord GDPR, submit blocat (0.2) | `forms.py` 134; `static/js/contact.js` 27 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.11 | Codul cererii, ascuns (0.2) | `forms.py` 139; `validatori.py` 115; `views.py` 635 | Curs 5, slide 10 (widget-urile; aici `HiddenInput`) | /magazin/contact |  |
| 5.3.12 | Butoane și eticheta de semnătură (0.1) | `contact.html` 33, 34; `forms.py` 124 | HTML | /magazin/contact |  |
| 5.3.13 | Cum se scriu validările | `validatori.py` 24, 30, 36; `forms.py` 38, 48, 519, 521, 582, 584 | Curs 5, slide-urile 16-18 și 22 (validatoare personalizate) | /magazin/contact |  |
| 5.3.14 | Expeditorul e major (0.1) | `forms.py` 32, 143; `validatori.py` 77, 86 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.15 | Mesajul: cuvinte și linkuri (0.3) | `forms.py` 149; `validatori.py` 16, 36 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.16 | Tip și departament din tabel, nu „neselectat” (0.2) | `forms.py` 32, 86, 91, 93, 98, 159, 164, 167, 170 | Curs 5, slide 18 (`error_messages` în câmpurile formularului) | /magazin/contact |  |
| 5.3.17 | CNP valid (0.2) | `forms.py` 173; `validatori.py` 96 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.18 | E-mail temporar respins (0.1) | `forms.py` 26, 32, 185 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.19 | Literă mare la început, doar litere, spații, cratimă (0.2) | `validatori.py` 24; `forms.py` 32, 36, 38, 44, 48, 103 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.20 | Literă mare după spațiu sau cratimă (0.1) | `validatori.py` 30 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.21 | Acordul GDPR verificat la server (0.1) | `forms.py` 191 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.22 | Codul cererii verificat (0.2) | `forms.py` 198; `validatori.py` 120 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.23 | Validările din clean() | `forms.py` 32, 206 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23a | E-mailul și confirmarea coincid (0.1) | `forms.py` 210 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact | peste curs: add_error pune eroarea lângă câmpul greșit, nu deasupra formularului |
| 5.3.23b | Semnătura (0.1) | `forms.py` 216 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23c | Zilele de așteptare după tip (0.4) | `forms.py` 220 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23d | CNP-ul și data nașterii (0.1) | `forms.py` 224 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23e | Tipul și departamentul se potrivesc (0.3) | `forms.py` 228 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.24 | Vârsta în loc de data nașterii (0.1) | `views.py` 572, 585 |  | /magazin/contact |  |
| 5.3.25 | Mesajul în HTML (0.2) | `views.py` 560, 566 |  | /magazin/contact |  |
| 5.3.26 | Literă mare după . ? ! ... (0.1) | `views.py` 564 |  | /magazin/contact | peste curs: re.sub cu o funcție lambda face litera mare după . ? ! |
| 5.3.27 | Câmpul urgent (0.1) | `views.py` 573 |  | /magazin/contact |  |
| 5.3.28 | Folderul Mesaje_nerezolvate (0.2) | `views.py` 540, 543, 545, 547, 551, 555 | Python, modulul `os` | /magazin/contact |  |
| 5.3.29 | Fișierul JSON (0.1) | `views.py` 569, 581, 582, 587, 606 | Curs 5, slide-urile 38-41 (json) | /magazin/contact |  |
| 5.3.30 | Numele fișierului (0.1) | `views.py` 604 |  | /magazin/contact |  |
| 5.3.31 | IP-ul, data și ora (0.1) | `views.py` 600, 601 |  | /magazin/contact |  |
| 5.3.32 | Ruta /mesaje (0.3) | `urls.py` 25; `views.py` 645; `mesaje.html` 33 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |
| 5.3.33 | Marcaje vizuale (0.2) | `mesaje.html` 28; `static/css/nav.css` 495, 515 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |

## Laboratorul 5, Task 4: ModelForm

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.4.1 | ModelForm cu Meta.model = Produs | `forms.py` 371, 413; `views.py` 700; `urls.py` 17 | Curs 5, slide-urile 23-25 | /magazin/produse/adauga |  |
| 5.4.2 | Unele coloane, nu toate | `forms.py` 371, 415 | Curs 5, slide 24 | /magazin/produse/adauga |  |
| 5.4.3 | Două câmpuri suplimentare care calculează o coloană | `forms.py` 371, 385, 398; `views.py` 712 | Curs 5, slide 33 (câmpuri suplimentare) | /magazin/produse/adauga |  |
| 5.4.4 | Etichete proprii la minim 2 câmpuri | `forms.py` 371, 419 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.5 | Minim 3 câmpuri cu validare proprie | `forms.py` 371, 457, 463, 469 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.6 | Minim o validare pe tot formularul | `forms.py` 371, 476, 479 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.7 | Două funcții externe prin validators, una refolosită | `forms.py` 371, 381, 453; `validatori.py` 44, 50 | Curs 5, slide 22 | /magazin/produse/adauga |  |
| 5.4.8 | Toate mesajele de eroare proprii | `forms.py` 371, 428 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.9 | Minim 2 câmpuri cu help_text | `forms.py` 371, 389, 424 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.10 | Salvare cu commit=False | `views.py` 709, 713 | Curs 5, slide 29 | /magazin/produse/adauga |  |
| 5.4.11 | Documentația | `docs/capitol_lab5.md` 37, 49, 51 |  | /magazin/produse/adauga |  |

## Laboratorul 6: diagrama

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 6.1.1 | Diagrama finală păstrează entitățile vechi | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.2 | Utilizator și Profil | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc | Curs 6, slide 35 (Profil 1:1) și 36 (AbstractUser) |  |  |
| 6.1.3 | Comanda și produsele ei | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc | Curs 3 (M:N; aici cu `through`) |  |  |
| 6.1.4 | Angajat și Departament | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.5 | Încă 3 entități | `docs/diagrama_utilizatori.png`, `docs/diagrama_utilizatori.drawio`; imaginea din Doc |  |  |  |
| 6.1.6 | Capitolul „Utilizatori” din Doc | `docs/capitol_utilizatori.md`, de lipit în Doc |  |  | ⚠️ textul e scris; îl lipește studentul în Doc, cu imaginea |

## Laboratorul 6: utilizatorii

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 6.2.1 | Backup-ul, primul pas | `backup.bat` 21, 23; `date/backup.sql` | Curs 6, slide-urile 3-5 |  |  |
| 6.2.2 | Modelele noi, resetarea bazei, migrările | `models.py` 432, 465, 481, 505, 532, 555, 578, 594; `electrocasnice/settings.py` 186 | Curs 6, slide-urile 6 și 36 | /admin/ |  |
| 6.2.3 | Formularul de înregistrare | `forms.py` 514, 524, 526, 531, 533, 550, 491, 502, 510; `validatori.py` 90, 62, 68; `views.py` 746, 751 | Curs 6, slide-urile 20-26 | /magazin/inregistrare |  |
| 6.2.4 | Login și logout | `forms.py` 554, 557; `views.py` 851, 866, 906; `baza.html` 68, 73 | Curs 6, slide-urile 14-16 (checkbox-ul „rămâneți logat” e chiar exemplul de la curs), 17-18 (login, logout) și 44 (durata sesiunii) | /magazin/login |  |
| 6.2.5 | Profilul, din sesiune; schimbarea parolei și a datelor | `views.py` 727, 743, 913, 924, 929, 939, 944; `forms.py` 578, 604, 611; `profil.html` 11 | Curs 6, slide-urile 27-31 (parola) și 42-43 (`request.session`) | /magazin/profil |  |

## Laboratorul 7, Task 1: confirmarea e-mailului

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.1.1 | Câmpurile cod (șir de maxim 100, poate fi null) și email_confirmat (boolean, nenul, implicit fals) în Utilizator | `models.py` 432, 445, 446; `migrations/0003_confirmare_email.py` 27 | Curs 3 (câmpuri, null, default); Curs 6, slide 36 (modelul de utilizator) | /admin/magazin/utilizator/ |  |
| 7.1.2 | La înregistrare, un șir aleator alfanumeric pus în câmpul cod | `views.py` 776, 784, 746, 754 | Lab 7 | /magazin/inregistrare | peste curs: get_random_string din django.utils.crypto dă un șir aleator de litere și cifre |
| 7.1.3 | Template-ul mailului: „bun venit”, numele, prenumele, username-ul și linkul /confirma_mail/cod/ | `emailuri/confirmare.txt` 1, 6; `emailuri/confirmare.html` 16; `views.py` 776, 791, 798; `urls.py` 34 | Curs 7, slide-urile 14-16 (render_to_string, EmailMultiAlternatives) | /magazin/inregistrare | peste curs: build_absolute_uri pune http://127.0.0.1:8000 în fața căii, ca linkul să meargă din clientul de e-mail · notă în Doc: linkul are / la final (/confirma_mail/cod/), cum scrie formatul din fișă; exemplul din fișă nu îl are |
| 7.1.4 | O imagine cu sigla site-ului în mail | `emailuri/confirmare.html` 7; `views.py` 776, 802, 803, 805 | Curs 7, slide 17 (MIMEImage, cid) | /magazin/inregistrare |  |
| 7.1.5 | Click pe link: utilizatorul cu acel cod are email_confirmat = True | `views.py` 822, 824, 833; linkul din mail | Lab 7; Curs 4 (filter) |  |  |
| 7.1.6 | Pagina de după confirmare: bun venit, ce poate face utilizatorul, link spre profil | `confirma_mail.html` 20, 30; linkul din mail | Lab 7 |  |  |
| 7.1.7 | A doua vizită pe același link: mesajul că e-mailul a fost deja confirmat | `views.py` 822, 828; `confirma_mail.html` 17; linkul din mail, deschis a doua oară | Lab 7 |  |  |
| 7.1.8 | Login înainte de confirmarea e-mailului: mesaj de eroare | `forms.py` 554, 561, 566, 574 | Curs 6, slide-urile 12-15 (AuthenticationForm) | /magazin/login | peste curs: confirm_login_allowed e metoda prin care AuthenticationForm refuză un cont valid (ca la conturile inactive) |
| 7.1.9 | Lângă eroare, butonul care retrimite mailul de confirmare | `views.py` 851, 878, 839, 845; `login.html` 30; `urls.py` 36 | Lab 7 | /magazin/login |  |
| 7.1.10 | cod_generat_la: linkul e valabil 24 de ore; după expirare, se poate cere un cod nou | `models.py` 432, 448; `electrocasnice/settings.py` 264; `views.py` 816, 818, 822, 830; `confirma_mail.html` 13; linkul din mail, după 24 de ore | Lab 7; datetime.timedelta |  |  |
| 7.1.11 | Conturile create înainte de Lab 7 sunt marcate confirmate, ca să se poată loga | `migrations/0005_conturi_vechi_confirmate.py` 8; migrarea 0005 | Curs 3 (migrări) |  | notă în Doc: nu e o cerință din fișă: fără ea, contul admin n-ar mai putea intra pe site după Task 1 |

## Laboratorul 7, Task 2: vizualizări și oferte

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.2.1 | Tabelul vizualizări: utilizatorul (foreign key), produsul (foreign key) și data vizualizării | `models.py` 622, 626, 627, 628; `migrations/0006_vizualizari.py` 16 | Curs 3 (ForeignKey, auto_now_add) | /admin/magazin/vizualizare/ |  |
| 7.2.2 | Vizualizarea se salvează doar pe pagina proprie a produsului | `views.py` 508, 516, 517 | Lab 7; Curs 6 (request.user.is_authenticated) | /magazin/produse/1 |  |
| 7.2.3 | Doar ultimele N vizualizări ale fiecărui utilizator; N în settings.py, importat de acolo | `electrocasnice/settings.py` 236; `views.py` 508, 520 | Lab 7 | /magazin/produse/1 |  |
| 7.2.4 | La o vizualizare nouă, peste N se șterge cea mai veche | `views.py` 508, 519, 521 | Curs 4 (order_by, first, delete) | /magazin/produse/1 |  |
| 7.2.5 | Tabelul de oferte: nume, data_creare, data_expirare și încă 2 câmpuri (procentul și codul) | `models.py` 639, 643, 644, 645, 647, 648, 650 | Curs 3 (modele); decizia 0002 (tabel separat de Promotie) | /admin/magazin/oferta/ | notă în Doc: tabelul se numește Oferta, separat de Promotie din Lab 3, care e în diagrama acceptată |
| 7.2.6 | O ofertă e valabilă pentru mai multe categorii; minim 2 template-uri de mail text, cu subiectul, data expirării și alte date | `electrocasnice/settings.py` 240; `emailuri/oferta_frigidere.txt` 1, 9; `emailuri/oferta_masini_de_spalat_rufe.txt` 8; `emailuri/oferta_cuptoare.txt` 7; templates/magazin/emailuri/oferta_*.txt | Curs 7, slide-urile 14 și 23 (render_to_string, text simplu) |  |  |
| 7.2.7 | Pagina /promotii: subiect, mesaj, nume, timp, categoriile ca alegere multiplă (doar cele cu template, implicit toate) și câmpurile procent și cod | `forms.py` 618, 621, 623, 624, 626, 630, 637, 640, 645, 647; `views.py` 310; `promotii.html` 9 | Curs 5 (formulare); ModelMultipleChoiceField, CheckboxSelectMultiple | /magazin/promotii | peste curs: ModelMultipleChoiceField cu CheckboxSelectMultiple: alegerea multiplă din tabelul de categorii |
| 7.2.8 | La submit, oferta se salvează și se aleg, pe fiecare categorie, utilizatorii cu minim K vizualizări (K < N) | `electrocasnice/settings.py` 237; `views.py` 301, 305, 310, 320, 326 | Lab 7; Curs 4 (filter pe relații, count) | /magazin/promotii |  |
| 7.2.9 | Utilizatorii grupați pe categorii; toate mailurile trimise printr-un singur send_mass_mail() | `views.py` 310, 331, 341, 343 | Curs 7, slide-urile 21-23 (send_mass_mail) | /magazin/promotii |  |

## Laboratorul 7, Task 3: securitate

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.3.1 | mail_admins(), minim 2 administratori în settings.py, mailuri în text și HTML, subiectul într-un h1 roșu | `electrocasnice/settings.py` 247, 248, 249, 252, 254; `securitate.py` 14, 19; `emailuri/admini.html` 5; settings.py; mailurile din emailuri/ | Curs 7, slide-urile 24-27 (mail_admins, ADMINS, SERVER_EMAIL) |  |  |
| 7.3.2 | K1 logări eșuate în mai puțin de MIN minute: mail „Logari suspecte” la administratori, cu username-ul și IP-ul | `securitate.py` 56, 63, 66; `views.py` 851, 874 | Curs 7, slide-urile 24-27 (mail_admins) | /magazin/login |  |
| 7.3.3 | În același timp, utilizatorul primește un mail să își schimbe parola | `securitate.py` 56, 72; `emailuri/schimba_parola.txt` 4 | Curs 7, slide-urile 6-10 (send_mail) | /magazin/login |  |
| 7.3.4 | Încercările eșuate se detectează și după repornirea serverului: stau în baza de date | `models.py` 664, 668, 669, 670; `securitate.py` 56, 59 | Curs 3 (modele) | /admin/magazin/incercarelogin/ |  |
| 7.3.5 | Peste K2 încercări contul e suspendat și se deblochează automat la prima încercare de login după T; mesaj lângă formular | `models.py` 432, 451; `securitate.py` 56, 81, 82, 40, 45, 46; `login.html` 10 | Lab 7; datetime.timedelta | /magazin/login |  |
| 7.3.6 | Deblocarea la cererea utilizatorului: butonul din mesajul de lângă formular trimite un mail cu link de confirmare | `login.html` 16; `views.py` 882, 888; `securitate.py` 107, 109, 111; `urls.py` 38, 44 | Curs 7, slide-urile 6-10 (send_mail cu html_message) | /magazin/login |  |
| 7.3.7 | Contul suspendat: mesaj clar cu data și ora deblocării automate și opțiunea de deblocare prin mail; în mail, linkul „cere deblocare” | `login.html` 11; `securitate.py` 56, 88; `emailuri/suspendare.html` 8 | Curs 7, slide-urile 6-10 (send_mail cu html_message) | /magazin/login |  |
| 7.3.8 | Linkul de deblocare e de unică folosință și expiră și odată cu deblocarea automată (după T) | `models.py` 432, 454; `views.py` 894, 896, 897, 901; `securitate.py` 98, 102; linkul din mailul de deblocare | Lab 7 |  |  |
| 7.3.9 | K1, K2, MIN și T în settings.py, preluate de acolo | `electrocasnice/settings.py` 258, 259, 260, 261; settings.py | Lab 7 |  |  |
| 7.3.10 | Un login reușit resetează încercările eșuate | `securitate.py` 51, 53; `views.py` 851, 863 | Lab 7 | /magazin/login |  |
| 7.3.11 | Încercările prea vechi se șterg la următoarea încercare de login a aceluiași utilizator | `securitate.py` 33, 37; `views.py` 851, 856 | Curs 4 (filter cu __lt, delete) | /magazin/login |  |
| 7.3.12 | Înregistrarea cu username-ul admin: refuzată cu mesaj în formular și mail „cineva incearca sa ne preia site-ul” cu e-mailul folosit | `forms.py` 514, 542, 546, 547; `views.py` 746, 764, 767 | Curs 5, slide 16 (clean_<camp>); Curs 7, slide 27 | /magazin/inregistrare |  |
| 7.3.13 | O zonă de cod în try...except trimite eroarea administratorilor, pe fundal roșu în HTML; motivul e în Doc | `views.py` 610, 615, 617, 621; `emailuri/admini.html` 8 | Curs 7, slide-ul 27 (try/except cu mail_admins) | /magazin/contact | notă în Doc: de ce trebuie să afle administratorii: textul e în docs/note_doc.md |

## Laboratorul 7, Task 4: logging

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 7.4.1 | Sistem de logging cu formatele verbose și simple din curs | `electrocasnice/settings.py` 300, 304, 308, 309; settings.py | Curs 7, slide-urile 29-31 (LOGGING, formatters) |  |  |
| 7.4.2 | Toate cele 5 niveluri: DEBUG, INFO, WARNING, ERROR, CRITICAL | `electrocasnice/settings.py` 278, 300, 321, 323; `views.py` 52; settings.py, views.py | Curs 7, slide-urile 32 și 35 |  |  |
| 7.4.3 | WARNING, ERROR și CRITICAL în consolă, în formatul simple | `electrocasnice/settings.py` 316; fereastra neagră a serverului | Curs 7, slide-urile 30-31 (StreamHandler) |  |  |
| 7.4.4 | Câte un fișier pentru fiecare nivel (debug.log ... critical.log), în formatul verbose | `electrocasnice/settings.py` 281, 287, 288, 290, 295, 296; `.gitignore` 28; folderul loguri/ (nu intră în git) | Curs 7, slide-urile 30 și 33 (FileHandler) |  | peste curs: filtrul CallbackFilter păstrează în fiecare fișier doar nivelul lui; fără el, debug.log ar primi toate nivelurile |
| 7.4.5 | Formatul verbose afișează și funcția, linia și id-ul procesului | `electrocasnice/settings.py` 305; loguri/*.log | Curs 7, slide-ul 31 (atributele LogRecord) |  |  |
| 7.4.6 | DEBUG în 2 locuri: filtrele primite și produsele rămase; codul de confirmare generat | `views.py` 410, 788 | Curs 7, slide-ul 35 | /magazin/produse?pret_min=10 |  |
| 7.4.7 | INFO în 2 locuri: un cont nou; un login reușit | `views.py` 344, 753, 869 | Curs 7, slide-urile 28 și 35 | /magazin/login |  |
| 7.4.8 | WARNING în 2 locuri: un login eșuat; o pagină de produs sau categorie inexistentă | `views.py` 372, 873 | Curs 7, slide-urile 28 și 35 | /magazin/login |  |
| 7.4.9 | ERROR în 2 locuri: mailul de confirmare care nu pleacă; un mesaj de contact salvat stricat | `views.py` 681, 811 | Curs 7, slide-urile 28 și 35 | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |
| 7.4.10 | CRITICAL în 2 locuri: un mesaj de contact care nu se poate salva; folderul mesajelor care nu se poate folosi | `views.py` 619, 672 | Curs 7, slide-urile 28 și 35 | /magazin/contact |  |

## Laboratorul 8, Task 1: pagina 403

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.1.1 | Template pentru eroarea 403, cu mesajul că accesul la resursa curentă nu e permis | `403.html` 9; `views.py` 956, 963 | Curs 8, slide-urile 26-27 (HttpResponseForbidden cu template) | /magazin/interzis | peste curs: render_to_string în loc de render (slide-ul 27): un răspuns întreg pus în HttpResponseForbidden închide conexiunea la baza de date |
| 8.1.2 | „Salut [username]” pentru un utilizator logat, „Salut preastimate anonim” altfel, decis în template | `403.html` 7 | Curs 6 (user.is_authenticated în template) | /magazin/interzis |  |
| 8.1.3 | Variabila titlu într-un h1; dacă e vidă, „Eroare 403” | `403.html` 8 | Curs 2 (if în template) | /magazin/interzis |  |
| 8.1.4 | Variabila mesaj_personalizat, după motivul erorii 403 | `403.html` 10; `views.py` 971, 973 | Lab 8 | /magazin/interzis |  |
| 8.1.5 | N_MAX_403 în settings.py, mai mare strict ca 1 | `electrocasnice/settings.py` 269; settings.py | Lab 8 |  |  |
| 8.1.6 | Numărul de accesări ale paginii 403 din sesiunea curentă; peste N_MAX_403, un avertisment roșu | `views.py` 956, 959; `403.html` 12; `static/css/nav.css` 530 | Curs 6 (request.session) | /magazin/interzis |  |
| 8.1.7 | Calea /interzis duce direct la pagina 403 | `urls.py` 40; `views.py` 971 | Lab 8 | /magazin/interzis |  |

## Laboratorul 8, Task 2: grupuri și permisiuni

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.2.1 | Utilizatorul personalizat în admin: după username și parolă, ecranul următor arată câmpurile suplimentare; un astfel de utilizator creat | `admin.py` 212, 221, 222, 224 | Curs 8, slide-ul 25 (UserAdmin); Curs 4 (fieldsets) | /admin/magazin/utilizator/add/ |  |
| 8.2.2 | Grupul „Administratori_produse” cu toate drepturile pe produse și un utilizator cu parolă cunoscută în el | `migrations/0010_grupuri_lab8.py` 23, 24, 8, 42 | Curs 8, slide-urile 16-17 (Group, permissions.add, groups.add) | /admin/auth/group/ | peste curs: create_permissions creează permisiunile modelelor chiar în migrare, ca grupurile să le poată primi |
| 8.2.3 | /produse/adauga fără drept: HttpResponseForbidden cu pagina 403, „Eroare adaugare produse” și „Nu ai voie să adaugi electrocasnice” | `views.py` 700, 702, 703 | Curs 8, slide-urile 10 (has_perm) și 26-27 (HttpResponseForbidden) | /magazin/produse/adauga |  |
| 8.2.4 | Grupul „Administratori_site” cu toate drepturile; doar el deschide /log și /info | `migrations/0010_grupuri_lab8.py` 26, 27; `views.py` 163, 165, 168, 169, 201, 202 | Curs 8, slide-urile 16 și 19 (groups.filter(name=...).exists()) | /magazin/log | notă în Doc: superuserii existenți (admin) sunt puși în Administratori_site de aceeași migrare, ca să poată deschide /log și /info |
| 8.2.5 | În meniu, linkurile spre /info, /log și adăugarea produselor apar doar celor care au dreptul | `baza.html` 37, 84; `ctx_processors.py` 21; `electrocasnice/settings.py` 88 | Curs 8 (has_perm); Curs 2 (context processors, if în template) | /magazin/ |  |

## Laboratorul 8, Task 3: oferta

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.3.1 | Permisiunea vizualizeaza_oferta, creată în program, cu o descriere | `migrations/0011_permisiune_oferta.py` 11, 12, 13 | Curs 8, slide-urile 6-7 (Permission.objects.create, ContentType) | /admin/auth/group/ |  |
| 8.3.2 | Pe o pagină, cu JavaScript, un banner animat „oferta reducere 50%” apare aleator (30%), doar pentru utilizatorii logați | `index.html` 7, 10; `static/js/banner_oferta.js` 4; `static/css/nav.css` 554 | Lab 8; JavaScript (Math.random), CSS @keyframes | /magazin/ |  |
| 8.3.3 | Click pe banner: utilizatorul logat primește permisiunea și e redirecționat spre pagina „oferta” | `views.py` 979, 984, 985; `urls.py` 43; `oferta.html` 7 | Curs 8, slide-urile 8-9 (user_permissions.add) | /magazin/ |  |
| 8.3.4 | Permisiunea dispare automat la delogare | `views.py` 995, 996, 1000; logout | Curs 6, slide-ul 18 (semnalul user_logged_out); Curs 8, slide-ul 8 (user_permissions.remove) |  | peste curs: @receiver leagă funcția de semnalul user_logged_out, deci merge și la logout din admin |
| 8.3.5 | Fără permisiune, pagina ofertei dă HttpResponseForbidden cu „Eroare afisare oferta” și „Nu ai voie să vizualizezi oferta” | `views.py` 988, 990, 991; `urls.py` 42 | Curs 8, slide-urile 10 și 26-27 | /magazin/oferta |  |

## Laboratorul 8, Task 4: blocarea

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 8.4.1 | Câmpurile blocat (implicit fals) și data_blocarii în modelul utilizatorului, nu în Profil | `models.py` 432, 457, 458; `migrations/0012_blocare_moderator.py` 15 | Curs 3 (BooleanField, DateTimeField) | /admin/magazin/utilizator/ |  |
| 8.4.2 | Grupul Moderatori: accesul în admin și dreptul de vizualizare a utilizatorilor | `migrations/0013_grup_moderatori.py` 22, 25, 34, 8 | Curs 8, slide-urile 3, 16-17 (permisiunile implicite, grupuri) | /admin/auth/group/ |  |
| 8.4.3 | Moderatorul poate edita doar numele, prenumele, e-mailul și blocarea; restul doar le vede | `admin.py` 212, 217, 231, 235 | Curs 8, slide-urile 23 și 25 (get_readonly_fields) | /admin/magazin/utilizator/ |  |
| 8.4.4 | data_blocarii e NULL implicit, primește automat data și ora la blocare și redevine NULL la deblocare | `admin.py` 212, 240, 244, 234 | Curs 4 (ModelAdmin); django.utils.timezone | /admin/magazin/utilizator/ | peste curs: save_model e metoda ModelAdmin care salvează obiectul din formular; o suprascriem ca să punem data |
| 8.4.5 | Mail de înștiințare la blocare și la deblocare | `admin.py` 212, 240, 247; `securitate.py` 22, 25; `emailuri/blocare.txt` 3 | Curs 7, slide-urile 6-10 (send_mail) | /admin/magazin/utilizator/ |  |
| 8.4.6 | În listarea utilizatorilor, rândurile celor blocați au altă culoare (gri) | `admin.py` 212, 250, 251; `templates/admin/base_site.html` 37 | Curs 4, slide-urile 6 și 17 (format_html, base_site.html) | /admin/magazin/utilizator/ | peste curs: selectorul CSS :has colorează tot rândul care conține marcajul „blocat” |
| 8.4.7 | Un utilizator blocat nu se poate loga; primește un mesaj că i-a fost blocat contul | `forms.py` 554, 563, 572, 573 | Curs 6, slide-urile 12-15 (AuthenticationForm) | /magazin/login | notă în Doc: blocarea de către moderator e separată de suspendarea automată din Lab 7: alte câmpuri și alt mesaj |

## Ajutoare de studiu (nu sunt cerințe din fișe)

| Nr | Ce face | Unde |
|---|---|---|
| S.1 | Panoul de prezentare: cerințele paginii curente, cu linkul, drumul și liniile din cod | `ctx_processors.py` 29; `panou_prezentare.html` 5 |
| S.2 | Lista „Toate acțiunile” din pagina principală a adminului | `templates/admin/index.html` 11 |
| S.3 | Scurtăturile de pe /log, cu exemple pentru fiecare parametru | `log.html` 73 |
