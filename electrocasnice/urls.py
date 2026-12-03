from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from magazin import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("magazin/", include("magazin.urls")),
    # http://127.0.0.1:8000/ duce direct la pagina principală a magazinului
    path("", views.acasa),
]

# Imaginile și documentele încărcate din admin (MEDIA_ROOT). Doar cât rulează cu DEBUG = True.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
