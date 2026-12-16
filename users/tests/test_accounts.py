import re

from django.core import mail
from django.urls import reverse


def test_login_logout(client, owner):
    assert owner.password != "Quasar-4712"
    assert owner.check_password("Quasar-4712")
    assert (
        client.post(reverse("login"), {"username": "anna", "password": "Quasar-4712"}).status_code
        == 302
    )
    assert "_auth_user_id" in client.session
    client.post(reverse("logout"))
    assert "_auth_user_id" not in client.session


def test_signup(db, client, django_user_model):
    data = dict(
        username="new",
        display_name="Анна",
        email="test@example.org",
        password1="Spring-9824",
        password2="Spring-9824",
    )
    assert client.post(reverse("signup"), data).url == reverse("registered")
    assert django_user_model.objects.get().check_password(data["password1"])
    data.update(username="new2", email="TEST@example.org")
    assert "email" in client.post(reverse("signup"), data).context["form"].errors


def test_profile(member, owner):
    member.post(
        reverse("profile"),
        dict(display_name="Анна", email="updated@example.org", username="changed"),
    )
    owner.refresh_from_db()
    assert owner.username == "anna" and owner.display_name == "Анна"
    assert owner.email == "updated@example.org"


def test_reset(client, owner):
    client.post(reverse("password_reset"), {"email": owner.email})
    path = re.search(r"http://testserver(/\S+)", mail.outbox[0].body)[1]
    url = client.get(path).url
    response = client.post(url, dict(new_password1="Sunset-8733", new_password2="Sunset-8733"))
    assert response.url == reverse("password_reset_complete")
    owner.refresh_from_db()
    assert owner.check_password("Sunset-8733")
    assert not client.get(path).context["validlink"]


def test_password_change(member, owner):
    result = member.post(
        reverse("password_change"),
        dict(old_password="Quasar-4712", new_password1="Sunset-8733", new_password2="Sunset-8733"),
    )
    assert result.url == reverse("password_change_done")
    owner.refresh_from_db()
    assert owner.check_password("Sunset-8733")
    assert member.get(reverse("profile")).status_code == 200


def test_signup_duplicate_name(owner):
    from users.forms import SignupForm

    data = dict(
        display_name="Другой",
        username="newuser",
        email="other@example.org",
        password1="Blossom-9352",
        password2="Blossom-9352",
    )
    assert SignupForm(data).is_valid()
    data["username"] = owner.username
    assert "username" in SignupForm(data).errors
