from django.urls import include, path
from django.views.generic import TemplateView

from .views import Profile, Signup

urlpatterns = [
    path("signup/", Signup.as_view(), name="signup"),
    path(
        "registered/",
        TemplateView.as_view(template_name="registered.html"),
        name="registered",
    ),
    path("profile/", Profile.as_view(), name="profile"),
    path("", include("django.contrib.auth.urls")),
]
