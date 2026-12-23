# A test passes while the behaviour is broken

- **Coding standards**: the scraper tests looked up only problem 1, which a hardcoded fallback held, and one test built its expected text from the case's label. A test needs an input no fallback covers, and its expected value as a parameter.

Seen: 2026-12-22
Seen: 2026-12-23
