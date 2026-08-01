# Visual evidence

Screenshots must come from the running application with synthetic data. Do not
copy images or the SQLite database from the source archive.

## Landing page

1. Create a clean environment and run migrations.
2. Run `seed_demo` without `DEMO_PASSWORD`; public modules are enough for the
   landing page and no account is created.
3. Install the development requirements and browser once with
   `python -m pip install -r requirements-dev.txt` and
   `python -m playwright install chromium`.
4. Start the server on `127.0.0.1:8000`.
5. Run `python tools/capture_visuals.py`. It captures the real landing page at
   1440×1000 and 390×844, and fails on horizontal overflow, browser console
   errors, unexpected outbound requests, missing boundary copy, or a bad HTTP
   response.

Before committing, verify that the frame contains no browser profile, local path,
account name, password, cookie, developer-tool secret, or personal content. A
headless Playwright capture is preferred because it is repeatable; the output
must still be inspected manually for layout and privacy.
