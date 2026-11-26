from django import template
from django.contrib import admin

register = template.Library()


@register.simple_tag(takes_context=True)
def actiuni_model(context, model_dict):
    """Acțiunile din lista unui model în admin (de exemplu exportul CSV), ca texte.

    Le citim din ModelAdmin, deci lista se actualizează singură când adăugăm o acțiune
    și arată doar acțiunile pe care utilizatorul logat are voie să le facă.
    Primim dicționarul din app_list, nu clasa: un template apelează orice obiect apelabil,
    iar clasa modelului apelată ar crea un obiect gol.
    """
    model_admin = admin.site._registry.get(model_dict["model"])
    if model_admin is None:
        return []
    alegeri = model_admin.get_action_choices(context["request"], default_choices=[])
    return [descriere for _nume, descriere in alegeri]
