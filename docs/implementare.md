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
| 1.5 | Pagina principală cu descrierea; /info cu titlul „Informații despre server” în tab și ca h1 | `views.py` 133; `index.html` 9; `info.html` 3, 6 | Lab 1; Curs 2, slide 14 (extends, block) | /magazin/info |  |
| 1.6 | Secțiunea „Data și ora” cu data serverului în română: „Joi, 2 Octombrie 2025” | `views.py` 28, 29, 36, 41, 51; `info.html` 9 | Lab 1; Curs 3, slide 20 (strftime) | /magazin/info |  |
| 1.7 | Clasa Accesare: id autoincrementat, ip_client, url, parametri (implicit dicționar vid), data | `views.py` 54, 57, 59, 61, 67, 68; `middleware.py` 25 | Lab 1 | /magazin/log?tabel=tot |  |
| 1.8 | lista_parametri(): listă de tupluri (nume, valoare), None dacă nu e setat | `views.py` 54, 70, 76 | Lab 1 | /magazin/accesare1 |  |
| 1.9 | string_url() (URL-ul cu query string) și pagina() (doar pagina, / sau /info) | `views.py` 54, 83, 88, 90, 94 | Lab 1 | /magazin/accesare1 | peste curs: urlencode(doseq=True) refă query string-ul din dicționar; urlsplit și removeprefix scot domeniul și prefixul aplicației |
| 1.10 | calculeaza_data(format): text în română, formatul implicit cel cerut, fără cod duplicat; data din /info prin Accesare | `views.py` 54, 96, 105, 137, 141 | Lab 1 | /magazin/info |  |
| 1.11 | Middleware pentru IP-ul utilizatorilor | `middleware.py` 6, 20; `electrocasnice/settings.py` 66 | Lab 1 (get_ip); Curs 1, slide-urile 32-34 | /magazin/ |  |
| 1.12 | __str__(): „camp: valoare” cu metodele de mai sus, plus id și IP; afișat în consolă la fiecare accesare | `views.py` 54, 107; `middleware.py` 32; fereastra neagră a serverului | Lab 1 |  |  |
| 1.13 | /info?data=zi doar data, ?data=timp doar ora, prin calculeaza_data(); parametru opțional, implicit șir vid | `views.py` 54, 96, 101, 139 | Lab 1 | /magazin/info?data=zi | notă în Doc: Lab 1 cere ca metoda să întoarcă HTML-ul secțiunii; Lab 2 cere ca /info să folosească un template care extinde baza.html, deci HTML-ul secțiunii e în info.html, iar metoda întoarce textul datei |

## Laboratorul 2, Task 1

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.1.1 | /log afișează toate cererile (inclusiv /log) | `views.py` 167; `log.html` 13 | Lab 2 | /magazin/log |  |
| 2.1.2 | ?ultimele=n: ultimele n; eroare dacă nu e număr; peste numărul de accesări: toate și „Exista doar k accesari fata de n accesari cerute” | `views.py` 167, 190, 192, 197; `log.html` 38 | Lab 2 | /magazin/log?ultimele=999 |  |
| 2.1.3 | ?accesari=nr: secțiune cu numărul de accesări de la pornirea serverului | `views.py` 230; `log.html` 46 | Lab 2 | /magazin/log?accesari=nr |  |
| 2.1.4 | iduri (repetabil, separat prin virgulă) și dubluri (implicit false): iduri=2,3&iduri=5&iduri=4,2,1 dă 2,3,5,4,1 | `views.py` 145, 149, 167, 175, 178 | Lab 2 | /magazin/log?iduri=2,3&iduri=5&iduri=4,2,1 |  |
| 2.1.5 | ?accesari=detalii: listă neordonată cu data și ora fiecărei accesări | `views.py` 231; `log.html` 53 | Lab 2 | /magazin/log?accesari=detalii |  |
| 2.1.6 | Secțiunea „Parametri”: câți parametri și numele lor | `views.py` 233; `log.html` 65 | Lab 2 | /magazin/log?ultimele=3&accesari=nr |  |
| 2.1.7 | ?tabel=tot (toate proprietățile) sau ?tabel=id,url (doar coloanele cerute) | `views.py` 124, 167, 206; `log.html` 15 | Lab 2 | /magazin/log?tabel=id,url |  |
| 2.1.8 | Încă două pagini, /istoric și /despre | `urls.py` 11, 12 | Lab 2 | /magazin/istoric |  |
| 2.1.9 | Sub listă sau tabel: pagina cea mai puțin accesată și cea mai accesată | `views.py` 159, 167, 219, 234, 235; `log.html` 42 | Lab 2 | /magazin/log |  |
| 2.1.10 | /accesare[id] cu re_path, cu toate informațiile accesării | `urls.py` 10; `views.py` 239 | Curs 2, slide-urile 6-7 (re_path) | /magazin/accesare1 |  |

