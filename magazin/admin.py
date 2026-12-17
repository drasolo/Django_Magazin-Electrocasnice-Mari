import csv

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.urls import reverse_lazy

from .securitate import trimite_mail_blocare
from django.utils import timezone
from django.utils.html import format_html

from .models import (
    Angajat,
    Brand,
    Categorie,
    Comanda,
    Departament,
    DocumentProdus,
    IntrebareProdus,
    Produs,
    ProdusComanda,
    Profil,
    Promotie,
    Review,
    ServiciuAditional,
    TipMesaj,
    IncercareLogin,
    Oferta,
    Utilizator,
    Vizualizare,
    Voucher,
)

# Textele panoului de administrare. Stilul (culori, siglă) e în templates/admin/base_site.html.
admin.site.site_title = "Admin Electrocasnice Mari"  # titlul din tab-ul browserului
admin.site.site_header = "Electrocasnice Mari: administrare"  # textul din antetul paginilor
admin.site.index_title = "Panoul magazinului"  # titlul din pagina principală a adminului
admin.site.site_url = reverse_lazy("index")  # butonul "Vezi site-ul" duce la /magazin/


class AdminCuMesajeDinModel(admin.ModelAdmin):
    """Afișează în formularul adminului mesajele de eroare scrise în model (error_messages).

    Adminul validează întâi formularul, cu mesajele implicite ale lui Django, și ajunge la
    validarea modelului doar dacă formularul e corect. Fără copierea de aici, un URL greșit
    ar afișa „Introduceți un URL valid.”, nu mesajul nostru. Mesajele de unicitate merg și
    fără ea, pentru că unicitatea o verifică doar modelul.
    """

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        camp_formular = super().formfield_for_dbfield(db_field, request, **kwargs)
        # _error_messages = doar mesajele scrise de noi în model, fără cele implicite
        mesaje_proprii = getattr(db_field, "_error_messages", None)
        if camp_formular is not None and mesaje_proprii:
            camp_formular.error_messages.update(mesaje_proprii)
        return camp_formular


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("nume", "culoare_si_sigla", "unitate_capacitate")
    search_fields = ("nume", "descriere")
    search_help_text = "Caută în numele și în descrierea categoriilor."

    @admin.display(description="Culoare și siglă", ordering="culoare")
    def culoare_si_sigla(self, obj):
        # format_html escapează valorile primite, deci nu se poate strica HTML-ul din listă
        return format_html(
            '<span style="color: {}; font-weight: bold;"><i class="{}"></i> {}</span>',
            obj.culoare,
            obj.sigla,
            obj.culoare,
        )


@admin.register(Brand)
class BrandAdmin(AdminCuMesajeDinModel):
    list_display = ("nume", "tara_origine", "an_infiintare", "site_oficial")
    search_fields = ("nume", "tara_origine")
    search_help_text = "Caută după numele brandului sau după țara de origine."


@admin.register(ServiciuAditional)
class ServiciuAditionalAdmin(admin.ModelAdmin):
    list_display = ("nume", "pret", "durata_ore")
    search_fields = ("nume", "descriere")
    search_help_text = "Caută în numele și în descrierea serviciilor."


@admin.register(Promotie)
class PromotieAdmin(admin.ModelAdmin):
    list_display = ("nume", "data_inceput", "data_sfarsit", "procent_reducere")
    search_fields = ("nume", "produse__nume")
    search_help_text = "Caută după numele promoției sau după numele unui produs inclus în ea."
    filter_horizontal = ("produse",)  # alegerea produselor cu două liste și căutare


class DocumentProdusInline(admin.TabularInline):
    """Documentele unui produs se adaugă direct din pagina produsului (entitatea slabă)."""

    model = DocumentProdus
    extra = 1


