from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from magazin import views
from magazin.sitemaps import sitemaps

urlpatterns = [
    path("admin/", admin.site.urls),
    path("magazin/", include("magazin.urls")),
    # Lab 9, Task 1: sitemap-ul, la http://127.0.0.1:8000/sitemap.xml
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="django.contrib.sitemaps.views.sitemap"),
    # http://127.0.0.1:8000/ duce direct la pagina principală a magazinului
    path("", views.acasa),
]

# Imaginile și documentele încărcate din admin (MEDIA_ROOT). Doar cât rulează cu DEBUG = True.
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