## Laboratorul 2, Task 2

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.2.1 | Secțiunea „Conținut” în Doc: paginile site-ului cu descriere (principala, despre, istoric, produse, contact, cos_virtual și încă două) | Google Doc, secțiunea „Conținut” | Lab 2 |  |  |
| 2.2.2 | baza.html cu header, main și footer | `baza.html` 15, 93, 105 | Curs 2, slide 14 (moștenirea template-urilor) | /magazin/ |  |
| 2.2.3 | Template pentru pagina principală care extinde baza, cu conținutul din Lab 1 | `index.html` 1 | Curs 2, slide 14 | /magazin/ |  |
| 2.2.4 | Meniu cu submeniuri spre toate paginile din Doc, un submeniu spre secțiuni de pagină, linkuri cu {% url %} | `baza.html` 21, 26 | Curs 2, slide 15 ({% url %}) | /magazin/ |  |
| 2.2.5 | nav.css în static: meniu derulant și alte reguli (fundal, responsive) | `static/css/nav.css` 118, 59, 245, 316 | Curs 2, slide-urile 18-21 (fișierele statice) | /magazin/ |  |
| 2.2.6 | Footer: IP-ul utilizatorului, prin middleware | `baza.html` 107 | Curs 1, slide-urile 32-34 | /magazin/ |  |
| 2.2.7 | Footer: copyright și datele firmei prin context processor propriu, din dicționarul FIRMA din settings | `ctx_processors.py` 6; `electrocasnice/settings.py` 84, 161, 166, 167; `baza.html` 113 | Curs 2, slide-urile 23-28 (context processors) | /magazin/ |  |
| 2.2.8 | /info, /log, /despre și celelalte extind baza.html | `info.html` 1; `log.html` 1; `despre.html` 1 | Curs 2, slide 14 | /magazin/despre |  |
| 2.2.9 | Câte o imagine în principală și în despre, din static, cu {% static %}; static împărțit pe subfoldere | `index.html` 11; `despre.html` 11 | Curs 2, slide 19 ({% static %}) | /magazin/despre |  |
| 2.2.10 | in_lucru.html extinde baza, cu titlul „In lucru” și un paragraf | `in_lucru.html` 1, 6 | Curs 2, slide 14 | /magazin/cos_virtual |  |
| 2.2.11 | Linkurile din meniu încă neimplementate au un view care randează in_lucru.html | `views.py` 255, 260, 268 | Lab 2 | /magazin/servicii |  |

## Laboratorul 2, Task 3

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 2.3.1 | Diagrama bazei: 5-8 entități, produs cu minim 7 atribute, categorie cu nume/descriere/culoare/siglă, 1-n și n-n, 6 tipuri de atribute, un vector, o entitate slabă, FN3 | `docs/diagrama.png`, `docs/diagrama.drawio`; secțiunea din Doc | Lab 2 |  |  |

