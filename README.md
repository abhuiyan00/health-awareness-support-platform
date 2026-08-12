# Clearpath — health awareness support platform

Clearpath is a privacy-conscious learning product reconstructed from a bachelor
capstone. It demonstrates a more responsible answer to the original brief:
private reflection, sourced health education, transparent recommendation rules,
and strict limits on what the software claims to know.

> **Status:** working portfolio reconstruction, not a medical device. It does
> not diagnose, triage, treat, or replace a qualified professional. All included
> users and activity are synthetic.

## What a recruiter can inspect

- a responsive, keyboard-friendly Django interface with no client framework;
- server-side ownership filters and tests that prevent cross-user disclosure;
- CSRF-protected state changes, secure cookie defaults, CSP, clickjacking and
  referrer policies;
- deterministic, inspectable learning prompts rather than an opaque risk score;
- idempotent demo seeding with no committed password, database, or upload;
- an explicit threat model, evidence boundaries, architecture, and test suite.

![Clearpath landing page](assets/clearpath-home.png)

The capture is generated from the real application using the repeatable headless
procedure in [assets/README.md](assets/README.md), not designed as a mock-up. A
separate narrow-screen capture is kept for responsive review.

## Run locally

Python 3.10–3.14 is supported by the Django 5.2 LTS line used here.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py migrate
$env:DEMO_PASSWORD = "choose-a-local-only-password"
.venv\Scripts\python manage.py seed_demo
.venv\Scripts\python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and sign in as `demo` with the password supplied
through `DEMO_PASSWORD`. Do not reuse a real password. On macOS/Linux, activate
the environment with `source .venv/bin/activate` and set the variable with
`export DEMO_PASSWORD=...`.

Run the quality gate:

```powershell
.venv\Scripts\python manage.py test
.venv\Scripts\python manage.py makemigrations --check --dry-run
.venv\Scripts\python manage.py check
```

For a deployment-like check, set a unique `DJANGO_SECRET_KEY`, disable debug,
provide an allowed host, and run `python manage.py check --deploy`. Production
state requires a managed database, TLS termination, backups, monitoring, a data
retention policy, and an incident process; this repository does not pretend a
development container supplies those controls.

## Product flow

```text
authenticated user
  ├─ records a minimal private reflection
  ├─ receives one deterministic educational route
  ├─ reads a source-labelled module
  └─ records completion owned by that same account
```

The prompt function uses three broad self-ratings. It deliberately cannot infer
a condition, calculate a health risk, contact a third party, or turn free text
into a profile. See [product decisions](docs/product-decisions.md) for the
features intentionally removed from the student-era design.

## Repository map

| Path | Responsibility |
|---|---|
| `health_platform/` | settings, URLs, response security policies, WSGI/ASGI |
| `learning/models.py` | public modules plus user-owned check-ins and progress |
| `learning/services.py` | pure, deterministic prompt selection |
| `learning/views.py` | authenticated query boundaries and POST-only mutations |
| `learning/templates/` | semantic, progressively enhanced server rendering |
| `learning/tests.py` | privacy, CSRF, publication, validation, header, and rule tests |
| `docs/` | architecture, privacy threat model, decisions, provenance, primary references |

## Design boundaries

- The source archive is immutable and no original SQLite database, profile
  photo, upload, secret, or generated `staticfiles` directory is present here.
- Learning content is a small demonstration and links to its source. A real
  service needs clinical/editorial governance, dated review, regional crisis
  routes, translation review, and content withdrawal procedures.
- Authentication uses Django's server-side session framework. Public signup,
  password reset email, social login, analytics, and background profiling are
  outside this reconstruction.
- SQLite is for local demonstration. The checked-in schema and tests are the
  evidence; a local database is ignored and disposable.

## Provenance

This is an independent 2026 reconstruction of HASTP, a university capstone by
the same author, who holds sole authorship of the original system and the right
to publish it.

The current implementation, user data, media, and database are independent of
the capstone materials. The retained requirements and design history inform the
educational scope without making claims about any earlier application. See
[NOTICE](NOTICE).

Current framework, security, accessibility, and health-information guidance is
recorded in [engineering references](docs/engineering-references.md).

## Technology

- **Django** — `health_platform/` and `learning/` provide server-rendered routes, authenticated ownership boundaries, form validation, and response security settings.
- **SQLite** — the local default in `health_platform/settings.py` supports a disposable development demonstration without committing user state.
- **Gunicorn** — `requirements.txt` includes the production WSGI server for deployment-oriented execution outside Django's development server.
- **Playwright** — `tools/capture_visuals.py` drives the application to reproduce the committed visual captures from a real local run.

## Skills demonstrated

- Building privacy-aware, server-rendered workflows with account-scoped data access.
- Applying security defaults such as CSRF protection, security headers, and safe session handling.
- Stating medical and product limits alongside source-labelled educational content.
- Automating visual evidence from an operating application rather than a mock-up.

## License

MIT ([`LICENSE`](LICENSE)); clean-room provenance, source-attribution, and medical-suitability boundaries are in [`NOTICE`](NOTICE).