@admin.register(Produs)
class ProdusAdmin(AdminCuMesajeDinModel):
    # Coloanele sunt în altă ordine decât câmpurile din model. tara_brand e un câmp al
    # brandului, adică al entității legate prin relația one-to-many.
    list_display = (
        "cod_model",
        "nume",
        "pret",
        "stoc_colorat",
        "categorie",
        "brand",
        "tara_brand",
        "clasa_energetica",
    )
    list_filter = ("categorie", "brand", "clasa_energetica", "incorporabil")  # filtrele din dreapta
    search_fields = ("nume", "cod_model")
    search_help_text = "Caută după nume sau după codul modelului. Merge și o parte din cod, de exemplu FR-BO."
    ordering = ("pret",)  # în admin, produsele apar de la cel mai ieftin la cel mai scump
    list_per_page = 5
    list_select_related = ("categorie", "brand")  # un singur JOIN, nu câte o interogare pe rând
    filter_horizontal = ("servicii",)
    inlines = [DocumentProdusInline]
    # auto_now_add face câmpul needitabil, deci adminul nu l-ar afișa; așa apare, doar de citit
    readonly_fields = ("data_adaugare",)
    actions = ["exporta_csv", "marcheaza_epuizat"]

    # Formularul are trei secțiuni. Ultima se poate închide și are doar câmpuri opționale.
    fieldsets = (
        ("Date generale", {
            "fields": ("nume", "cod_model", ("categorie", "brand"), ("pret", "stoc"), "data_adaugare"),
        }),
        ("Specificații", {
            "fields": (
                "clasa_energetica",
                ("latime", "inaltime", "adancime"),
                "culoare",
                "incorporabil",
                "garantie_luni",
            ),
        }),
        ("Opționale", {
            "fields": ("capacitate", "taguri", "imagine", "servicii"),
            "classes": ("collapse",),
            "description": "Câmpuri care pot rămâne goale.",
        }),
    )

    @admin.display(description="Țara brandului", ordering="brand__tara_origine")
    def tara_brand(self, obj):
        # Scris direct ca "brand__tara_origine" în list_display, antetul ar fi "Brand tara origine"
        return obj.brand.tara_origine

    @admin.display(description="Stoc", ordering="stoc")
    def stoc_colorat(self, obj):
        if obj.stoc_limitat():
            return format_html('<b style="color: #b3261e;">{} (limitat)</b>', obj.stoc)
        return format_html('<b style="color: #1d8a6b;">{}</b>', obj.stoc)

    @admin.action(description="Exportă produsele selectate în CSV")
    def exporta_csv(self, request, queryset):
        raspuns = HttpResponse(content_type="text/csv; charset=utf-8")
        raspuns["Content-Disposition"] = 'attachment; filename="produse.csv"'
        raspuns.write("﻿")  # marcajul BOM, ca Excel să afișeze corect diacriticele
        scriitor = csv.writer(raspuns)
        scriitor.writerow(["cod model", "nume", "categorie", "brand", "pret", "stoc", "taguri"])
        for p in queryset.select_related("categorie", "brand"):  # BP admin, Produse: acțiunea „Exportă produsele selectate în CSV”: queryset=doar produsele bifate
            scriitor.writerow([p.cod_model, p.nume, p.categorie.nume, p.brand.nume, p.pret, p.stoc, ",".join(p.taguri)])
        return raspuns

    @admin.action(description="Marchează produsele selectate ca epuizate (stoc 0)")
    def marcheaza_epuizat(self, request, queryset):
        # update() schimbă toate rândurile selectate într-o singură comandă UPDATE
        nr = queryset.update(stoc=0)  # BP admin, Produse: acțiunea „Marchează produsele selectate ca epuizate”: queryset=bifatele; F10 → nr
        self.message_user(request, f"{nr} produse au acum stocul 0.")