## Laboratorul 3, Task 1

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.1.1 | Modelele din diagramă | `models.py` 11, 66, 99, 134, 264, 309, 328, 342 | Curs 3, slide-urile 10-44 | /admin/ |  |
| 3.1.2 | [5%] Minim 5 câmpuri care admit null | `models.py` 25, 41, 74, 76, 80, 89, 107, 113, 181, 189, 208, 238, 369, 375, 440, 441, 442, 445, 448, 459, 460, 461, 509, 549, 572 | Curs 3, slide 12 | /admin/magazin/produs/add/ |  |
| 3.1.3 | [5%] Minim un câmp unic, altul decât id | `models.py` 22, 71, 104, 161, 269, 366, 395, 588 | Curs 3, slide 13 | /admin/magazin/categorie/add/ |  |
| 3.1.4 | [5%] Minim un EmailField, URLField sau SlugField | `models.py` 75 | Curs 3, slide 24 | /admin/magazin/brand/add/ |  |
| 3.1.5 | [5%] Ordonare implicită la minim 2 modele | `models.py` 49, 85, 220, 285, 340, 384, 408, 516, 555, 578 | Curs 3, slide 33 (Meta.ordering) | /admin/magazin/brand/ |  |
| 3.1.6 | [10%] Minim un câmp cu choices | `models.py` 40, 180 | Curs 3, slide-urile 29-30 | /admin/magazin/produs/add/ |  |
| 3.1.7 | [10%] Minim 4 câmpuri cu default, unul admite loc liber în formularul din admin | `models.py` 28, 193, 204 | Curs 3, slide 14 | /admin/magazin/produs/add/ |  |
| 3.1.8 | [5%] Minim 5 câmpuri cu help_text (arăți unde se afișează) | `models.py` 29, 35, 43, 115, 162, 183, 191, 199, 206, 278, 331, 400, 548 | Curs 3, slide 26 | /admin/magazin/produs/add/ |  |
| 3.1.9 | [5%] Minim un DateTimeField cu valoarea implicită data adăugării | `models.py` 134, 209; `admin.py` 122 | Curs 3, slide 18 (auto_now_add) | /admin/magazin/produs/ |  |
| 3.1.10 | [10%] Mesaje de eroare proprii în minim 5 câmpuri | `models.py` 23, 72, 78, 105, 156, 163, 172, 198, 270, 367, 396, 589; `admin.py` 35 | Curs 3, slide-urile 14-15 (error_messages) | /admin/magazin/brand/add/ | peste curs: AdminCuMesajeDinModel face ca mesajele din model să apară și în formularele din admin (decizia 0001) |
| 3.1.11 | [25%] Minim 5 constrângeri cu models.Q | `models.py` 52, 89, 124, 223, 228, 233, 238, 289, 294, 348, 411, 485, 535, 558, 599 | Curs 3, slide-urile 36 și 41 (CheckConstraint cu Q) | /admin/magazin/produs/add/ |  |
| 3.1.12 | [10%] Minim 4 câmpuri indexate | `models.py` 245, 246, 247, 302; pgAdmin: indexurile tabelelor | Curs 3, slide-urile 37-38 (Meta.indexes) |  |  |
| 3.1.13 | [5%] Minim un ImageField sau FileField | `models.py` 208, 334 | Curs 3, slide-urile 19-23 | /admin/magazin/produs/add/ |  |

## Laboratorul 3, Task 2

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.2.1 | Baza de date și un user nou, creat cu comenzile din creare_user.sql | `creare_user.sql` 14; `electrocasnice/settings.py` 101; pgAdmin | Lab 3 |  |  |
| 3.2.2 | Superuser nou și logare în admin | contul `admin` (createsuperuser) | Curs 3 | /admin/ |  |
| 3.2.3 | Minim 10 produse și minim 5 rânduri în celelalte tabele, introduse din admin | baza de date; `date/backup.sql` | Lab 3 | /admin/magazin/produs/ |  |
| 3.2.4 | Numele la plural corecte | `models.py` 48, 84, 120, 219, 284, 339, 383, 407, 452, 465, 482, 515, 531, 554, 577, 596 | Curs 3, slide 33 (verbose_name_plural) | /admin/ |  |
| 3.2.5 | Afișare relevantă în admin (__str__) pentru fiecare model | `models.py` 58, 95, 130, 252, 305, 354, 386, 417, 467, 491, 518, 541, 564, 580, 605; `admin.py` 53, 70, 77, 84, 99, 175, 187, 194, 205, 215, 222, 235, 244, 251, 258 | Curs 3, slide 39 (__str__) | /admin/magazin/promotie/ |  |

