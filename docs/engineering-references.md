# Engineering and content references

Reviewed 2026-08-01. These primary sources inform the reconstruction; they do
not certify the product or replace professional review.

- [Django 5.2 release notes](https://docs.djangoproject.com/en/dev/releases/5.2/):
  5.2 is a long-term-support release and supports Python 3.10–3.14 as of the
  documented patch line. The project pins a tested 5.2 patch rather than carrying
  the archive's old framework tree forward.
- [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/):
  production secret, debug, host, HTTPS, cookie, static, logging, and backup
  responsibilities remain deployment gates rather than README promises.
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html):
  use the framework's opaque server-side session identifier, protect its cookie,
  and do not place authentication tokens in browser storage.
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html):
  deny by default and verify permission on each request. Clearpath scopes every
  private record query to the authenticated user and regression-tests isolation.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): semantic controls, visible focus,
  labelled input, understandable errors, consistent navigation, accessible
  authentication, and programmatic status messages guide the templates and CSS.
- [WHO: disinformation and public health](https://www.who.int/news-room/questions-and-answers/item/disinformation-and-public-health):
  health content should surface trusted sources, distinguish knowns from
  unknowns, and support health/scientific literacy. Modules therefore name their
  source and keep a visible non-clinical boundary.

The linked health modules have their own publisher and review lifecycle. A real
service would need a qualified editorial owner, dated content review, withdrawal
procedure, regional escalation information, and user research; linking a trusted
source is necessary but not sufficient governance.

