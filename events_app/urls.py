from django.urls import path

from . import views

app_name = "events"
urlpatterns = [
    path("stats/", views.stats, name="stats"),
    path("", views.event_list, name="list"),
    path("<int:event_id>/", views.event_detail, name="detail"),
]
