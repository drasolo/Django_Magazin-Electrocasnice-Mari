# Note pentru documentație

Diferențe față de fișe, explicate. Fiecare notă se lipește în Doc, la etapa ei.

## Laboratorul 1: metoda calculeaza_data() și secțiunea „Data și ora” (cerința 1.13)

Fișa Lab 1 cere ca `calculeaza_data()` să întoarcă stringul HTML al secțiunii, concatenat la textul paginii. Fișa Lab 2 (Task 2) cere apoi ca /info să folosească un template care extinde `baza.html`. De aceea HTML-ul secțiunii („Data și ora”, cu titlul și paragraful) e acum în `info.html`, iar `calculeaza_data(format, ce)` întoarce doar textul datei: data și ora, doar data (`ce="zi"`) sau doar ora (`ce="timp"`). Parametrul `ce` e opțional, cu valoarea implicită șir vid, cum cere fișa.

## Laboratorul 5, Task 3: fișierul JSON al unui mesaj de contact (cerințele 5.3.24 și 5.3.29)

Fiecare câmp al formularului devine o proprietate în JSON, cu numele câmpului, mai puțin confirmarea e-mailului. Două proprietăți diferă de numele câmpurilor, pentru că așa cer celelalte subpuncte ale fișei: în locul datei nașterii se salvează vârsta (proprietatea `varsta`, de exemplu „34 ani și 8 luni”), iar textul mesajului e salvat ca HTML (`mesaj`). Imaginile (`imagine1`, `imagine2`, `imagine3`) se salvează ca fișiere lângă JSON, iar proprietatea are numele fișierului sau `null` dacă imaginea lipsește. În plus apar `urgent`, `ip`, `data_sosire` și `ora_sosire`.
