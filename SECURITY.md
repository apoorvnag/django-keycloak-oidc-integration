# Security Policy

## Supported versions

This repository is a POC. Keep dependencies up to date using Dependabot and
security CI checks.

## Reporting a vulnerability

Please open a private security advisory or contact maintainers directly instead
of filing a public issue.

## Secure-by-default notes

- Never commit `.env` or private keys.
- Keep `OIDC_VERIFY_SSL=True` outside local development.
- Restrict Keycloak client redirect URIs to exact trusted paths.
