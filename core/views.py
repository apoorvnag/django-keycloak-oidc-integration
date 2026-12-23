from __future__ import annotations

from urllib.parse import urlencode

from django.conf import settings
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render


def landing(request: HttpRequest) -> HttpResponse:
    return render(request, "landing.html")


@login_required
def home(request: HttpRequest) -> HttpResponse:
    return render(
        request,
        "home.html",
        {
            "id_token_claims": request.session.get("oidc_id_token", {}),
        },
    )


def logout_view(request: HttpRequest) -> HttpResponse:
    id_token = request.session.get("oidc_id_token")
    logout(request)

    if not id_token or not getattr(settings, "OIDC_OP_LOGOUT_ENDPOINT", None):
        return redirect("landing")

    params = urlencode(
        {
            "id_token_hint": id_token,
            "post_logout_redirect_uri": request.build_absolute_uri("/"),
        }
    )
    return redirect(f"{settings.OIDC_OP_LOGOUT_ENDPOINT}?{params}")
