@ECHO OFF
REM Backup-ul datelor (Laboratorul 6, Cursul 6 slide-urile 3-5): comenzi INSERT pentru toate
REM tabelele proprii (cele din magazin/models.py), adaugate pe rand in date\backup.sql.
REM Ordinea tabelelor e ordinea de restaurare: intai cele fara chei straine, apoi produsele,
REM apoi tabelele care indica spre produse (legaturile M:N si documentele).
REM La final, tabelele din Laboratorul 7: vizualizarile, ofertele (cu categoriile lor) si
REM incercarile de login esuate.
REM Departament si Angajat se indica unul pe altul (seful), deci restaurarea se face intr-o
REM singura tranzactie: psql --single-transaction -f date\backup.sql (cheile se verifica la final).
REM date\backup.sql contine si conturile (hash-urile parolelor), de aceea nu intra in git.
REM Fisierul e scris doar cu ASCII si CRLF, altfel cmd il citeste gresit.

CD /D "%~dp0"
SET PATH=C:\Program Files\PostgreSQL\18\bin;%PATH%
SET FISIER=date\backup.sql

IF EXIST %FISIER% DEL %FISIER%

REM Parola userului magazin vine din .env (linia DB_PASSWORD=...), ca sa nu fie scrisa in git.
FOR /F "usebackq tokens=1,* delims==" %%a IN (".env") DO IF "%%a"=="DB_PASSWORD" SET PGPASSWORD=%%b

ECHO Realizam procesarea tabelelor
(FOR %%t IN ("magazin_categorie" "magazin_brand" "magazin_serviciuaditional" "magazin_produs" "magazin_produs_servicii" "magazin_promotie" "magazin_promotie_produse" "magazin_documentprodus" "magazin_utilizator" "magazin_utilizator_groups" "magazin_utilizator_user_permissions" "magazin_departament" "magazin_tipmesaj" "magazin_tipmesaj_departamente" "magazin_angajat" "magazin_profil" "magazin_comanda" "magazin_produscomanda" "magazin_review" "magazin_intrebareprodus" "magazin_voucher" "magazin_vizualizare" "magazin_oferta" "magazin_oferta_categorii" "magazin_incercarelogin") DO (
    ECHO Tabelul %%t
    pg_dump --column-inserts --data-only --inserts -h localhost -U magazin -p 5432 --schema django -d electrocasnice -t %%t >> %FISIER%
))
SET PGPASSWORD=
ECHO Backup salvat in %FISIER%
