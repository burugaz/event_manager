from django.conf import settings
from django.contrib import admin
from django.urls import include, path

# Обработчик 404 для всего проекта (раздел 5.4.7 методички)
handler404 = "homepage.views.page_not_found"

urlpatterns = [
    path("accounts/", include("users.urls")),
    path("admin/", admin.site.urls),
    path("", include("homepage.urls")),
    path("events/", include("events_app.urls")),
    path("registrations/", include("registrations_app.urls")),
]

if "debug_toolbar" in settings.INSTALLED_APPS:
    urlpatterns += [path("__debug__/", include("debug_toolbar.urls"))]