## Laboratorul 3, Task 3

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 3.3.1 | Proiectul pe GitHub, linkul în tabel, câte un commit pe etapă, cu -m | GitHub; `git log` | Lab 3 |  |  |

## Laboratorul 4, Task admin

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.1.1 | Altă ordine a coloanelor la minim un model; o caracteristică a entității legate 1-n | `admin.py` 100, 103, 110, 147 | Curs 4, slide 3 (list_display, notația cu __) | /admin/magazin/produs/ |  |
| 4.1.2 | @admin.display și format_html: o coloană formatată | `admin.py` 7, 152, 60 | Curs 4, slide 6 | /admin/magazin/produs/ |  |
| 4.1.3 | Câmp de căutare după două câmpuri la fiecare model, cu search_help_text | `admin.py` 56, 73, 80, 87, 114, 180, 190, 197, 210, 218, 226, 239, 247, 254, 261, 57, 74, 81, 88, 115, 181, 191, 198, 211, 219, 227, 240, 248, 255, 262 | Curs 4, slide 4 | /admin/magazin/produs/?q=bosch |  |
| 4.1.4 | La un model, ordonare crescătoare sau descrescătoare după o coloană aleasă | `admin.py` 116 | Curs 4, slide 4 (ordering) | /admin/magazin/produs/ |  |
| 4.1.5 | Filtre laterale la minim un model | `admin.py` 113, 225, 238 | Curs 4, slide 3 (list_filter) | /admin/magazin/produs/ |  |
| 4.1.6 | 5 itemi pe pagină la un tabel cu mai mult de 5 intrări | `admin.py` 117 | Curs 4, slide 4 (list_per_page) | /admin/magazin/produs/ |  |
| 4.1.7 | Formular în minim 2 secțiuni, una colapsabilă (doar câmpuri opționale) | `admin.py` 100, 126, 141 | Curs 4, slide 11 (fieldsets) | /admin/magazin/produs/add/ |  |
| 4.1.8 | Titlul tab-ului, textul din antet, titlul paginii principale, „View site” spre aplicație | `admin.py` 29, 30, 31, 32 | Curs 4, slide 15 | /admin/ |  |
| 4.1.9 | Stilizarea adminului: fundalul paginii, al meniului, sigla din header, rândul selectat, breadcrumbs | `templates/admin/base_site.html` 20, 22, 21, 44; `electrocasnice/settings.py` 76 | Curs 4, slide 17 (base_site.html) | /admin/ |  |
| 4.1.10 | Minim 2 acțiuni la un model (export CSV sau JSON, actualizarea unui câmp) | `admin.py` 100, 123, 158, 169 | Curs 4, slide 9 (actions) | /admin/magazin/produs/ |  |

## Laboratorul 4, Task bonus

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.2.1 | Bonus: script care generează INSERT-uri cu date aleatoare, dar valide, pentru produse | `management/commands/genereaza_produse.py` 116, 128, 154; `python manage.py genereaza_produse`; `date/produse_generate.sql` | Curs 5, slide 36 (comenzi manage.py) |  | peste curs: BaseCommand: comanda proprie pentru manage.py |

