# SET course constraints

Each record states one constraint.
Set `origin` in each active Nickel record.

- `given` — The constraint comes from confirmed conditions, resource limits or course requirements.
- `derived` — The constraint follows from those limits, [assumptions](../assumptions/README.md) or the current plan.

When a premise changes, review the linked [course decisions](../course-decisions/README.md).

## Index

Cite a course constraint by its link, for example [SET CON:swp_roles](con/swp_roles.md).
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

- [CON:system_complexity](con/system_complexity.md) — A system students can understand
- [CON:ai_assistance](con/ai_assistance.md) — AI assistance in labs and exams
- [CON:consistent_delivery](con/consistent_delivery.md) — Consistent delivery across instructors
- [CON:entry_skills](con/entry_skills.md) — Entry skills
- [CON:feasibility_without_ai](con/feasibility_without_ai.md) — Feasibility without AI
- [CON:swp_roles](con/swp_roles.md) — Preparation for different SWP roles
- [CON:tool_learning_time](con/tool_learning_time.md) — Time to learn required tools

### Time and staffing

- [CON:course_workload](con/course_workload.md) — Course workload
- [CON:defense_capacity](con/defense_capacity.md) — Defense capacity
- [CON:group_staffing](con/group_staffing.md) — Group staffing
- [CON:exam_timetable](con/exam_timetable.md) — Quiz and exam timetable
- [CON:investigation_time](con/investigation_time.md) — Setup and investigation time

### Environment and assessment

- [CON:deployment_access](con/deployment_access.md) — Deployment access
- [CON:individual_authorship](con/individual_authorship.md) — Evidence of individual authorship
- [CON:supervision_limits](con/supervision_limits.md) — Limits of supervision on personal laptops
- [CON:official_gradebook](con/official_gradebook.md) — Official gradebook
- [CON:practice_forks](con/practice_forks.md) — Personal forks for practice labs (retired)
- [CON:personal_laptops](con/personal_laptops.md) — Personal laptops and operating systems
- [CON:staging_vm_resources](con/staging_vm_resources.md) — Staging VM resources

<!-- End constraints -->
