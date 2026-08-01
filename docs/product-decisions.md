# Product decisions

## Education rather than diagnosis

The original archive framed a broad health-awareness system. A student prototype
cannot establish clinical safety, so this reconstruction narrows the product to
sourced general education and private reflection. Low ratings choose a reading
topic; they do not produce a diagnosis, severity, treatment, or emergency claim.

## Deterministic rules rather than an ML recommender

Three short branches are inspectable, testable, and proportionate to the tiny
input. Machine learning would add profiling, explanation, validation, monitoring,
and dataset-governance burdens without evidence of better user outcomes.

## Server rendering rather than an API plus SPA

Django forms and templates provide authentication, CSRF, validation, semantic
HTML, and useful no-JavaScript behaviour in one stack. A separate API/client
boundary would duplicate security and error-state work without a demonstrated
consumer.

## No public registration or uploaded media

The portfolio demonstration needs neither. Removing them closes spam, verification,
malware, moderation, storage, and personal-image risks. A production discovery
phase would revisit the decision with actual users and operations staff.

## Minimal history

The interface shows only thirty recent records. Full retention and deletion need
an explicit policy and user controls before any real deployment. Limiting the view
is not the same as enforcing retention; that gap remains documented.

