# Django_Magazin-Electrocasnice-Mari

Magazin online de electrocasnice mari (frigidere, mașini de spălat, cuptoare, plite, hote), proiect pentru cursul DAW.

## Pornire

```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Site-ul pornește la http://127.0.0.1:8000/magazin/. Unde e implementată fiecare cerință: `docs/implementare.md`, generată din registrul `magazin/registru_cerinte.py` cu `python docs\genereaza_implementare.py` (liniile se recalculează din cod la fiecare rulare). Diagrama bazei de date: `docs/diagrama.png` (sursa în `docs/diagrama.drawio`).
