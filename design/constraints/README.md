# SET course constraints

Each record states one constraint.
Set `origin` in each active Nickel record.

- `given` — The constraint comes from confirmed conditions, resource limits or course requirements.
- `derived` — The constraint follows from those limits, [assumptions](../assumptions/README.md) or the current plan.

When a premise changes, review the linked [course decisions](../course-decisions/README.md).

## Index

Cite a course constraint by its link, for example [SET CON:swp-roles](con/swp-roles.md).
Product repositories assign their own constraint IDs.

[Edit the Nickel source](../helpers/README.md#edit-a-constraint) in `con/<key>.ncl` and regenerate the pages and index.
Keep the key and full ID stable when revising the title or topic.
Set `status` to `active` or `retired` and never reuse a retired ID.

State the given conditions or link the premises of a derived limit.
Explain how the limit affects the course and link the relevant decisions.

A [pain point](../pain-points/README.md) can explain why a limit matters.
Always state the condition or derivation that makes the limit binding.

<!-- Constraints -->

<!--
This index is generated. Do not edit it directly.
Edit design/constraints/con/*.ncl or their imports instead.
Regenerate with render_constraint_records.py.
-->

### Students and outcomes

- [CON:system-complexity](con/system-complexity.md) — A system students can understand
- [CON:ai-assistance](con/ai-assistance.md) — AI assistance in labs and exams
- [CON:consistent-delivery](con/consistent-delivery.md) — Consistent delivery across instructors
- [CON:entry-skills](con/entry-skills.md) — Entry skills
- [CON:feasibility-without-ai](con/feasibility-without-ai.md) — Feasibility without AI
- [CON:swp-roles](con/swp-roles.md) — Preparation for different SWP roles
- [CON:tool-learning-time](con/tool-learning-time.md) — Time to learn required tools

### Time and staffing

- [CON:course-workload](con/course-workload.md) — Course workload
- [CON:defense-capacity](con/defense-capacity.md) — Defense capacity
- [CON:group-staffing](con/group-staffing.md) — Group staffing
- [CON:exam-timetable](con/exam-timetable.md) — Quiz and exam timetable
- [CON:investigation-time](con/investigation-time.md) — Setup and investigation time

### Environment and assessment

- [CON:deployment-access](con/deployment-access.md) — Deployment access
- [CON:individual-authorship](con/individual-authorship.md) — Evidence of individual authorship
- [CON:supervision-limits](con/supervision-limits.md) — Limits of supervision on personal laptops
- [CON:official-gradebook](con/official-gradebook.md) — Official gradebook
- [CON:practice-forks](con/practice-forks.md) — Personal forks for practice labs (retired)
- [CON:personal-laptops](con/personal-laptops.md) — Personal laptops and operating systems
- [CON:staging-vm-resources](con/staging-vm-resources.md) — Staging VM resources

<!-- End constraints -->