@admin.register(DocumentProdus)
class DocumentProdusAdmin(admin.ModelAdmin):
    # produs__cod_model: un câmp al produsului, scris cu notația __ (relația one-to-many)
    list_display = ("produs", "produs__cod_model", "nr", "tip", "limba")
    list_select_related = ("produs",)
    search_fields = ("produs__nume", "produs__cod_model")
    search_help_text = "Caută după numele sau codul produsului."


# ---------- Laboratorul 5: departamentele și tipurile de mesaje ----------


@admin.register(Departament)
class DepartamentAdmin(admin.ModelAdmin):
    list_display = ("nume", "sef")
    search_fields = ("nume", "descriere")
    search_help_text = "Caută după numele sau descrierea departamentului."


@admin.register(TipMesaj)
class TipMesajAdmin(admin.ModelAdmin):
    list_display = ("nume", "zile_minime")
    search_fields = ("nume", "departamente__nume")
    search_help_text = "Caută după tipul de mesaj sau după un departament care îl primește."
    filter_horizontal = ("departamente",)


# ---------- Laboratorul 6: utilizatorii, comenzile, angajații ----------


@admin.register(Utilizator)
class UtilizatorAdmin(UserAdmin):
    """UserAdmin (din Django) știe să trateze parola; adăugăm doar câmpurile noastre."""

    list_display = ("username", "email", "first_name", "last_name", "telefon", "judet", "is_staff", "stare_blocare", "data_blocarii")
    # câmpurile pe care un moderator le poate schimba (laboratorul 8, Task 4); restul îi apar doar de citit
    CAMPURI_MODERATOR = ("first_name", "last_name", "email", "blocat")
    search_fields = ("username", "email", "first_name", "last_name")
    search_help_text = "Caută după username, e-mail sau nume."
    # Laboratorul 8, Task 2: după username și parolă, ecranul următor arată și câmpurile noastre
    fieldsets = UserAdmin.fieldsets + (
        ("Date suplimentare", {"fields": ("telefon", "data_nasterii", "judet")}),
        ("Confirmarea e-mailului și suspendarea (laboratorul 7)",
         {"fields": ("email_confirmat", "cod", "cod_generat_la", "suspendat_pana_la", "cod_deblocare")}),
        ("Blocarea (laboratorul 8)", {"fields": ("blocat", "data_blocarii")}),
    )

    # codurile din mailuri: cine le vede poate confirma sau debloca un cont străin, deci moderatorul nu le vede
    CAMPURI_SECRETE = ("cod", "cod_generat_la", "cod_deblocare")

    def e_moderator(self, request):
        return not request.user.is_superuser and request.user.groups.filter(name="Moderatori").exists()

    def get_fieldsets(self, request, obj=None):
        """Moderatorul vede fișa utilizatorului fără CAMPURI_SECRETE (nici măcar doar de citit)."""
        fieldsets = super().get_fieldsets(request, obj)
        if obj is None or not self.e_moderator(request):
            return fieldsets
        return [(titlu, {**optiuni, "fields": [camp for camp in optiuni["fields"] if camp not in self.CAMPURI_SECRETE]})
                for titlu, optiuni in fieldsets]

    def user_change_password(self, request, id, form_url=""):
        """Pagina de schimbare a parolei (…/utilizator/<id>/password/) e refuzată moderatorilor: fișa le dă voie
        să schimbe doar nume, prenume, e-mail și blocarea. UserAdmin verifică aici doar dreptul change_utilizator,
        pe care moderatorii îl au. PermissionDenied dă răspunsul 403 (Cursul 8, slide-ul 13)."""
        if self.e_moderator(request):  # BP admin: /admin/magazin/utilizator/<id>/password/ ca moderator: e_moderator → True → 403
            raise PermissionDenied
        return super().user_change_password(request, id, form_url)

    def get_readonly_fields(self, request, obj=None):
        """Moderatorii văd restul câmpurilor (fără CAMPURI_SECRETE), dar schimbă doar CAMPURI_MODERATOR (Cursul 8, slide-urile 23 și 25).
        data_blocarii nu se scrie de mână de nimeni: o pune save_model."""
        readonly = list(super().get_readonly_fields(request, obj)) + ["data_blocarii"]
        if obj is not None and self.e_moderator(request):
            toate = [camp for _, optiuni in self.get_fieldsets(request, obj) for camp in optiuni["fields"]]
            readonly += [camp for camp in toate if camp not in self.CAMPURI_MODERATOR]
        return readonly

    def save_model(self, request, obj, form, change):
        """La blocare, data_blocarii primește data și ora curentă, iar la deblocare devine NULL;
        în ambele cazuri utilizatorul primește un mail de înștiințare."""
        if "blocat" in form.changed_data:  # BP admin: salvezi un utilizator după ce schimbi „blocat”: form.changed_data are 'blocat', obj.blocat
            obj.data_blocarii = timezone.now() if obj.blocat else None
        super().save_model(request, obj, form, change)
        if "blocat" in form.changed_data:
            trimite_mail_blocare(obj)

    @admin.display(description="Stare", ordering="blocat")
    def stare_blocare(self, obj):
        # rândurile cu „blocat” se colorează gri din templates/admin/base_site.html (.utilizator-blocat)
        if obj.blocat:
            return format_html('<span class="utilizator-blocat">{}</span>', "blocat")
        return "activ"


