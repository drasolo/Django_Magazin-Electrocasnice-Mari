from django.urls import path, re_path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("info", views.info, name="info"),
    path("log", views.log, name="log"),
    # /accesare5: id-ul e lipit de cuvânt, deci folosim o expresie regulată
    re_path(r"^accesare(?P<id>\d+)$", views.accesare, name="accesare"),
    path("despre", views.despre, name="despre"),
    path("istoric", views.istoric, name="istoric"),
    path("produse", views.produse, name="produse"),
    # /produse/7 e pagina unui produs; Produs.get_absolute_url() construiește adresa asta
    path("produse/<int:id>", views.produs, name="produs"),
    # formularul ModelForm de adăugare a unui produs (laboratorul 5)
    path("produse/adauga", views.adauga_produs, name="adauga_produs"),
    # /categorii/Frigidere: numele unic al categoriei, cu spații și diacritice codate în URL
    path("categorii/<str:nume>", views.categorie, name="categorie"),
    path("servicii", views.servicii, name="servicii"),
    path("promotii", views.promotii, name="promotii"),
    path("contact", views.contact, name="contact"),
    path("cos_virtual", views.cos_virtual, name="cos_virtual"),
    # /mesaje?departament=Service&an=2026&luna=11: mesajele de contact salvate (laboratorul 5)
    path("mesaje", views.mesaje, name="mesaje"),
    # contul utilizatorului (laboratorul 6)
    path("inregistrare", views.inregistrare, name="inregistrare"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("profil", views.profil, name="profil"),
    path("profil/parola", views.schimba_parola, name="schimba_parola"),
    path("profil/editeaza", views.editeaza_profil, name="editeaza_profil"),
    # linkul din e-mailul de confirmare, de forma /confirma_mail/mdj0iSSA1957a1pQ/ (laboratorul 7)
    path("confirma_mail/<str:cod>/", views.confirma_mail, name="confirma_mail"),
    # butonul care retrimite mailul de confirmare, cu un cod nou (laboratorul 7)
    path("retrimite_confirmare", views.retrimite_confirmare, name="retrimite_confirmare"),
    # deblocarea unui cont suspendat după prea multe logări eșuate (laboratorul 7, Task 3)
    path("cere_deblocare", views.cere_deblocare, name="cere_deblocare"),
    # pagina 403, direct (laboratorul 8, Task 1)
    path("interzis", views.interzis, name="interzis"),
    # oferta cu banner (laboratorul 8, Task 3)
    path("oferta", views.oferta, name="oferta"),
    path("oferta/acorda", views.acorda_oferta, name="acorda_oferta"),
    path("deblocare/<str:cod>/", views.deblocare, name="deblocare"),
]
