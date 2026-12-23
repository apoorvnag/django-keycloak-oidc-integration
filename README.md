# Django Keycloak Authentication POC

This project is a **Django proof-of-concept** using **Keycloak as the central identity broker**.
It supports:

- **Enterprise SSO** (OIDC/SAML providers such as Azure AD, Okta, ADFS, Ping).
- **Common social OAuth2 logins** (Google, GitHub, Microsoft, etc.) through Keycloak Identity Providers.
- A single, consistent login flow in Django via OpenID Connect.

## Architecture

1. User clicks login in Django.
2. Django redirects to Keycloak (`mozilla-django-oidc`).
3. Keycloak handles authentication directly or delegates to a configured social/enterprise IdP.
4. Keycloak returns OIDC tokens to Django callback.
5. Django creates/updates local user and starts session.

## Quick start

### 1) Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
```

### 2) Start Keycloak

```bash
docker compose up -d
```

Open Keycloak admin at `http://localhost:8080` with `admin/admin`.

### 3) Configure Keycloak

Create:

- Realm: `django-poc`
- Client: `django-poc` (confidential)
- Valid redirect URI: `http://localhost:8000/auth/callback/`
- Web origins: `http://localhost:8000`

Copy the client secret into `.env` (`OIDC_RP_CLIENT_SECRET`).

For social and enterprise federation:

- In **Identity Providers**, add providers like Google/GitHub/Microsoft.
- Add enterprise IdPs (OIDC or SAML) as separate providers.
- Optionally configure default IdP, first-broker-login flow, and MFA/conditional policies in Keycloak.

### 4) Run Django

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://localhost:8000`.

## Project layout

```text
config/                 Django settings + URLs
core/                   App views + OIDC auth backend
templates/              Landing and protected pages
.github/workflows/ci.yml CI + security checks
```

## GitHub best-practice standards included

| Area | Included |
|---|---|
| CI/CD | GitHub Actions for lint, Django checks, tests |
| Dependency hygiene | Dependabot (`pip`, `github-actions`) |
| Code quality | `ruff`, `pre-commit` hooks |
| Test baseline | `pytest` with Django config |
| Security automation | `pip-audit` + `bandit` in CI |
| Collaboration | CODEOWNERS, issue templates, PR template |
| Security process | `SECURITY.md` |

## Local quality commands

```bash
ruff check .
ruff format --check .
python manage.py check
pytest -q
pip-audit
bandit -r config core --exclude core/tests -q
```

## Production hardening tips

- Set `DJANGO_DEBUG=False`.
- Use a strong `DJANGO_SECRET_KEY`.
- Set `OIDC_VERIFY_SSL=True`.
- Use HTTPS-only callback and strict redirect URIs.
- Configure Keycloak client policies (PKCE, token lifespan, session controls).
- Enable branch protections and required status checks in GitHub.
