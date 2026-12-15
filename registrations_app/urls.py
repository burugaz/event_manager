from django.urls import path
from . import views

app_name = "registrations"
urlpatterns = [
    path("new/", views.RegistrationCreate.as_view(), name="create"),
    path(
        "<int:registration_id>/edit/", views.RegistrationUpdate.as_view(), name="edit"
    ),
    path("<int:registration_id>/cancel/", views.Cancel.as_view(), name="cancel"),
    path("", views.RegistrationList.as_view(), name="list"),
    path("<int:registration_id>/", views.RegistrationDetail.as_view(), name="detail"),
]
