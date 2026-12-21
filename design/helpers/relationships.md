# Course design relationship reference

Use the [model diagram](../model.md#how-the-parts-fit-together) to trace relationships across records.
Find a link below by its starting entity.
The **Source** column identifies where to maintain the link or which judgment it requires.
Derive the reverse lookup in the last column from that source, even when an index or example repeats the link.

- **Existing** describes current records, including draft plans and proposed catalogue entries.
- **Proposed** describes a link the current format does not capture explicitly.
- **Judgment** requires a person to interpret evidence.

| Link | Meaning | Source | Derived inverse |
| --- | --- | --- | --- |
| Activity addresses outcome | Students work towards this performance. | Existing `activities[].outcomes` | Activities for an outcome |
| Activity implements exercise | An activity names at most one exercise. An exercise can await scheduling or span several activities. | Optional `activities[].exercise` in the plan | Activities for an exercise |
| Activity uses concept, principle or operation | Students encounter or use this item in a specific role. | [Granular links](README.md#granular-teaching-links) in `activities[].teaching` or legacy OP IDs in `activities[].operations` | Activities using an item, by role |
| Check elicits evidence | A student may produce observations or explanations. | Existing `checks[].evidence` describes what to seek. Actual evidence comes from the demonstration or submission. | Check that prompted an observation |
| Check samples outcome | The check probes a particular part of the performance. | `checks[].outcomes`, `evidence` and `limit`, with optional `items` and `guidance` | Checks for an outcome |
| Criterion evaluates evidence | Decide which part of the standard the observation meets. | Judgment against the outcome criterion and limit | Evidence considered for a criterion |
| Evidence informs competency | Decide what the student demonstrated with the help received. | Judgment using the CMP's expectations and the observed work | Evidence supporting a competency judgment |
| Exercise or software cites constraint | Cite any applicable limits and explain their effect. Each limit can apply to many exercises and software choices. | Pilot links from each exercise or software record to [course constraints](../constraints/README.md) | Exercises and software to review when a limit changes |
| Exercise requires capability | Specify any behavior, control or observation needed to complete the task. | Pilot capability references on the exercise | Exercises affected by a gap |
| Exercise requires operation | Identify at least one action students must perform, including any assumed skills. | Pilot OP links with roles on the exercise | Exercises requiring an operation, by role |
| Exercise uses concept or principle | Identify any distinctions or rules students assume or practise. | Pilot item links with roles on the exercise | Exercises using an item, by role |
| Operation supports competency | The action can contribute to a decision. | Proposed CMP references on the OP record. Today its **Independent decision** gives an example. | Operations that can support a competency |
| Outcome requires concept, principle or operation | The performance depends on this item. | Optional `outcomes[].items`. Existing `outcomes[].requires` names earlier outcomes only. | Outcomes depending on an item |
| Outcome states criterion | The standard for this performance. | Existing `outcomes[].criterion` | Outcome owning the criterion |
| Outcome targets competency | The performance contributes to a broader ability. | Existing `outcomes[].targets` and `rationale` | Outcomes targeting a CMP |
| Plan contains activities, defines outcomes and specifies checks | Each detailed record belongs to one plan. | Existing `plan.toml` lists `activities`, `outcomes`, `checks` | Owning plan for each record |
| Plan recommends reading | A page supplies background. | Existing `notes` path, required with a summary `check` | Plans pointing to a page |
| Week identifies plan | Each teaching week has one plan. | `PLAN-NNN` uses the three-digit week number. | Weekly plan |
| Principle relates concepts | The rule depends on these distinctions. | Existing concept links in the principle statement | Principles using a concept |
| Problem anchors plan | A plan can select one central problem. Several plans can select the same problem. | Optional `problem_id` in `plan.toml` | Plans for a problem |
| Problem motivates exercise | A problem can motivate several exercises and an exercise can serve several problems. | **Exercises** links in the [problem record](../problems/README.md) | Problems an exercise helps investigate |
| Software has variant | Each variant belongs to one application or environment. | `software` in the [variant record](../software/README.md) | Variants affected by a software change |
| Activity uses variant | Zero or more per activity. A variant can be reused or await scheduling. | `activities[].variants` | Activities using a variant |
| Variant assumes concept, principle or operation | Record only prior knowledge required by the implementation. | `assumes` in the variant record | Earlier teaching to review |
| Variant cites constraint | Explain which limits affect scope. | Constraint links in the variant record | Variants affected by a limit |
| Variant or shared software provides capability | Evidence applies only under the tested conditions. | Capability assessments on variants or shared environment records | Candidate providers for a capability |
| Tool enables operation | Students can perform the action with this tool. | Existing OP **Tools** list | Operations available with a tool |
| Topic groups concept, principle or operation | The guide develops this distinction, prediction or action. An item may belong to several topics or none. | Optional [Members list](../topics/containers.md#members) in the guide, by record ID | Topics for an item |
