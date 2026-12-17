"""Laboratorul 7, Task 3: măsurile de securitate: mailurile către administratori și logările eșuate."""
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.forms import UsernameField
from django.core.mail import mail_admins, send_mail
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import get_random_string

from .models import IncercareLogin, Utilizator


def normalizeaza_username(username):
    """Username-ul așa cum îl vede formularul de login (fără spații la capete, Unicode normalizat), ca
    suspendarea și numărarea încercărilor să privească același cont pe care îl autentifică Django."""
    lungime_maxima = Utilizator._meta.get_field("username").max_length
    return UsernameField(max_length=lungime_maxima).to_python(username)


def trimite_mail_admini(subiect, mesaj, eroare=None):
    """Mail către toți administratorii din ADMINS (Cursul 7, slide-urile 24-27), în text și în HTML.
    În HTML, subiectul apare și în text, într-un h1 roșu; o eroare apare pe fundal roșu."""
    text = mesaj if eroare is None else f"{mesaj}\n\nEroarea: {eroare}"
    html = render_to_string("magazin/emailuri/admini.html", {"subiect": subiect, "mesaj": mesaj, "eroare": eroare})
    mail_admins(subject=subiect, message=text, html_message=html)


def trimite_mail_blocare(utilizator):
    """Laboratorul 8, Task 4: mailul de înștiințare la blocarea și la deblocarea contului de către un moderator."""
    context = {"utilizator": utilizator}
    send_mail(
        subject="Contul dumneavoastră a fost blocat" if utilizator.blocat else "Contul dumneavoastră a fost deblocat",
        message=render_to_string("magazin/emailuri/blocare.txt", context),
        from_email=None,
        recipient_list=[utilizator.email],
    )


def sterge_incercari_vechi(username):
    """Încercările mai vechi decât fereastra de LOGARI_MIN minute nu mai contează; se șterg
    la următoarea încercare de login a aceluiași username (fișa)."""
    inceput_fereastra = timezone.now() - timedelta(minutes=settings.LOGARI_MIN)
    IncercareLogin.objects.filter(username=username, moment__lt=inceput_fereastra).delete()


def verifica_suspendarea(utilizator):
    """Laboratorul 7, Task 3: data până la care e suspendat contul, sau None dacă nu e suspendat sau T a trecut.
    Nu schimbă contul: deblocarea după T o face login_view, la următoarea încercare de login (fișa)."""
    if utilizator is not None and utilizator.suspendat_pana_la is not None:  # BP POST /magazin/login: utilizator=Utilizator sau None; suspendat_pana_la=None dacă nu e suspendat
        if timezone.now() < utilizator.suspendat_pana_la:
            return utilizator.suspendat_pana_la
    return None


def login_reusit(utilizator):
    """Un login corect resetează încercările eșuate ale contului."""
    IncercareLogin.objects.filter(username=utilizator.username).delete()


def login_esuat(request, username):
    """Salvează încercarea eșuată și aplică pragurile K1 și K2 (toate numărate în fereastra de LOGARI_MIN minute,
    pentru că încercările mai vechi au fost deja șterse). Întoarce data suspendării, dacă acum s-a suspendat contul."""
    IncercareLogin.objects.create(username=username, ip=request.ip)
    nr_esecuri = IncercareLogin.objects.filter(username=username).count()  # BP POST /magazin/login, parolă greșită: username, request.ip='127.0.0.1'; F10 → nr_esecuri în 10 min
    utilizator = Utilizator.objects.filter(username=username).first()

    if nr_esecuri == settings.LOGARI_K1:  # BP POST /magazin/login, a 3-a parolă greșită în 10 min: nr_esecuri=3 == LOGARI_K1 → mail la admini
        # o singură dată pe fereastră: exact la al K1-lea eșec
        trimite_mail_admini(
            "Logari suspecte",
            f"Cineva a încercat de {nr_esecuri} ori în mai puțin de {settings.LOGARI_MIN} minute să se logheze "
            f"cu username-ul {username}, de pe IP-ul {request.ip}, și a greșit de fiecare dată.",
        )
        if utilizator is not None:
            send_mail(
                subject="Schimbați-vă parola",
                message=render_to_string("magazin/emailuri/schimba_parola.txt", {
                    "utilizator": utilizator, "nr": nr_esecuri, "minute": settings.LOGARI_MIN,
                    "link": request.build_absolute_uri(reverse("schimba_parola")),
                }),
                from_email=None,  # DEFAULT_FROM_EMAIL
                recipient_list=[utilizator.email],
            )

    if nr_esecuri > settings.LOGARI_K2 and utilizator is not None and utilizator.suspendat_pana_la is None:  # BP POST /magazin/login, a 6-a parolă greșită (cont existent): nr_esecuri=6 > LOGARI_K2=5 → suspendare 15 min
        utilizator.suspendat_pana_la = timezone.now() + timedelta(minutes=settings.SUSPENDARE_T_MINUTE)
        utilizator.save(update_fields=["suspendat_pana_la"])
        # mailul de notificare, cu linkul „cere deblocare”
        link = request.build_absolute_uri(reverse("cere_deblocare") + f"?username={utilizator.username}")
        context = {"utilizator": utilizator, "link": link}
        send_mail(
            subject="Contul dumneavoastră a fost blocat temporar",
            message=render_to_string("magazin/emailuri/suspendare.txt", context),
            from_email=None,
            recipient_list=[utilizator.email],
            html_message=render_to_string("magazin/emailuri/suspendare.html", context),
        )
        return utilizator.suspendat_pana_la
    return None


def deblocheaza(utilizator):
    """Deblocarea (automată după T sau prin linkul din mail): suspendarea, codul de deblocare
    și încercările eșuate dispar, deci un link de deblocare mai vechi nu mai merge."""
    utilizator.suspendat_pana_la = None  # BP /magazin/deblocare/<cod>/ (linkul din mail): utilizator.suspendat_pana_la=data, cod_deblocare=codul
    utilizator.cod_deblocare = None
    utilizator.save(update_fields=["suspendat_pana_la", "cod_deblocare"])
    IncercareLogin.objects.filter(username=utilizator.username).delete()


def trimite_mail_deblocare(request, utilizator):
    """Mailul cu linkul de deblocare /deblocare/<cod>/. Fiecare cerere face un cod nou."""
    utilizator.cod_deblocare = get_random_string(32)
    utilizator.save(update_fields=["cod_deblocare"])
    link = request.build_absolute_uri(reverse("deblocare", args=[utilizator.cod_deblocare]))
    context = {"utilizator": utilizator, "link": link}
    send_mail(
        subject="Deblocarea contului",
        message=render_to_string("magazin/emailuri/deblocare.txt", context),
        from_email=None,
        recipient_list=[utilizator.email],
        html_message=render_to_string("magazin/emailuri/deblocare.html", context),
    )
