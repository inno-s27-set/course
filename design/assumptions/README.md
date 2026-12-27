# SET course assumptions

Record uncertain claims here when a different answer would change the course design.
Choose a short, unique kebab-case key for each claim and keep its `ASM:<key>` ID when updating the evidence.
After a check, record the result and revisit the linked [constraints](../constraints/README.md) and [decisions](../course-decisions/README.md).
Keep a link to any confirmed limit that replaces an assumption.

Create `asm/<key>.ncl` with status `unverified` using the [assumption contract](assumption.ncl).
State the claim, its basis, how to check it and what depends on it.
Record the evidence and update the status to `confirmed` or `refuted` when the results support a conclusion.
[Regenerate the pages and index](../helpers/README.md#edit-an-assumption) after each change.

For scoped predictions about prior learning, use the [coverage claims](coverage.ncl).
Reference each claim by key from the relevant plan’s [assumed background](../helpers/README.md#weekly-intent).
These predictions provide no entry credit.

## Index

<!-- Assumptions -->

<!--
This index is generated. Do not edit it directly.
Edit design/assumptions/asm/*.ncl or their imports instead.
Regenerate with render_assumption_records.py.
-->

- [ASM:group-schedule](asm/group-schedule.md) — Group time slots and TA assignments (unverified)
- [ASM:prior-tool-experience](asm/prior-tool-experience.md) — Prior experience with course tools (unverified)
- [ASM:undisclosed-help](asm/undisclosed-help.md) — Undisclosed help on personal laptops (unverified)

<!-- End assumptions -->