## Laboratorul 4, Task QuerySets

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 4.3.1 | Namespacing: template-urile în templates/magazin/, render("magazin/sablon.html") | `views.py` 134 | Curs 2, slide 9 | /magazin/ |  |
| 4.3.2 | Pagina cu toate produsele: chenar, nume, câteva specificații, imagine (implicit „imagine indisponibilă”), categoria | `views.py` 407; `produs_card.html` 5, 13 | Curs 4, slide-urile 19-23 (QuerySet) | /magazin/produse |  |
| 4.3.3 | Link în nume spre pagina produsului (get_absolute_url); pagină de eroare pentru produs inexistent | `models.py` 257; `views.py` 420, 424; `produs.html` 11 | Curs 4, slide 27 (DoesNotExist) | /magazin/produse/1 |  |
| 4.3.4 | „Produse din aceeași categorie”: K aleatoare (nume, imagine, preț), click duce la produs | `electrocasnice/settings.py` 178; `views.py` 430; `produs.html` 70 | Curs 4, slide 22 (order_by("?")) | /magazin/produse/1 |  |
| 4.3.5 | Parametru de sortare a/d și parametru pentru coloană (o singură coloană) | `views.py` 277, 329, 333; `produse.html` 21 | Curs 4, slide 22 (order_by) | /magazin/produse?coloana=pret&sort=d |  |
| 4.3.6 | stoc și taguri (ArrayField); STOC_MIN în setări; produsele cu stoc limitat marcate | `models.py` 196, 202, 259; `electrocasnice/settings.py` 53, 174; `stoc.html` 4 | Curs 3, slide 44 (ArrayField) | /magazin/produse?coloana=stoc&sort=a |  |
| 4.3.7 | Tagurile ca linkuri (în listă și în pagina produsului); click adaugă un parametru în URL | `templatetags/magazin_taguri.py` 18; `produs_card.html` 23 | Lab 4 | /magazin/produse?tag=NoFrost | peste curs: tagul simplu adauga_tag construiește linkul cu tagul în plus, păstrând restul parametrilor |
| 4.3.8 | Filtrare după mai multe taguri (toate cele active); tagurile active deasupra, cu „x” | `views.py` 301; `produse.html` 74; `templatetags/magazin_taguri.py` 28 | Curs 4, slide 21 (__contains) | /magazin/produse?tag=NoFrost&tag=Inverter | peste curs: tagul simplu scoate_tag face linkul fără tagul pe care s-a dat „x” |
| 4.3.9 | Paginator cu PROD_PER_PAG; „pagina X din Y” sus și jos; anterior/următor; „Se afișează produsele între k și k+n din x”; linkurile păstrează sortarea și filtrarea | `views.py` 341, 343; `electrocasnice/settings.py` 176; `paginare.html` 1, 5, 9; `produse.html` 81 | Curs 4, slide-urile 29-31 (Paginator) | /magazin/produse?coloana=pret&sort=d&pagina=2 | peste curs: {% querystring %} schimbă doar parametrul pagina și îi păstrează pe ceilalți |
| 4.3.10 | /categorii/nume_categorie: produsele categoriei, același template, detalii despre categorie | `urls.py` 19; `views.py` 411, 417; `produse.html` 9 | Lab 4 | /magazin/categorii/Frigidere |  |
| 4.3.11 | Meniul „Categorii” generat din tabel, doar categoriile cu produse | `ctx_processors.py` 11, 14; `baza.html` 45 | Curs 2, slide-urile 23-28 (context processors); Curs 3, slide 35 (__isnull) | /magazin/ | peste curs: distinct() scoate categoria repetată: filtrul pe relația inversă dă câte un rând pentru fiecare produs al ei |
| 4.3.12 | Culoarea și iconul categoriei din baza de date, vizibile în afișarea produselor | `produs_card.html` 3, 9; `static/css/produse.css` 143 | Lab 4 | /magazin/produse |  |
| 4.3.13 | Pagina categoriei cu culoarea și iconul; paginare, sortare și taguri doar în categorie; categoria din produs e link spre ea | `produse.html` 9; `views.py` 290; `produs_card.html` 8 | Lab 4 | /magazin/categorii/Frigidere?coloana=pret&sort=a |  |

## Laboratorul 5, Task 1: mesajele

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.1.1 | Fiecare tip de mesaj de minim 2 ori, justificat în Doc | `views.py` 309, 320, 322, 324, 365, 519, 520, 522, 589, 593, 628, 701, 712, 723, 725, 739 | Curs 5, slide-urile 3-7 (setările, inclusiv `MESSAGE_LEVEL` pe slide-ul 4, `messages.add_message`, afișarea în template, redirect cu mesaje) | /magazin/contact |  |
| 5.1.2 | Stil CSS propriu pentru fiecare tip | `electrocasnice/settings.py` 195, 203; `static/css/nav.css` 352, 361, 368, 375, 382; `baza.html` 98 | Curs 5, slide 6 (`message.tags` în template) | /magazin/contact |  |