@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ("utilizator", "strada", "cod_postal", "ocupatie")
    search_fields = ("utilizator__username", "strada")
    search_help_text = "Caută după username sau stradă."


@admin.register(Angajat)
class AngajatAdmin(admin.ModelAdmin):
    list_display = ("utilizator", "functie", "departament", "data_angajarii")
    list_filter = ("departament",)
    search_fields = ("utilizator__username", "functie")
    search_help_text = "Caută după username sau funcție."


class ProdusComandaInline(admin.TabularInline):
    model = ProdusComanda
    extra = 1


@admin.register(Comanda)
class ComandaAdmin(admin.ModelAdmin):
    list_display = ("id", "utilizator", "data_inregistrarii", "status", "prin_curier")
    list_filter = ("status", "prin_curier")
    search_fields = ("utilizator__username", "adresa_livrare")
    search_help_text = "Caută după username sau adresa de livrare."
    inlines = [ProdusComandaInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("produs", "utilizator", "nota", "data")
    search_fields = ("produs__nume", "comentariu")
    search_help_text = "Caută după produs sau comentariu."


@admin.register(IntrebareProdus)
class IntrebareProdusAdmin(admin.ModelAdmin):
    list_display = ("produs", "utilizator", "data")
    search_fields = ("produs__nume", "text")
    search_help_text = "Caută după produs sau textul întrebării."


@admin.register(Voucher)
class VoucherAdmin(admin.ModelAdmin):
    list_display = ("cod", "utilizator", "procent_reducere", "data_expirare")
    search_fields = ("cod", "utilizator__username")
    search_help_text = "Caută după cod sau username."


# ---------- Laboratorul 7, Task 2 ----------


@admin.register(Vizualizare)
class VizualizareAdmin(admin.ModelAdmin):
    list_display = ("utilizator", "produs", "produs__categorie", "data")
    list_filter = ("produs__categorie",)
    search_fields = ("utilizator__username", "produs__nume")
    search_help_text = "Caută după username sau după numele produsului."


@admin.register(Oferta)
class OfertaAdmin(admin.ModelAdmin):
    list_display = ("nume", "procent_reducere", "cod_oferta", "data_creare", "data_expirare")
    search_fields = ("nume", "cod_oferta")
    search_help_text = "Caută după numele sau codul ofertei."
    filter_horizontal = ("categorii",)


@admin.register(IncercareLogin)
class IncercareLoginAdmin(admin.ModelAdmin):
    list_display = ("username", "ip", "moment")
    search_fields = ("username", "ip")
    search_help_text = "Caută după username sau IP."
