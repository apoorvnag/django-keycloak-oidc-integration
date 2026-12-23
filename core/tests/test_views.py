import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_landing_page_loads(client):
    response = client.get(reverse("landing"))
    assert response.status_code == 200
    assert b"Keycloak" in response.content


@pytest.mark.django_db
def test_home_requires_authentication(client):
    response = client.get(reverse("home"))
    assert response.status_code == 302
    assert reverse("oidc_authentication_init") in response.url
