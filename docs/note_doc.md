# Note pentru documentație

Diferențe față de fișe, explicate. Fiecare notă se lipește în Doc, la etapa ei.

## Laboratorul 1: metoda calculeaza_data() și secțiunea „Data și ora” (cerința 1.13)

Fișa Lab 1 cere ca `calculeaza_data()` să întoarcă stringul HTML al secțiunii, concatenat la textul paginii. Fișa Lab 2 (Task 2) cere apoi ca /info să folosească un template care extinde `baza.html`. De aceea HTML-ul secțiunii („Data și ora”, cu titlul și paragraful) e acum în `info.html`, iar `calculeaza_data(format, ce)` întoarce doar textul datei: data și ora, doar data (`ce="zi"`) sau doar ora (`ce="timp"`). Parametrul `ce` e opțional, cu valoarea implicită șir vid, cum cere fișa.

## Laboratorul 5, Task 3: fișierul JSON al unui mesaj de contact (cerințele 5.3.24 și 5.3.29)

Fiecare câmp al formularului devine o proprietate în JSON, cu numele câmpului, mai puțin confirmarea e-mailului. Două proprietăți diferă de numele câmpurilor, pentru că așa cer celelalte subpuncte ale fișei: în locul datei nașterii se salvează vârsta (proprietatea `varsta`, de exemplu „34 ani și 8 luni”), iar textul mesajului e salvat ca HTML (`mesaj`). Imaginile (`imagine1`, `imagine2`, `imagine3`) se salvează ca fișiere lângă JSON, iar proprietatea are numele fișierului sau `null` dacă imaginea lipsește. În plus apar `urgent`, `ip`, `data_sosire` și `ora_sosire`.

## Laboratorul 7, Task 1: linkul de confirmare și conturile vechi (cerințele 7.1.3 și 7.1.11)

Linkul de confirmare are forma `/confirma_mail/cod/`, cu `/` la final, cum e scris formatul în fișă; exemplul din fișă (`/confirma_mail/mdj0iSSA1957a1pQ`) nu are bara finală. Conturile create înainte de acest laborator (de exemplu `admin`) n-au primit mail de confirmare; o migrare le marchează confirmate, altfel n-ar mai putea intra pe site după ce login-ul a început să refuze e-mailurile neconfirmate.

## Laboratorul 7, Task 2: tabelul ofertelor și pagina /promotii (cerințele 7.2.5-7.2.9)

Tabelul cerut de fișă se numește `Oferta` și e separat de `Promotie` (din Lab 3), pentru că `Promotie` face parte din diagrama acceptată la Lab 2. Câmpurile alese de noi sunt procentul de reducere și codul ofertei. Caracteristica după care se fac ofertele e categoria. Doar Frigidere, Mașini de spălat rufe și Cuptoare au template de mail și apar în formular. K = 2 produse diferite vizualizate într-o categorie, N = 5 produse diferite păstrate în istoricul fiecărui utilizator. Ambele valori sunt în `settings.py`. La fiecare vizită se păstrează cea mai nouă vizualizare pentru fiecare dintre ultimele N produse diferite. Doar membrii grupului `Administratori_site` pot trimite oferte din `/promotii`. Ofertele ajung la utilizatorii care ating pragul K și au e-mailul confirmat.

Mailurile ofertei pleacă printr-un singur `send_mass_mail`, cu câte un mesaj pentru fiecare categorie, cum cere fișa („grupați userii pentru fiecare categorie”). Lista de destinatari a unui mesaj e câmpul „To:”, așa că fiecare destinatar vede adresele celorlalți clienți din aceeași categorie. Un magazin adevărat ar trimite câte un mesaj pentru fiecare destinatar (tot printr-un singur `send_mass_mail`, cu câte un tuplu pentru fiecare adresă), ca adresele clienților să nu ajungă la alți clienți. Aici am păstrat varianta din fișă, un mesaj pe categorie.

## Laboratorul 7, Task 3: eroarea trimisă administratorilor (cerința 7.3.13)

Zona de cod pusă în `try...except` e salvarea unui mesaj de contact în folderul `Mesaje_nerezolvate` (view-ul `contact`). Dacă scrierea pe disc eșuează (disc plin, folder fără drept de scriere, folder șters), mesajul clientului nu ajunge nicăieri: nu e în baza de date, iar clientul vede doar că trebuie să încerce mai târziu. Fără mail, nimeni din firmă n-ar afla că mesajele se pierd, iar reclamațiile și cererile ar rămâne fără răspuns zile întregi. Mailul către administratori conține cine a scris, subiectul, departamentul și eroarea exactă (pe fundal roșu), ca problema să poată fi reparată imediat, iar clientul să fie contactat.

## Laboratorul 8, Task 2: grupurile și utilizatorul de demonstrație (cerințele 8.2.1-8.2.5)

Grupurile `Administratori_produse` (toate permisiunile pe produse: add, change, delete, view) și `Administratori_site` (toate permisiunile) sunt create prin program, într-o migrare de date (`0010_grupuri_lab8`). Tot ea creează utilizatorul `produse_demo` (parola `Produse2026!`) în `Administratori_produse` și pune superuserii existenți (`admin`) în `Administratori_site`, ca să poată deschide /log și /info. Fără drept, /produse/adauga răspunde cu pagina 403 („Eroare adaugare produse”, „Nu ai voie să adaugi electrocasnice”), iar /log, /info și /mesaje (mesajele de contact au date personale) cu pagina 403 și un mesaj potrivit. Meniul arată linkurile spre ele doar celor care au dreptul.

## Laboratorul 8, Task 4: moderatorii și blocarea (cerințele 8.4.1-8.4.7)

Grupul `Moderatori` e creat prin program (migrarea `0013_grup_moderatori`), cu permisiunile `view_utilizator` și `change_utilizator`; moderatorul de demonstrație `moderator_demo` (parola `Moderator2026!`) are `is_staff`, deci poate intra în admin. În formularul unui utilizator, moderatorul poate schimba doar numele, prenumele, e-mailul și `blocat`; restul îi apar doar de citit (`get_readonly_fields`). Nu vede deloc codurile din mailuri (`cod`, `cod_generat_la`, `cod_deblocare`), pentru că cu ele ar putea confirma sau debloca un cont străin, iar pagina de schimbare a parolei unui utilizator îi răspunde cu 403: fișa nu-i dă voie să editeze alte informații. `data_blocarii` nu se scrie de mână: la blocare primește data și ora curentă, la deblocare devine NULL. Blocarea de către moderator e separată de suspendarea automată din Lab 7 (după prea multe logări eșuate): are alte câmpuri, alt mesaj la login și nu expiră singură.
