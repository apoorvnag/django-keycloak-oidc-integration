from django.contrib import admin
from django.urls import include, path

from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.landing, name="landing"),
    path("app/", views.home, name="home"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("auth/", include("mozilla_django_oidc.urls")),
]
