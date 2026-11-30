# Note pentru documentație

Diferențe față de fișe, explicate. Fiecare notă se lipește în Doc, la etapa ei.

## Laboratorul 1: metoda calculeaza_data() și secțiunea „Data și ora” (cerința 1.13)

Fișa Lab 1 cere ca `calculeaza_data()` să întoarcă stringul HTML al secțiunii, concatenat la textul paginii. Fișa Lab 2 (Task 2) cere apoi ca /info să folosească un template care extinde `baza.html`. De aceea HTML-ul secțiunii („Data și ora”, cu titlul și paragraful) e acum în `info.html`, iar `calculeaza_data(format, ce)` întoarce doar textul datei: data și ora, doar data (`ce="zi"`) sau doar ora (`ce="timp"`). Parametrul `ce` e opțional, cu valoarea implicită șir vid, cum cere fișa.

## Laboratorul 5, Task 3: fișierul JSON al unui mesaj de contact (cerințele 5.3.24 și 5.3.29)

Fiecare câmp al formularului devine o proprietate în JSON, cu numele câmpului, mai puțin confirmarea e-mailului. Două proprietăți diferă de numele câmpurilor, pentru că așa cer celelalte subpuncte ale fișei: în locul datei nașterii se salvează vârsta (proprietatea `varsta`, de exemplu „34 ani și 8 luni”), iar textul mesajului e salvat ca HTML (`mesaj`). Imaginile (`imagine1`, `imagine2`, `imagine3`) se salvează ca fișiere lângă JSON, iar proprietatea are numele fișierului sau `null` dacă imaginea lipsește. În plus apar `urgent`, `ip`, `data_sosire` și `ora_sosire`.

## Laboratorul 7, Task 1: linkul de confirmare și conturile vechi (cerințele 7.1.3 și 7.1.11)

Linkul de confirmare are forma `/confirma_mail/cod/`, cu `/` la final, cum e scris formatul în fișă; exemplul din fișă (`/confirma_mail/mdj0iSSA1957a1pQ`) nu are bara finală. Conturile create înainte de acest laborator (de exemplu `admin`) n-au primit mail de confirmare; o migrare le marchează confirmate, altfel n-ar mai putea intra pe site după ce login-ul a început să refuze e-mailurile neconfirmate.

## Laboratorul 7, Task 2: tabelul ofertelor și pagina /promotii (cerințele 7.2.5-7.2.9)

Tabelul cerut de fișă se numește `Oferta` și e separat de `Promotie` (din Lab 3), pentru că `Promotie` face parte din diagrama acceptată la Lab 2. Câmpurile alese de noi sunt procentul de reducere și codul ofertei. Caracteristica după care se fac ofertele e categoria; template-uri de mail (text simplu) există pentru Frigidere, Mașini de spălat rufe și Cuptoare, deci doar ele apar în formular. K = 2 vizualizări într-o categorie, N = 5 (ultimele vizualizări păstrate), ambele în `settings.py`. Pagina /promotii e doar pentru administratori, pentru că trimite mailuri tuturor utilizatorilor; ofertele merg doar la conturile cu e-mailul confirmat.

## Laboratorul 7, Task 3: eroarea trimisă administratorilor (cerința 7.3.13)

Zona de cod pusă în `try...except` e salvarea unui mesaj de contact în folderul `Mesaje_nerezolvate` (view-ul `contact`). Dacă scrierea pe disc eșuează (disc plin, folder fără drept de scriere, folder șters), mesajul clientului nu ajunge nicăieri: nu e în baza de date, iar clientul vede doar că trebuie să încerce mai târziu. Fără mail, nimeni din firmă n-ar afla că mesajele se pierd, iar reclamațiile și cererile ar rămâne fără răspuns zile întregi. Mailul către administratori conține cine a scris, subiectul, departamentul și eroarea exactă (pe fundal roșu), ca problema să poată fi reparată imediat, iar clientul să fie contactat.