## Laboratorul 5, Task 2: filtrarea produselor

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.2.1 | Filtre pentru toate câmpurile, cu forms.Form, pe ambele pagini | `forms.py` 236; `views.py` 304, 312; `produse.html` 20 | Curs 5, slide-urile 9-13 (clasa Form, view cu formular, afișarea în template) | /magazin/produse?pret_min=1000&pret_max=3000 |  |
| 5.2.2 | Produsele filtrate, mesaj dacă nu există | `views.py` 360; `produse.html` 91 | Curs 5, slide-urile 11-12; filtrele pe QuerySet din Lab 4 | /magazin/produse?nume=Inexistent |  |
| 5.2.3 | Tot ce mergea înainte merge în continuare | `views.py` 312, 338, 341; `produse.html` 24, 39; `paginare.html` 1, 5, 9 | Lab 4 (paginare, sortare, taguri) | /magazin/produse?coloana=pret&sort=d&pret_min=500&pagina=2 |  |
| 5.2.4 | Widgetul potrivit tipului de câmp | `forms.py` 236, 262, 266, 303, 307, 311, 312 | Curs 5, slide 10 și 16 (widget) și 21 (proprietățile câmpurilor) | /magazin/produse |  |
| 5.2.5 | Minim 3 validări pe câmpuri, cu mesaje proprii | `forms.py` 236, 340, 346, 352, 358 | Curs 5, slide-urile 16-19 (validarea, `clean_<camp>`, erorile în template) | /magazin/produse?nume=%3F%3F&adaugat_dupa=2099-01-01&pret_min=5&pret_max=1 |  |
| 5.2.6 | Un filtru pe un ForeignKey | `forms.py` 236, 262; `views.py` 377 | Curs 5, slide 9; relațiile din Lab 3 | /magazin/produse?brand=1 |  |
| 5.2.7 | Produse pe pagină, cu avertisment la repaginare | `forms.py` 236, 317, 326; `views.py` 315, 320 | Curs 5, slide-urile 3-7 (mesaje) | /magazin/produse?pe_pagina=12&pe_pagina_anterior=6 |  |
| 5.2.8 | 1, 2 sau 3 coloane; grid complet | `forms.py` 236, 321; `views.py` 317; `produse.html` 83; `static/css/produse.css` 290 | Curs 5, slide 9 (ChoiceField) | /magazin/produse?coloane=2 |  |
| 5.2.9 | Categoria: setată, ascunsă, readonly, verificată la server | `forms.py` 335; `views.py` 365 | Curs 5, slide 10 (widget); câmpurile ascunse din `produse.html` | /magazin/categorii/Frigidere?categorie=999999 |  |
| 5.2.10 | Reset cu confirmare | `produse.html` 64; `views.py` 309 | HTML/JS simplu | /magazin/produse?resetat=1 |  |

