# Architecture

## Shape

Clearpath is a server-rendered Django monolith because the product has one team,
one relational consistency boundary, and no evidence-based need for distributed
deployment. Authentication, CSRF, forms, authorization, templates, migrations,
and admin workflows therefore share a mature framework and one test process.

The split is by responsibility rather than deployment:

```text
HTTP request
  -> Django security/session/CSRF middleware
  -> learning view (authorization and use-case boundary)
  -> model/query layer (user ownership and relational constraints)
  -> service function (deterministic educational prompt)
  -> semantic template + response security headers
```

## Data model

- `LearningModule` is editorial content. Draft modules cannot be read through
  public or authenticated product views.
- `CheckIn` belongs to exactly one user and stores three bounded ratings plus an
  optional 280-character note.
- `Progress` joins one user to one module. A database uniqueness constraint
  makes completion idempotent under repeat requests.

Every private query begins from `request.user`. There is no generic record-detail
route accepting a check-in identifier, which removes an unnecessary insecure
direct-object-reference surface.

## Deployment boundary

The container is a packaging example, not a complete production platform.
Production needs TLS, a supported relational database, encrypted backups, secret
management, monitoring, retention/deletion operations, and an incident response
process. `settings.py` refuses to start with the development key when debug is
disabled and enables secure cookie/HSTS defaults outside development.

