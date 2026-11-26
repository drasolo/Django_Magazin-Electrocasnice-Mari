# Utilizatori

Diagrama de mai jos completează diagrama bazei de date de la capitolul anterior, care rămâne neschimbată. Conține toate entitățile vechi (cu albastru) și entitățile noi pentru utilizatori, comenzi și angajați (cu verde).

[Imaginea: docs/diagrama_utilizatori.png. Fișierul editabil e docs/diagrama_utilizatori.drawio.]

## Entitățile noi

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

## Relațiile noi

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