## Laboratorul 5, Task 3: pagina de contact

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.3.0 | Pagina de contact, fără model | `forms.py` 30; `views.py` 513; `contact.html` 11 | Curs 5, slide-urile 9-13 | /magazin/contact |  |
| 5.3.1 | Nume și prenume (0.1) | `forms.py` 30, 34, 42 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.2 | CNP cu contor de cifre (0.2) | `forms.py` 50; `static/js/contact.js` 6 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.3 | Data nașterii cu calendar (0.1) | `forms.py` 30, 61 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.4 | E-mail și confirmare (0.1) | `forms.py` 30, 67, 71 | Curs 5, slide 17 (exemplul de la curs cu e-mailul, în `clean()`) | /magazin/contact |  |
| 5.3.5 | Telefon (0.1) | `forms.py` 30, 76 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.6 | Tipul mesajului (0.1) | `forms.py` 84 | Curs 5, slide 9 | /magazin/contact | peste curs: ModelChoiceField cu empty_label: valorile vin din tabel, iar „neselectat” e opțiunea goală |
| 5.3.7 | Departamentul, dependent de tip (0.3) | `models.py` 361, 390, 403; `migrations/0002_departamente_tipuri_mesaje.py` 19; `static/js/contact.js` 35 | Curs 3 (modele, M:N); Curs 5, slide 9 | /magazin/contact | peste curs: json_script trimite legăturile tip → departamente către contact.js |
| 5.3.8 | Subiect, zile de așteptare, mesaj (0.05 fiecare) | `forms.py` 99, 108, 121 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.9 | Trei imagini care apar pe rând (0.35) | `forms.py` 128; `static/js/contact.js` 15; `contact.html` 11 | Curs 5, slide 21; `request.FILES` | /magazin/contact |  |
| 5.3.10 | Acord GDPR, submit blocat (0.2) | `forms.py` 132; `static/js/contact.js` 27 | Curs 5, slide 21 | /magazin/contact |  |
| 5.3.11 | Codul cererii, ascuns (0.2) | `forms.py` 137; `validatori.py` 109; `views.py` 524 | Curs 5, slide 10 (widget-urile; aici `HiddenInput`) | /magazin/contact |  |
| 5.3.12 | Butoane și eticheta de semnătură (0.1) | `contact.html` 33, 34; `forms.py` 122 | HTML | /magazin/contact |  |
| 5.3.13 | Cum se scriu validările | `validatori.py` 24, 30, 36; `forms.py` 36, 46, 517, 519, 558, 560 | Curs 5, slide-urile 16-18 și 22 (validatoare personalizate) | /magazin/contact |  |
| 5.3.14 | Expeditorul e major (0.1) | `forms.py` 30, 141; `validatori.py` 71, 80 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.15 | Mesajul: cuvinte și linkuri (0.3) | `forms.py` 147; `validatori.py` 16, 36 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.16 | Tip și departament din tabel, nu „neselectat” (0.2) | `forms.py` 30, 84, 89, 91, 96, 157, 162, 165, 168 | Curs 5, slide 18 (`error_messages` în câmpurile formularului) | /magazin/contact |  |
| 5.3.17 | CNP valid (0.2) | `forms.py` 171; `validatori.py` 90 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.18 | E-mail temporar respins (0.1) | `forms.py` 24, 30, 183 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.19 | Literă mare la început, doar litere, spații, cratimă (0.2) | `validatori.py` 24; `forms.py` 30, 34, 36, 42, 46, 101 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.20 | Literă mare după spațiu sau cratimă (0.1) | `validatori.py` 30 | Curs 5, slide 22 | /magazin/contact |  |
| 5.3.21 | Acordul GDPR verificat la server (0.1) | `forms.py` 189 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.22 | Codul cererii verificat (0.2) | `forms.py` 196; `validatori.py` 114 | Curs 5, slide 16 (`clean_<camp>`) | /magazin/contact |  |
| 5.3.23 | Validările din clean() | `forms.py` 30, 204 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23a | E-mailul și confirmarea coincid (0.1) | `forms.py` 208 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact | peste curs: add_error pune eroarea lângă câmpul greșit, nu deasupra formularului |
| 5.3.23b | Semnătura (0.1) | `forms.py` 214 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23c | Zilele de așteptare după tip (0.4) | `forms.py` 218 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23d | CNP-ul și data nașterii (0.1) | `forms.py` 222 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.23e | Tipul și departamentul se potrivesc (0.3) | `forms.py` 226 | Curs 5, slide 17 (`clean()` pe mai multe câmpuri) | /magazin/contact |  |
| 5.3.24 | Vârsta în loc de data nașterii (0.1) | `views.py` 475, 488 |  | /magazin/contact |  |
| 5.3.25 | Mesajul în HTML (0.2) | `views.py` 463, 469 |  | /magazin/contact |  |
| 5.3.26 | Literă mare după . ? ! ... (0.1) | `views.py` 467 |  | /magazin/contact | peste curs: re.sub cu o funcție lambda face litera mare după . ? ! |
| 5.3.27 | Câmpul urgent (0.1) | `views.py` 476 |  | /magazin/contact |  |
| 5.3.28 | Folderul Mesaje_nerezolvate (0.2) | `views.py` 443, 446, 448, 450, 454, 458 | Python, modulul `os` | /magazin/contact |  |
| 5.3.29 | Fișierul JSON (0.1) | `views.py` 472, 484, 485, 490, 509 | Curs 5, slide-urile 38-41 (json) | /magazin/contact |  |
| 5.3.30 | Numele fișierului (0.1) | `views.py` 507 |  | /magazin/contact |  |
| 5.3.31 | IP-ul, data și ora (0.1) | `views.py` 503, 504 |  | /magazin/contact |  |
| 5.3.32 | Ruta /mesaje (0.3) | `urls.py` 25; `views.py` 534; `mesaje.html` 33 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |
| 5.3.33 | Marcaje vizuale (0.2) | `mesaje.html` 28; `static/css/nav.css` 495, 515 |  | /magazin/mesaje?departament=V%C3%A2nz%C4%83ri&an=2026 |  |

