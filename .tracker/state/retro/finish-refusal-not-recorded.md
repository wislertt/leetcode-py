# A refused `finish` leaves no record

- **Information access**: `scripts/problem_creation/batch.py finish` does not write a refusal to the attempt JSON, so a slow attempt cannot be explained afterwards (1711, which took 168 s; the cause was not checked).

Seen: 2026-12-23
