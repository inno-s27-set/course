# SET course assumptions

Record uncertain claims here when a different answer would change the course design.
Choose a short, unique snake_case key for each claim and keep its `ASM:<key>` ID when updating the evidence.
After a check, record the result and revisit the linked [constraints](../constraints/README.md) and [decisions](../course-decisions/README.md).
Keep a link to any confirmed limit that replaces an assumption.

Create `asm/<key>.ncl` with status `unverified` using the [assumption contract](assumption.ncl).
State the claim, its basis, how to check it and what depends on it.
Record the evidence and update the status to `confirmed` or `refuted` when the results support a conclusion.
[Regenerate the pages and index](../helpers/README.md#edit-an-assumption) after each change.

## Index

<!-- Assumptions -->

<!--
This index is generated. Do not edit it directly.
Edit design/assumptions/asm/*.ncl or their imports instead.
Regenerate with render_assumption_records.py.
-->

- [ASM:group_schedule](asm/group_schedule.md) — Group time slots and TA assignments (unverified)
- [ASM:prior_tool_experience](asm/prior_tool_experience.md) — Prior experience with course tools (unverified)
- [ASM:undisclosed_help](asm/undisclosed_help.md) — Undisclosed help on personal laptops (unverified)

<!-- End assumptions -->