## Laboratorul 5, Task 4: ModelForm

| Nr | Cerința | Unde | Sursa din curs | Se vede la | Observații |
|---|---|---|---|---|---|
| 5.4.1 | ModelForm cu Meta.model = Produs | `forms.py` 369, 411; `views.py` 578; `urls.py` 17 | Curs 5, slide-urile 23-25 | /magazin/produse/adauga |  |
| 5.4.2 | Unele coloane, nu toate | `forms.py` 369, 413 | Curs 5, slide 24 | /magazin/produse/adauga |  |
| 5.4.3 | Două câmpuri suplimentare care calculează o coloană | `forms.py` 369, 383, 396; `views.py` 587 | Curs 5, slide 33 (câmpuri suplimentare) | /magazin/produse/adauga |  |
| 5.4.4 | Etichete proprii la minim 2 câmpuri | `forms.py` 369, 417 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.5 | Minim 3 câmpuri cu validare proprie | `forms.py` 369, 455, 461, 467 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.6 | Minim o validare pe tot formularul | `forms.py` 369, 474, 477 | Curs 5, slide 31 | /magazin/produse/adauga |  |
| 5.4.7 | Două funcții externe prin validators, una refolosită | `forms.py` 369, 379, 451; `validatori.py` 44, 50 | Curs 5, slide 22 | /magazin/produse/adauga |  |
| 5.4.8 | Toate mesajele de eroare proprii | `forms.py` 369, 426 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.9 | Minim 2 câmpuri cu help_text | `forms.py` 369, 387, 422 | Curs 5, slide 32 | /magazin/produse/adauga |  |
| 5.4.10 | Salvare cu commit=False | `views.py` 584, 588 | Curs 5, slide 29 | /magazin/produse/adauga |  |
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
| 6.2.2 | Modelele noi, resetarea bazei, migrările | `models.py` 432, 455, 471, 495, 522, 545, 568, 584; `electrocasnice/settings.py` 184 | Curs 6, slide-urile 6 și 36 | /admin/ |  |
| 6.2.3 | Formularul de înregistrare | `forms.py` 512, 522, 524, 529, 531, 540, 489, 500, 508; `validatori.py` 84, 56, 62; `views.py` 621, 626 | Curs 6, slide-urile 20-26 | /magazin/inregistrare |  |
| 6.2.4 | Login și logout | `forms.py` 544, 547; `views.py` 684, 691, 699; `baza.html` 67, 72 | Curs 6, slide-urile 14-16 (checkbox-ul „rămâneți logat” e chiar exemplul de la curs), 17-18 (login, logout) și 44 (durata sesiunii) | /magazin/login |  |
| 6.2.5 | Profilul, din sesiune; schimbarea parolei și a datelor | `views.py` 602, 618, 706, 717, 722, 732, 737; `forms.py` 554, 580, 587; `profil.html` 11 | Curs 6, slide-urile 27-31 (parola) și 42-43 (`request.session`) | /magazin/profil |  |

## Ajutoare de studiu (nu sunt cerințe din fișe)

| Nr | Ce face | Unde |
|---|---|---|
| S.1 | Panoul de prezentare: cerințele paginii curente, cu linkul, drumul și liniile din cod | `ctx_processors.py` 21; `panou_prezentare.html` 5 |
| S.2 | Lista „Toate acțiunile” din pagina principală a adminului | `templates/admin/index.html` 11 |
| S.3 | Scurtăturile de pe /log, cu exemple pentru fiecare parametru | `log.html` 73 |
