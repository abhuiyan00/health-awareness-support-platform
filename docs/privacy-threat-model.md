# Privacy and security threat model

## Protected assets

- account identity and authenticated session;
- private self-ratings and optional note;
- completion history;
- editorial publication state.

The application does not need diagnoses, medications, precise location,
contacts, uploaded images, trackers, or advertising identifiers. Not collecting
them is the primary control.

## Trust boundaries and controls

| Threat | Control in this reconstruction | Verification |
|---|---|---|
| Cross-account record access | private querysets are filtered by `request.user`; no public check-in ID route | `test_history_is_scoped_to_current_user...` |
| Cross-site state change | Django CSRF middleware and POST-only completion route | CSRF and method tests |
| Session theft through script | `HttpOnly`, `SameSite=Lax`, secure cookies outside debug; restrictive CSP | settings and response-header test |
| Clickjacking | `X-Frame-Options: DENY` and CSP `frame-ancestors 'none'` | response-header test |
| Stored markup in notes | Django auto-escaping; scripts are rendered as text | history escaping test |
| Accidental draft disclosure | every reader query requires `is_published=True` | unpublished-module test |
| Committed operational secret | environment-backed production key; `.env` and databases ignored | CI plus repository review |
| Medical overclaim | deterministic educational routing, visible disclaimer and source boundary | service and content tests |

## Open production work

- account recovery and identity verification policy;
- user-facing export and erasure, backup expiry, and retention enforcement;
- rate limiting, audit events, alerting, dependency scanning, and security review;
- regional legal assessment and health-content governance;
- penetration, accessibility, and disaster-recovery testing.

This table is a design record, not a certification or compliance claim.

