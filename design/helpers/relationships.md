# Course design relationship reference

Use the [model diagram](../model.md#how-the-parts-fit-together) to trace relationships across records.
Find a link below by its starting entity.
The **Source** column identifies where to maintain the link or which judgment it requires.
Derive the reverse lookup in the last column from that source, even when an index or example repeats the link.

Keep the starting situation, goal, decisions, observable result and variations in the [exercise record](../exercises/README.md#adding-records).
Record minutes, prompts, support and evidence choices in the EX for exercise activities, in the [lecture session](../../lectures/lecture-07/session.ncl) and its material for lecture activities, and in the lab schedule for standalone work.
Describe supplied choices in the activity’s task or support text.
[Split activities](../exercises/README.md#scheduling-and-review) when the decision, support, working state or expected evidence changes.

- **Existing** describes current records, including draft plans and proposed catalogue entries.
- **Proposed** describes a link the current format does not capture explicitly.
- **Judgment** requires a person to interpret evidence.

| Link | Meaning | Source | Derived inverse |
| --- | --- | --- | --- |
| Activity addresses outcome | Students work towards this performance. | Existing `activities[].outcomes` | Activities for an outcome |
| Plan schedules exercise | A scheduled EX supplies its local activities and outcomes once. | [Schedule entry](README.md#schedule-an-exercise) in the plan | Plan and time budget for an exercise |
| Activity uses concept, principle or operation | Students encounter or use this item in a specific role. | [Granular links](README.md#granular-teaching-links) in `activities[].teaching` or legacy OP IDs in `activities[].operations` | Activities using an item, by role |
| Check elicits evidence | A student may produce observations or explanations. | Existing `checks[].evidence` describes what to seek. Actual evidence comes from the demonstration or submission. | Check that prompted an observation |
| Check samples outcome | The check probes a particular part of the performance. | `checks[].outcomes`, `evidence` and `limit`, with optional `items` and `guidance` | Checks for an outcome |
| Criterion evaluates evidence | Decide which part of the standard the observation meets. | Judgment against the outcome criterion and limit | Evidence considered for a criterion |
| Evidence informs competency | Decide what the student demonstrated with the help received. | Judgment using the CMP's expectations and the observed work | Evidence supporting a competency judgment |
| Exercise cites constraint | Cite any applicable limits and explain their effect. Each limit can apply to many exercises. | Pilot links from each exercise to [course constraints](../constraints/README.md) | Exercises to review when a limit changes |
| Exercise requires capability | Specify any behavior, control or observation needed to complete the task. | Local `capabilities` record in the EX | Exercises affected by a gap |
| Exercise requires operation | Identify at least one action students must perform, including any assumed skills. | Pilot OP links with roles on the exercise | Exercises requiring an operation, by role |
| Exercise uses concept or principle | Identify any distinctions or rules students assume or practise. | Pilot item links with roles on the exercise | Exercises using an item, by role |
| Operation supports competency | The action can contribute to a decision. | Proposed CMP references on the OP record. Today its **Independent decision** gives an example. | Operations that can support a competency |
| Outcome requires concept, principle or operation | The performance depends on this item. | Optional `outcomes[].items`. Existing `outcomes[].requires` names earlier outcomes only. | Outcomes depending on an item |
| Outcome states criterion | The standard for this performance. | Existing `outcomes[].criterion` | Outcome owning the criterion |
| Outcome targets competency | The performance contributes to a broader ability. | Existing `outcomes[].targets` and `rationale` | Outcomes targeting a CMP |
| Plan contains activities, defines outcomes and specifies checks | A plan combines its own activities and outcomes with scheduled EX records. | Existing `plan.ncl` lists `activities`, `outcomes`, `checks` | Owning plan for each record |
| Plan recommends reading | A page supplies background. | Existing `notes` path, required with a summary `check` | Plans pointing to a page |
| Week identifies plan | Each teaching week has one plan. | `PLAN-NNN` uses the three-digit week number. | Weekly plan |
| Principle relates concepts | The rule depends on these distinctions. | Existing concept links in the principle statement | Principles using a concept |
| Problem anchors plan | A plan can select one central problem. Several plans can select the same problem. | Optional `problem_id` in `plan.ncl` | Plans for a problem |
| Problem motivates exercise | A problem can motivate several exercises and an exercise can serve several problems. | **Exercises** links in the [problem record](../problems/README.md) | Problems an exercise helps investigate |
| Lecture or standalone activity requires software | State what the activity needs or why it needs none. | `software_need` or `no_software` on the activity | Demonstrations and standalone tasks to rehearse |
| Check requires software | Keep grading cases with the assessment or checker. | `software_need` or `no_software` on the check | Checks affected by a change |
| Rehearsal tests a capability | Evidence applies to the tested revision and environment. | `rehearsal.capabilities` in the plan’s review, keyed by exercise and local name | Requirements with missing or unverified support |
| Tool enables operation | Students can perform the action with this tool. | Existing OP **Tools** list | Operations available with a tool |
| Topic groups concept, principle or operation | The guide develops this distinction, prediction or action. An item may belong to several topics or none. | Optional [Members list](../topics/containers.md#members) in the guide, by record ID | Topics for an item |

## Course review

Maintain each link at its source and derive the inverse by finding references to the target.
These links can be many-to-many.
A past difficulty need not generate a risk, and an operational goal needs no competency.
See the [setup example](../model.md#worked-example--setup-delays).

| Link | Meaning | Source | Derived inverse |
| --- | --- | --- | --- |
| PP cites historical source | A report or observation documents a difficulty and consequence. | [Pain point](../pain-points/README.md) account | Pain points reported by a source |
| TOS cites PP | The difficulty helps explain why failure matters. | [Goal](../threshold-of-success/README.md) rationale | Goals motivated by a pain point |
| TOS concerns CMP | The goal measures a specified aspect of performance across students. | Goal definition | Goals involving a competency |
| TOS specifies check or delivery record | Identify the planned prompt and criterion or the operational measurement. | Goal collection procedure | Goals relying on a check or delivery record |
| TOS cites observed evidence | Aggregate individual judgments or actual delivery observations for the iteration. | Judgment in the dated goal evaluation | Evaluations using a result |
| RISK cites PP or ASM | A past difficulty supports concern or a premise affects exposure. | [Risk](../risks/README.md) assessment | Risks to revisit after a correction or premise check |
| RISK threatens TOS or CON | The event could prevent success or breach a limit. | Risk impact | Risks to a goal or constraint |
| CDR cites PP, advances TOS or mitigates RISK | Explain what motivated the choice and its intended effects. | [Decision](../course-decisions/README.md) context and consequences | Decisions responding to a difficulty, goal or risk |
| CDR shapes plan, delivery or assessment | Identify where the choice takes effect. | Decision consequences | Decisions behind a plan, procedure or assessment rule |
| CON cites PP | Explain why the limit matters alongside its binding basis. | [Constraint](../constraints/README.md) rationale | Constraints informed by a difficulty |
| CON derives from CDR | A chosen allocation determines a limit. | Derived constraint's premises | Limits to reconsider if the choice changes |
