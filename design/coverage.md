<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-*/plan.ncl, design/plans/plan/PLAN-*/coverage.ncl, design/assumptions/coverage.ncl, design/curriculum/prerequisites.ncl or their imports instead.
Regenerate with render_coverage.py.
-->

# Preparation before use

Use the [catalogue](#catalogue) to find the first mapped opportunities and demands.
Follow the item number to inspect every use, including later gaps.
See the [teaching model](model.md) and [regeneration guide](helpers/README.md#review-preparation-before-use).

## Lifecycle

| Role        | What counts                                                                                                            |
| ----------- | ---------------------------------------------------------------------------------------------------------------------- |
| Mention     | Naming an item earns no teaching credit.                                                                               |
| Introduce   | Explain meaning and purpose. Legacy introductions may also represent demonstrations.                                   |
| Demonstrate | Model an application.                                                                                                  |
| Practise    | Students apply the item. Guided practice supplies or supports decisions. Independent practice leaves them to students. |
| Assume      | Require prior knowledge without teaching it.                                                                           |
| Check       | Elicit evidence only for the sampled action.                                                                           |

## Locations

| Location         | How to count evidence                                                                                         |
| ---------------- | ------------------------------------------------------------------------------------------------------------- |
| Wiki             | Availability, membership and links alone earn no credit.                                                      |
| Assigned reading | Count the assigned explanation or demonstration at scheduled completion and trace its prerequisites.          |
| Lecture or lab   | Either can teach. Respect exercise entry and ordered operations. Unordered links cannot establish precedence. |
| Outside class    | Finishing an exercise continues it. Revision revisits earlier work.                                           |
| Quiz or exam     | Match prior opportunities to the reasoning and tools actually checked.                                        |
| Software Project | Separate justified expectations from observations within their recorded scope.                                |

## Findings

These findings are advisory.
An error calls for earlier instruction or relevant practice before independent assessment.
For warnings, check guided practice, performance fit and whether introduced items get used.
For unknowns, resolve missing identities, order, support or review limits before inferring absence.
Planned opportunities cannot establish mastery.

11 weeks · 94 catalogue items · 56 uncatalogued requirements.

| Demand paths | Errors | Warnings | Unknown | OK  |
| ------------ | ------ | -------- | ------- | --- |
| 625          | 0      | 0        | 619     | 6   |

Across planned and authored rows, 185 are used, 5 introduced only and 110 unused.
Introduction-only warnings are separate from demand counts.

- Warning · [29](#item-29) [CONCEPT@TOPIC:testing//measurement-boundary · Measurement boundary](../wiki/testing.md#measurement-boundary) · planned introduction without mapped use
- Warning · [41](#item-41) [LVL@CMP:inspect-stored-state//select-record/basic · Inspect stored state for a specific case (select-record/basic)](competencies/cmp/inspect-stored-state.md) · planned introduction without mapped use
- Warning · [68](#item-68) [TOOL@TOPIC:database//pgadmin · pgAdmin](../wiki/database.md#pgadmin) · planned introduction without mapped use
- Warning · [94](#item-94) [TOOL@TOPIC:testing//pytest · pytest](../wiki/testing.md#pytest) · planned introduction without mapped use
- Warning · [96](#item-96) Aggregate, log event and trace span · planned introduction without mapped use

## Catalogue

Weeks show the earliest mapped candidates.
Multiplicity includes ties and uncertain order.
Direct use includes assumptions, practice and checks.
Indirect use follows prerequisite paths.
A dash means no mapped milestone or no applicable demand.
Unused means no mapped use in that evidence stream.
Introduction and preparation pairs summarize all demands.
Only strictly earlier opportunities in the same stream count.

| Item             | Name                                                                                                                                                                                     | Evidence | Intro  | Demo   | Guided | Independent | Guidance unknown | Assume | Direct  | Indirect | Check  | Use             | Introduction / preparation                                     |
| ---------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------ | ------ | ------ | ----------- | ---------------- | ------ | ------- | -------- | ------ | --------------- | -------------------------------------------------------------- |
| [1](#item-1)     | [CMP:communicate-evidence · Communicate evidence for a decision](competencies/cmp/communicate-evidence.md)                                                                               | planned  | W10    | W1     | W2     | —           | W3               | —      | W2      | —        | W7     | used            | earlier / unknown                                              |
| [1](#item-1)     | [CMP:communicate-evidence · Communicate evidence for a decision](competencies/cmp/communicate-evidence.md)                                                                               | authored | —      | —      | —      | —           | —                | —      | W1      | —        | W1     | used            | unknown / unknown                                              |
| [2](#item-2)     | [CMP:determine-requirement · Determine which requirement applies](competencies/cmp/determine-requirement.md)                                                                             | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [2](#item-2)     | [CMP:determine-requirement · Determine which requirement applies](competencies/cmp/determine-requirement.md)                                                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [3](#item-3)     | [CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](competencies/cmp/diagnose-discrepancy.md)                                                                               | planned  | W10    | —      | W7     | —           | —                | —      | W4      | —        | W4     | used            | unknown / unknown<br>earlier / unknown                         |
| [3](#item-3)     | [CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](competencies/cmp/diagnose-discrepancy.md)                                                                               | authored | —      | —      | —      | —           | —                | —      | W7      | —        | W7     | used            | unknown / unknown                                              |
| [4](#item-4)     | [CMP:evaluate-check · Judge whether a check can detect a violation](competencies/cmp/evaluate-check.md)                                                                                  | planned  | W8     | —      | —      | W8          | —                | —      | W7 × 2  | —        | W7 × 2 | used            | unknown / unknown<br>earlier / unknown                         |
| [4](#item-4)     | [CMP:evaluate-check · Judge whether a check can detect a violation](competencies/cmp/evaluate-check.md)                                                                                  | authored | —      | —      | W7     | —           | —                | —      | W7      | —        | W8 × 2 | used            | unknown / unknown                                              |
| [5](#item-5)     | [CMP:evaluate-repairs · Evaluate competing repairs](competencies/cmp/evaluate-repairs.md)                                                                                                | planned  | W10    | —      | —      | —           | —                | —      | W7      | —        | W7     | used            | unknown / unknown<br>earlier / unknown                         |
| [5](#item-5)     | [CMP:evaluate-repairs · Evaluate competing repairs](competencies/cmp/evaluate-repairs.md)                                                                                                | authored | —      | —      | W8     | —           | —                | —      | W7      | —        | W7     | used            | unknown / unknown                                              |
| [6](#item-6)     | [CMP:explain-transformation · Explain how code transforms an input](competencies/cmp/explain-transformation.md)                                                                          | planned  | W1     | —      | —      | —           | —                | —      | W2      | —        | W2     | used            | earlier / unknown                                              |
| [6](#item-6)     | [CMP:explain-transformation · Explain how code transforms an input](competencies/cmp/explain-transformation.md)                                                                          | authored | —      | —      | —      | —           | —                | —      | W1      | —        | W1     | used            | unknown / unknown                                              |
| [7](#item-7)     | [CMP:inspect-stored-state · Inspect stored state for a specific case](competencies/cmp/inspect-stored-state.md)                                                                          | planned  | W7 × 2 | —      | W3     | W7          | —                | —      | W3      | —        | W4     | used            | unknown / unknown<br>earlier / unknown                         |
| [7](#item-7)     | [CMP:inspect-stored-state · Inspect stored state for a specific case](competencies/cmp/inspect-stored-state.md)                                                                          | authored | —      | —      | —      | W7          | —                | —      | W3      | —        | W3     | used            | unknown / unknown                                              |
| [8](#item-8)     | [CMP:interpret-ci-run · Interpret a CI run](competencies/cmp/interpret-ci-run.md)                                                                                                        | planned  | W2     | —      | —      | —           | W8               | —      | W3      | —        | W3     | used            | earlier / unknown                                              |
| [8](#item-8)     | [CMP:interpret-ci-run · Interpret a CI run](competencies/cmp/interpret-ci-run.md)                                                                                                        | authored | —      | —      | —      | —           | W8               | —      | W2      | —        | W2     | used            | unknown / unknown                                              |
| [9](#item-9)     | [CMP:judge-compliance · Judge compliance with supplied quality criteria](competencies/cmp/judge-compliance.md)                                                                           | planned  | W10    | —      | —      | —           | W6               | —      | W6      | —        | W7     | used            | unknown / unknown                                              |
| [9](#item-9)     | [CMP:judge-compliance · Judge compliance with supplied quality criteria](competencies/cmp/judge-compliance.md)                                                                           | authored | —      | —      | —      | —           | —                | —      | W9      | —        | W9     | used            | unknown / unknown                                              |
| [10](#item-10)   | [CMP:localize-reachability-failure · Localize a service reachability failure](competencies/cmp/localize-reachability-failure.md)                                                         | planned  | —      | —      | —      | —           | —                | —      | W4      | —        | W4     | used            | unknown / unknown                                              |
| [10](#item-10)   | [CMP:localize-reachability-failure · Localize a service reachability failure](competencies/cmp/localize-reachability-failure.md)                                                         | authored | —      | —      | —      | —           | —                | —      | W4      | —        | W4     | used            | unknown / unknown                                              |
| [11](#item-11)   | [CMP:locate-code · Locate code by responsibility](competencies/cmp/locate-code.md)                                                                                                       | planned  | W5     | —      | —      | —           | —                | W7     | W7      | —        | W7     | used            | earlier / unknown                                              |
| [11](#item-11)   | [CMP:locate-code · Locate code by responsibility](competencies/cmp/locate-code.md)                                                                                                       | authored | —      | —      | W7     | —           | W5               | W7     | W5      | —        | —      | used            | unknown / unknown<br>unknown / sufficient                      |
| [12](#item-12)   | [CMP:prepare-change · Prepare a focused change for review](competencies/cmp/prepare-change.md)                                                                                           | planned  | W2     | —      | —      | —           | —                | —      | W2      | —        | W2     | used            | unknown / unknown<br>earlier / unknown                         |
| [12](#item-12)   | [CMP:prepare-change · Prepare a focused change for review](competencies/cmp/prepare-change.md)                                                                                           | authored | —      | —      | —      | —           | W2               | —      | W2      | —        | —      | used            | unknown / unknown                                              |
| [13](#item-13)   | [CMP:prevent-credential-disclosure · Prevent credential disclosure](competencies/cmp/prevent-credential-disclosure.md)                                                                   | planned  | —      | —      | —      | —           | —                | W5     | W5      | —        | —      | used            | unknown / unknown                                              |
| [13](#item-13)   | [CMP:prevent-credential-disclosure · Prevent credential disclosure](competencies/cmp/prevent-credential-disclosure.md)                                                                   | authored | —      | —      | —      | —           | —                | W5     | W5      | —        | —      | used            | unknown / unknown                                              |
| [14](#item-14)   | [CMP:reconcile-metric · Reconcile a metric with its source records](competencies/cmp/reconcile-metric.md)                                                                                | planned  | W7     | —      | —      | —           | —                | —      | W8      | —        | W8     | used            | earlier / unknown                                              |
| [14](#item-14)   | [CMP:reconcile-metric · Reconcile a metric with its source records](competencies/cmp/reconcile-metric.md)                                                                                | authored | —      | —      | W9     | —           | —                | —      | W9 × 2  | —        | W9     | used            | unknown / unknown                                              |
| [15](#item-15)   | [CMP:recover-service · Recover one service without losing state](competencies/cmp/recover-service.md)                                                                                    | planned  | —      | —      | —      | —           | —                | —      | W4 × 2  | —        | W4 × 2 | used            | unknown / unknown                                              |
| [15](#item-15)   | [CMP:recover-service · Recover one service without losing state](competencies/cmp/recover-service.md)                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [16](#item-16)   | [CMP:reproduce-discrepancy · Reproduce a discrepancy](competencies/cmp/reproduce-discrepancy.md)                                                                                         | planned  | W10    | —      | —      | —           | —                | —      | W11     | —        | W11    | used            | earlier / unknown                                              |
| [16](#item-16)   | [CMP:reproduce-discrepancy · Reproduce a discrepancy](competencies/cmp/reproduce-discrepancy.md)                                                                                         | authored | —      | —      | —      | —           | W5               | —      | W5      | —        | W10    | used            | unknown / unknown                                              |
| [17](#item-17)   | [CMP:run-known-revision · Run a known revision](competencies/cmp/run-known-revision.md)                                                                                                  | planned  | W1     | —      | —      | —           | W1               | —      | W1      | —        | W2 × 3 | used            | unknown / unknown<br>earlier / unknown                         |
| [17](#item-17)   | [CMP:run-known-revision · Run a known revision](competencies/cmp/run-known-revision.md)                                                                                                  | authored | —      | —      | —      | —           | W2               | —      | W1      | —        | W1     | used            | unknown / unknown                                              |
| [18](#item-18)   | [CMP:trace-behavior · Trace system behavior](competencies/cmp/trace-behavior.md)                                                                                                         | planned  | W2     | —      | —      | W9          | W6               | —      | W5      | W4       | W5     | used            | earlier / unknown<br>earlier / sufficient                      |
| [18](#item-18)   | [CMP:trace-behavior · Trace system behavior](competencies/cmp/trace-behavior.md)                                                                                                         | authored | —      | —      | W5     | —           | W6               | —      | W2      | W7       | W2     | used            | unknown / unknown<br>unknown / sufficient                      |
| [19](#item-19)   | [CMP:verify-access-rule · Verify an access rule](competencies/cmp/verify-access-rule.md)                                                                                                 | planned  | W5     | —      | —      | —           | —                | —      | W6 × 2  | —        | W6 × 2 | used            | earlier / unknown                                              |
| [19](#item-19)   | [CMP:verify-access-rule · Verify an access rule](competencies/cmp/verify-access-rule.md)                                                                                                 | authored | —      | —      | W5     | —           | —                | —      | W5 × 2  | —        | W5     | used            | unknown / unknown                                              |
| [20](#item-20)   | [CMP:verify-deployment · Verify a deployed revision](competencies/cmp/verify-deployment.md)                                                                                              | planned  | W2     | —      | —      | —           | W4               | W3     | W2      | —        | W2     | used            | earlier / unknown                                              |
| [20](#item-20)   | [CMP:verify-deployment · Verify a deployed revision](competencies/cmp/verify-deployment.md)                                                                                              | authored | —      | —      | —      | —           | W2               | —      | W2      | —        | —      | used            | unknown / unknown                                              |
| [21](#item-21)   | [CONCEPT@TOPIC:access//authorization · Authorization](../wiki/access.md#authorization)                                                                                                   | planned  | W5     | —      | —      | —           | —                | —      | —       | W5       | —      | used            | unknown / unknown<br>earlier / unknown                         |
| [21](#item-21)   | [CONCEPT@TOPIC:access//authorization · Authorization](../wiki/access.md#authorization)                                                                                                   | authored | —      | —      | —      | —           | —                | W5     | W5      | W5 × 2   | —      | used            | unknown / unknown                                              |
| [22](#item-22)   | [CONCEPT@TOPIC:containers/storage//bind-mount · Bind mount](../wiki/containers/storage.md#bind-mount)                                                                                    | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [22](#item-22)   | [CONCEPT@TOPIC:containers/storage//bind-mount · Bind mount](../wiki/containers/storage.md#bind-mount)                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [23](#item-23)   | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../wiki/containers/storage.md#container-writable-layer)                                          | planned  | W3 × 2 | —      | W3     | —           | —                | W3     | W3      | W3 × 2   | —      | used            | unknown / unknown<br>earlier / unknown                         |
| [23](#item-23)   | [CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../wiki/containers/storage.md#container-writable-layer)                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [24](#item-24)   | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../wiki/containers/storage.md#named-volume)                                                                              | planned  | W3 × 2 | —      | W3 × 2 | —           | —                | W3     | W3      | —        | W3     | used            | earlier / unknown                                              |
| [24](#item-24)   | [CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../wiki/containers/storage.md#named-volume)                                                                              | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [25](#item-25)   | [CONCEPT@TOPIC:database//composite-key · Composite key](../wiki/database.md#composite-key)                                                                                               | planned  | W7 × 2 | —      | W7 × 2 | —           | —                | W7     | W7 × 2  | —        | —      | used            | earlier / unknown                                              |
| [25](#item-25)   | [CONCEPT@TOPIC:database//composite-key · Composite key](../wiki/database.md#composite-key)                                                                                               | authored | W7     | —      | W7     | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown<br>earlier / sufficient<br>earlier / unknown |
| [26](#item-26)   | [CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../wiki/database.md#current-state-and-event-history)                                         | planned  | W7     | —      | W7 × 2 | —           | —                | —      | W7 × 2  | W1 × 2   | —      | used            | unknown / unknown<br>earlier / unknown                         |
| [26](#item-26)   | [CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../wiki/database.md#current-state-and-event-history)                                         | authored | —      | —      | —      | —           | —                | W7     | W7      | W1       | —      | used            | unknown / unknown                                              |
| [27](#item-27)   | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../wiki/networking.md#loopback-address)                                                                                  | planned  | W4     | —      | W4     | —           | —                | W4 × 2 | W4 × 2  | W4 × 2   | W4     | used            | unknown / unknown<br>earlier / unknown                         |
| [27](#item-27)   | [CONCEPT@TOPIC:networking//loopback-address · Loopback address](../wiki/networking.md#loopback-address)                                                                                  | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [28](#item-28)   | [CONCEPT@TOPIC:networking//published-port · Published port](../wiki/networking.md#published-port)                                                                                        | planned  | W4     | —      | W4     | —           | —                | W4 × 2 | W4 × 2  | W4 × 2   | W4     | used            | unknown / unknown<br>earlier / unknown                         |
| [28](#item-28)   | [CONCEPT@TOPIC:networking//published-port · Published port](../wiki/networking.md#published-port)                                                                                        | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [29](#item-29)   | [CONCEPT@TOPIC:testing//measurement-boundary · Measurement boundary](../wiki/testing.md#measurement-boundary)                                                                            | planned  | W8     | —      | —      | —           | —                | —      | —       | —        | —      | introduced only | — / —                                                          |
| [29](#item-29)   | [CONCEPT@TOPIC:testing//measurement-boundary · Measurement boundary](../wiki/testing.md#measurement-boundary)                                                                            | authored | —      | —      | —      | —           | W9               | —      | W9      | —        | —      | used            | unknown / unknown                                              |
| [30](#item-30)   | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../wiki/testing.md#test-oracle)                                                                                                       | planned  | W8     | —      | W7 × 2 | W7          | —                | W4     | W1      | W7 × 2   | W1     | used            | unknown / unknown<br>earlier / unknown                         |
| [30](#item-30)   | [CONCEPT@TOPIC:testing//test-oracle · Test oracle](../wiki/testing.md#test-oracle)                                                                                                       | authored | —      | —      | W7     | —           | —                | W7     | W6      | W7       | W6     | used            | unknown / unknown<br>unknown / sufficient                      |
| [31](#item-31)   | [LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · Diagnose the cause of a discrepancy (challenge-explanation/basic)](competencies/cmp/diagnose-discrepancy.md)                | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [31](#item-31)   | [LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · Diagnose the cause of a discrepancy (challenge-explanation/basic)](competencies/cmp/diagnose-discrepancy.md)                | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [32](#item-32)   | [LVL@CMP:diagnose-discrepancy//compare-causes/basic · Diagnose the cause of a discrepancy (compare-causes/basic)](competencies/cmp/diagnose-discrepancy.md)                              | planned  | —      | —      | —      | W7          | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [32](#item-32)   | [LVL@CMP:diagnose-discrepancy//compare-causes/basic · Diagnose the cause of a discrepancy (compare-causes/basic)](competencies/cmp/diagnose-discrepancy.md)                              | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [33](#item-33)   | [LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](competencies/cmp/diagnose-discrepancy.md)                        | planned  | —      | —      | W3     | —           | —                | —      | W3 × 2  | —        | W3     | used            | unknown / unknown                                              |
| [33](#item-33)   | [LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](competencies/cmp/diagnose-discrepancy.md)                        | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [34](#item-34)   | [LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](competencies/cmp/evaluate-check.md)                                       | planned  | —      | —      | —      | W7          | —                | —      | W7      | —        | W7 × 2 | used            | unknown / unknown                                              |
| [34](#item-34)   | [LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](competencies/cmp/evaluate-check.md)                                       | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [35](#item-35)   | [LVL@CMP:evaluate-check//strengthen-check/basic · Judge whether a check can detect a violation (strengthen-check/basic)](competencies/cmp/evaluate-check.md)                             | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [35](#item-35)   | [LVL@CMP:evaluate-check//strengthen-check/basic · Judge whether a check can detect a violation (strengthen-check/basic)](competencies/cmp/evaluate-check.md)                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [36](#item-36)   | [LVL@CMP:evaluate-repairs//compare-runs/basic · Evaluate competing repairs (compare-runs/basic)](competencies/cmp/evaluate-repairs.md)                                                   | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [36](#item-36)   | [LVL@CMP:evaluate-repairs//compare-runs/basic · Evaluate competing repairs (compare-runs/basic)](competencies/cmp/evaluate-repairs.md)                                                   | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [37](#item-37)   | [LVL@CMP:evaluate-repairs//judge-criteria/basic · Evaluate competing repairs (judge-criteria/basic)](competencies/cmp/evaluate-repairs.md)                                               | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [37](#item-37)   | [LVL@CMP:evaluate-repairs//judge-criteria/basic · Evaluate competing repairs (judge-criteria/basic)](competencies/cmp/evaluate-repairs.md)                                               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [38](#item-38)   | [LVL@CMP:evaluate-repairs//predict-patches/basic · Evaluate competing repairs (predict-patches/basic)](competencies/cmp/evaluate-repairs.md)                                             | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [38](#item-38)   | [LVL@CMP:evaluate-repairs//predict-patches/basic · Evaluate competing repairs (predict-patches/basic)](competencies/cmp/evaluate-repairs.md)                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [39](#item-39)   | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](competencies/cmp/inspect-stored-state.md)                             | planned  | W7     | —      | W3 × 2 | —           | —                | —      | W3 × 2  | —        | W7     | used            | unknown / unknown<br>earlier / unknown                         |
| [39](#item-39)   | [LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](competencies/cmp/inspect-stored-state.md)                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [40](#item-40)   | [LVL@CMP:inspect-stored-state//compare-rows/intermediate · Inspect stored state for a specific case (compare-rows/intermediate)](competencies/cmp/inspect-stored-state.md)               | planned  | —      | —      | —      | W7          | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [40](#item-40)   | [LVL@CMP:inspect-stored-state//compare-rows/intermediate · Inspect stored state for a specific case (compare-rows/intermediate)](competencies/cmp/inspect-stored-state.md)               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [41](#item-41)   | [LVL@CMP:inspect-stored-state//select-record/basic · Inspect stored state for a specific case (select-record/basic)](competencies/cmp/inspect-stored-state.md)                           | planned  | W7     | —      | —      | —           | —                | —      | —       | —        | —      | introduced only | — / —                                                          |
| [41](#item-41)   | [LVL@CMP:inspect-stored-state//select-record/basic · Inspect stored state for a specific case (select-record/basic)](competencies/cmp/inspect-stored-state.md)                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [42](#item-42)   | [LVL@CMP:judge-compliance//judge-observations/basic · Judge compliance with supplied quality criteria (judge-observations/basic)](competencies/cmp/judge-compliance.md)                  | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [42](#item-42)   | [LVL@CMP:judge-compliance//judge-observations/basic · Judge compliance with supplied quality criteria (judge-observations/basic)](competencies/cmp/judge-compliance.md)                  | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [43](#item-43)   | [LVL@CMP:localize-reachability-failure//bound-failure/basic · Localize a service reachability failure (bound-failure/basic)](competencies/cmp/localize-reachability-failure.md)          | planned  | —      | —      | W4     | —           | —                | —      | W4      | —        | —      | used            | unknown / unknown                                              |
| [43](#item-43)   | [LVL@CMP:localize-reachability-failure//bound-failure/basic · Localize a service reachability failure (bound-failure/basic)](competencies/cmp/localize-reachability-failure.md)          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [44](#item-44)   | [LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](competencies/cmp/localize-reachability-failure.md)        | planned  | —      | —      | W4 × 2 | —           | —                | —      | W4 × 2  | —        | W4     | used            | unknown / unknown                                              |
| [44](#item-44)   | [LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](competencies/cmp/localize-reachability-failure.md)        | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [45](#item-45)   | [LVL@CMP:locate-code//find-handler/basic · Locate code by responsibility (find-handler/basic)](competencies/cmp/locate-code.md)                                                          | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [45](#item-45)   | [LVL@CMP:locate-code//find-handler/basic · Locate code by responsibility (find-handler/basic)](competencies/cmp/locate-code.md)                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [46](#item-46)   | [LVL@CMP:locate-code//follow-calls/basic · Locate code by responsibility (follow-calls/basic)](competencies/cmp/locate-code.md)                                                          | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [46](#item-46)   | [LVL@CMP:locate-code//follow-calls/basic · Locate code by responsibility (follow-calls/basic)](competencies/cmp/locate-code.md)                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [47](#item-47)   | [LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](competencies/cmp/reconcile-metric.md)                           | planned  | W7     | —      | W7     | —           | —                | —      | W7      | —        | W7     | used            | earlier / unknown                                              |
| [47](#item-47)   | [LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](competencies/cmp/reconcile-metric.md)                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [48](#item-48)   | [LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](competencies/cmp/reconcile-metric.md)                           | planned  | —      | —      | W7 × 2 | —           | —                | —      | W7 × 2  | —        | —      | used            | unknown / unknown                                              |
| [48](#item-48)   | [LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](competencies/cmp/reconcile-metric.md)                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [49](#item-49)   | [LVL@CMP:recover-service//capture-baseline/basic · Recover one service without losing state (capture-baseline/basic)](competencies/cmp/recover-service.md)                               | planned  | —      | —      | W3 × 2 | —           | —                | —      | W3 × 2  | —        | —      | used            | unknown / unknown                                              |
| [49](#item-49)   | [LVL@CMP:recover-service//capture-baseline/basic · Recover one service without losing state (capture-baseline/basic)](competencies/cmp/recover-service.md)                               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [50](#item-50)   | [LVL@CMP:recover-service//isolate-restart/basic · Recover one service without losing state (isolate-restart/basic)](competencies/cmp/recover-service.md)                                 | planned  | —      | —      | W3     | —           | —                | —      | W3      | —        | —      | used            | unknown / unknown                                              |
| [50](#item-50)   | [LVL@CMP:recover-service//isolate-restart/basic · Recover one service without losing state (isolate-restart/basic)](competencies/cmp/recover-service.md)                                 | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [51](#item-51)   | [LVL@CMP:recover-service//verify-recovery/basic · Recover one service without losing state (verify-recovery/basic)](competencies/cmp/recover-service.md)                                 | planned  | —      | —      | W3     | —           | —                | —      | W3      | —        | W3     | used            | unknown / unknown                                              |
| [51](#item-51)   | [LVL@CMP:recover-service//verify-recovery/basic · Recover one service without losing state (verify-recovery/basic)](competencies/cmp/recover-service.md)                                 | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [52](#item-52)   | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](competencies/cmp/run-known-revision.md)                                               | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [52](#item-52)   | [LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](competencies/cmp/run-known-revision.md)                                               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [53](#item-53)   | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](competencies/cmp/trace-behavior.md)                                                          | planned  | —      | —      | W4     | —           | —                | —      | W4      | —        | —      | used            | unknown / unknown                                              |
| [53](#item-53)   | [LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](competencies/cmp/trace-behavior.md)                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [54](#item-54)   | [LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](competencies/cmp/trace-behavior.md)                                                            | planned  | —      | —      | W4 × 2 | —           | —                | —      | W4 × 2  | —        | W4     | used            | unknown / unknown                                              |
| [54](#item-54)   | [LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](competencies/cmp/trace-behavior.md)                                                            | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [55](#item-55)   | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](competencies/cmp/verify-deployment.md)                                                   | planned  | —      | —      | W4 × 2 | —           | —                | —      | W4 × 2  | —        | W4     | used            | unknown / unknown                                              |
| [55](#item-55)   | [LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](competencies/cmp/verify-deployment.md)                                                   | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [56](#item-56)   | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../wiki/containers/storage.md#replacement-reuses-mounted-data)                   | planned  | W3     | —      | W3     | —           | —                | W3     | W3      | —        | W3     | used            | unknown / unknown<br>earlier / unknown                         |
| [56](#item-56)   | [PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../wiki/containers/storage.md#replacement-reuses-mounted-data)                   | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [57](#item-57)   | [PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../wiki/containers/storage.md#restart-preserves-writable-layer) | planned  | W3     | —      | W3     | —           | —                | —      | W3      | —        | —      | used            | unknown / unknown<br>earlier / unknown                         |
| [57](#item-57)   | [PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../wiki/containers/storage.md#restart-preserves-writable-layer) | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [58](#item-58)   | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../wiki/database.md#latest-accepted-update)                                    | planned  | W10    | W1     | W7 × 2 | W7          | W1               | W7     | W1      | —        | W7 × 2 | used            | unknown / unknown<br>earlier / unknown                         |
| [58](#item-58)   | [PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../wiki/database.md#latest-accepted-update)                                    | authored | W7     | —      | —      | —           | W1               | W7     | W1      | —        | —      | used            | unknown / unknown<br>earlier / unknown                         |
| [59](#item-59)   | [PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../wiki/database.md#moving-preserves-total)                                           | planned  | W7     | —      | W7 × 2 | —           | —                | W7     | W1      | —        | W1     | used            | unknown / unknown<br>earlier / unknown                         |
| [59](#item-59)   | [PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../wiki/database.md#moving-preserves-total)                                           | authored | —      | —      | —      | —           | —                | W8     | W8      | —        | —      | used            | unknown / unknown                                              |
| [60](#item-60)   | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../wiki/networking.md#loopback-only-publication)                | planned  | W4     | —      | W4 × 2 | —           | W4               | W4 × 2 | W4      | —        | W4     | used            | unknown / unknown<br>earlier / unknown                         |
| [60](#item-60)   | [PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../wiki/networking.md#loopback-only-publication)                | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [61](#item-61)   | [TOOL@TOPIC:backend//fastapi · FastAPI](../wiki/backend.md#fastapi)                                                                                                                      | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [61](#item-61)   | [TOOL@TOPIC:backend//fastapi · FastAPI](../wiki/backend.md#fastapi)                                                                                                                      | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [62](#item-62)   | [TOOL@TOPIC:backend//python-debugger · Python debugger](../wiki/backend.md#python-debugger)                                                                                              | planned  | —      | W5     | —      | —           | —                | —      | W6      | —        | W6     | used            | earlier / unknown                                              |
| [62](#item-62)   | [TOOL@TOPIC:backend//python-debugger · Python debugger](../wiki/backend.md#python-debugger)                                                                                              | authored | —      | —      | W5     | W5          | W5               | —      | W5 × 3  | —        | —      | used            | unknown / unknown                                              |
| [63](#item-63)   | [TOOL@TOPIC:backend//swagger-ui · Swagger UI](../wiki/backend.md#swagger-ui)                                                                                                             | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [63](#item-63)   | [TOOL@TOPIC:backend//swagger-ui · Swagger UI](../wiki/backend.md#swagger-ui)                                                                                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [64](#item-64)   | [TOOL@TOPIC:browser//browser · Browser](../wiki/browser.md#browser)                                                                                                                      | planned  | —      | —      | W7 × 2 | —           | —                | W7     | W7 × 2  | —        | —      | used            | unknown / unknown                                              |
| [64](#item-64)   | [TOOL@TOPIC:browser//browser · Browser](../wiki/browser.md#browser)                                                                                                                      | authored | —      | —      | —      | —           | W2               | —      | W2      | —        | —      | used            | unknown / unknown                                              |
| [65](#item-65)   | [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../wiki/browser.md#browser-devtools)                                                                                           | planned  | —      | —      | W7 × 3 | —           | —                | W7     | W7 × 3  | —        | —      | used            | unknown / unknown                                              |
| [65](#item-65)   | [TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../wiki/browser.md#browser-devtools)                                                                                           | authored | —      | —      | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [66](#item-66)   | [TOOL@TOPIC:containers/storage//docker · Docker](../wiki/containers/storage.md#docker)                                                                                                   | planned  | —      | —      | —      | —           | —                | —      | W1 × 2  | —        | W1 × 2 | used            | unknown / unknown                                              |
| [66](#item-66)   | [TOOL@TOPIC:containers/storage//docker · Docker](../wiki/containers/storage.md#docker)                                                                                                   | authored | —      | —      | —      | —           | W1               | —      | W1      | —        | —      | used            | unknown / unknown                                              |
| [67](#item-67)   | [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../wiki/containers/storage.md#docker-compose)                                                                           | planned  | —      | —      | W3 × 4 | —           | —                | W4 × 2 | W3 × 4  | —        | W3 × 2 | used            | unknown / unknown                                              |
| [67](#item-67)   | [TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../wiki/containers/storage.md#docker-compose)                                                                           | authored | —      | —      | W3     | —           | —                | —      | W3      | —        | —      | used            | unknown / unknown                                              |
| [68](#item-68)   | [TOOL@TOPIC:database//pgadmin · pgAdmin](../wiki/database.md#pgadmin)                                                                                                                    | planned  | —      | W7 × 2 | —      | —           | —                | —      | —       | —        | —      | introduced only | — / —                                                          |
| [68](#item-68)   | [TOOL@TOPIC:database//pgadmin · pgAdmin](../wiki/database.md#pgadmin)                                                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [69](#item-69)   | [TOOL@TOPIC:database//postgresql · PostgreSQL](../wiki/database.md#postgresql)                                                                                                           | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [69](#item-69)   | [TOOL@TOPIC:database//postgresql · PostgreSQL](../wiki/database.md#postgresql)                                                                                                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [70](#item-70)   | [TOOL@TOPIC:database//psql · psql](../wiki/database.md#psql)                                                                                                                             | planned  | —      | —      | W7 × 2 | W7          | —                | —      | W7 × 2  | —        | W7 × 2 | used            | unknown / unknown                                              |
| [70](#item-70)   | [TOOL@TOPIC:database//psql · psql](../wiki/database.md#psql)                                                                                                                             | authored | —      | —      | W10    | —           | —                | —      | W10     | —        | —      | used            | unknown / unknown                                              |
| [71](#item-71)   | [TOOL@TOPIC:devshell//direnv · direnv](../wiki/devshell.md#direnv)                                                                                                                       | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [71](#item-71)   | [TOOL@TOPIC:devshell//direnv · direnv](../wiki/devshell.md#direnv)                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [72](#item-72)   | [TOOL@TOPIC:devshell//gitlens · GitLens](../wiki/devshell.md#gitlens)                                                                                                                    | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [72](#item-72)   | [TOOL@TOPIC:devshell//gitlens · GitLens](../wiki/devshell.md#gitlens)                                                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [73](#item-73)   | [TOOL@TOPIC:devshell//nickel · Nickel](../wiki/devshell.md#nickel)                                                                                                                       | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [73](#item-73)   | [TOOL@TOPIC:devshell//nickel · Nickel](../wiki/devshell.md#nickel)                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [74](#item-74)   | [TOOL@TOPIC:devshell//nix · Nix](../wiki/devshell.md#nix)                                                                                                                                | planned  | —      | W1     | —      | —           | W1               | —      | W1      | —        | W1     | used            | unknown / unknown<br>earlier / unknown                         |
| [74](#item-74)   | [TOOL@TOPIC:devshell//nix · Nix](../wiki/devshell.md#nix)                                                                                                                                | authored | —      | —      | —      | —           | W1 × 2           | —      | W1 × 2  | —        | —      | used            | unknown / unknown                                              |
| [75](#item-75)   | [TOOL@TOPIC:devshell//pnpm · pnpm](../wiki/devshell.md#pnpm)                                                                                                                             | planned  | —      | —      | W7     | —           | —                | —      | W7      | —        | —      | used            | unknown / unknown                                              |
| [75](#item-75)   | [TOOL@TOPIC:devshell//pnpm · pnpm](../wiki/devshell.md#pnpm)                                                                                                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [76](#item-76)   | [TOOL@TOPIC:devshell//vs-code · VS Code](../wiki/devshell.md#vs-code)                                                                                                                    | planned  | —      | —      | W7     | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [76](#item-76)   | [TOOL@TOPIC:devshell//vs-code · VS Code](../wiki/devshell.md#vs-code)                                                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [77](#item-77)   | [TOOL@TOPIC:integration//git · Git](../wiki/integration.md#git)                                                                                                                          | planned  | —      | W2     | W1     | —           | W2               | W2     | W1      | —        | —      | used            | unknown / unknown<br>earlier / sufficient<br>earlier / unknown |
| [77](#item-77)   | [TOOL@TOPIC:integration//git · Git](../wiki/integration.md#git)                                                                                                                          | authored | —      | —      | W1     | —           | W2 × 2           | W7     | W1      | —        | —      | used            | unknown / unknown<br>unknown / sufficient                      |
| [78](#item-78)   | [TOOL@TOPIC:integration//github · GitHub](../wiki/integration.md#github)                                                                                                                 | planned  | —      | W2     | W1 × 2 | —           | W1               | —      | W1 × 3  | —        | W2     | used            | unknown / unknown                                              |
| [78](#item-78)   | [TOOL@TOPIC:integration//github · GitHub](../wiki/integration.md#github)                                                                                                                 | authored | —      | —      | —      | —           | W1 × 3           | —      | W1 × 3  | —        | —      | used            | unknown / unknown                                              |
| [79](#item-79)   | [TOOL@TOPIC:integration//github-actions · GitHub Actions](../wiki/integration.md#github-actions)                                                                                         | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [79](#item-79)   | [TOOL@TOPIC:integration//github-actions · GitHub Actions](../wiki/integration.md#github-actions)                                                                                         | authored | —      | —      | —      | —           | W8               | —      | W8      | —        | —      | used            | unknown / unknown                                              |
| [80](#item-80)   | [TOOL@TOPIC:integration//lab-script · Course script (./lab)](../wiki/integration.md#lab-script)                                                                                          | planned  | —      | —      | W2     | —           | —                | W3     | W2      | —        | —      | used            | unknown / unknown                                              |
| [80](#item-80)   | [TOOL@TOPIC:integration//lab-script · Course script (./lab)](../wiki/integration.md#lab-script)                                                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [81](#item-81)   | [TOOL@TOPIC:networking//curl · curl](../wiki/networking.md#curl)                                                                                                                         | planned  | —      | —      | W3 × 4 | —           | —                | W4     | W3 × 4  | —        | W3     | used            | unknown / unknown                                              |
| [81](#item-81)   | [TOOL@TOPIC:networking//curl · curl](../wiki/networking.md#curl)                                                                                                                         | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [82](#item-82)   | [TOOL@TOPIC:observability//openobserve · OpenObserve](../wiki/observability.md#openobserve)                                                                                              | planned  | —      | W9 × 2 | W4 × 2 | —           | —                | —      | W4 × 2  | —        | —      | used            | unknown / unknown                                              |
| [82](#item-82)   | [TOOL@TOPIC:observability//openobserve · OpenObserve](../wiki/observability.md#openobserve)                                                                                              | authored | —      | —      | W10    | —           | W6               | —      | W5      | —        | W5     | used            | unknown / unknown                                              |
| [83](#item-83)   | [TOOL@TOPIC:python//poe · Poe the Poet (poe)](../wiki/python.md#poe)                                                                                                                     | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [83](#item-83)   | [TOOL@TOPIC:python//poe · Poe the Poet (poe)](../wiki/python.md#poe)                                                                                                                     | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [84](#item-84)   | [TOOL@TOPIC:python//pyright · Pyright](../wiki/python.md#pyright)                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [84](#item-84)   | [TOOL@TOPIC:python//pyright · Pyright](../wiki/python.md#pyright)                                                                                                                        | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [85](#item-85)   | [TOOL@TOPIC:python//python-interpreter · Python interpreter](../wiki/python.md#python-interpreter)                                                                                       | planned  | —      | W1     | W7 × 2 | —           | —                | —      | W1      | —        | W1     | used            | earlier / unknown                                              |
| [85](#item-85)   | [TOOL@TOPIC:python//python-interpreter · Python interpreter](../wiki/python.md#python-interpreter)                                                                                       | authored | —      | —      | —      | —           | W1               | —      | W1      | —        | —      | used            | unknown / unknown                                              |
| [86](#item-86)   | [TOOL@TOPIC:python//ruff · Ruff](../wiki/python.md#ruff)                                                                                                                                 | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [86](#item-86)   | [TOOL@TOPIC:python//ruff · Ruff](../wiki/python.md#ruff)                                                                                                                                 | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [87](#item-87)   | [TOOL@TOPIC:python//ty · ty](../wiki/python.md#ty)                                                                                                                                       | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [87](#item-87)   | [TOOL@TOPIC:python//ty · ty](../wiki/python.md#ty)                                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [88](#item-88)   | [TOOL@TOPIC:python//uv · uv](../wiki/python.md#uv)                                                                                                                                       | planned  | —      | —      | W7 × 3 | —           | —                | —      | W7 × 3  | —        | —      | used            | unknown / unknown                                              |
| [88](#item-88)   | [TOOL@TOPIC:python//uv · uv](../wiki/python.md#uv)                                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [89](#item-89)   | [TOOL@TOPIC:shell//jq · jq](../wiki/shell.md#jq)                                                                                                                                         | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [89](#item-89)   | [TOOL@TOPIC:shell//jq · jq](../wiki/shell.md#jq)                                                                                                                                         | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [90](#item-90)   | [TOOL@TOPIC:shell//ripgrep · ripgrep](../wiki/shell.md#ripgrep)                                                                                                                          | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [90](#item-90)   | [TOOL@TOPIC:shell//ripgrep · ripgrep](../wiki/shell.md#ripgrep)                                                                                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [91](#item-91)   | [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../wiki/shell.md#terminal-and-shell)                                                                                         | planned  | —      | —      | W7 × 2 | —           | —                | W1     | W1      | —        | —      | used            | unknown / unknown                                              |
| [91](#item-91)   | [TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../wiki/shell.md#terminal-and-shell)                                                                                         | authored | —      | —      | —      | —           | —                | W1     | W1      | —        | —      | used            | unknown / unknown                                              |
| [92](#item-92)   | [TOOL@TOPIC:ssh//ssh · SSH](../wiki/ssh.md#ssh)                                                                                                                                          | planned  | —      | —      | W2     | —           | —                | W4     | W2      | —        | —      | used            | unknown / unknown                                              |
| [92](#item-92)   | [TOOL@TOPIC:ssh//ssh · SSH](../wiki/ssh.md#ssh)                                                                                                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [93](#item-93)   | [TOOL@TOPIC:testing//playwright · Playwright](../wiki/testing.md#playwright)                                                                                                             | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [93](#item-93)   | [TOOL@TOPIC:testing//playwright · Playwright](../wiki/testing.md#playwright)                                                                                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [94](#item-94)   | [TOOL@TOPIC:testing//pytest · pytest](../wiki/testing.md#pytest)                                                                                                                         | planned  | —      | W8     | —      | —           | —                | —      | —       | —        | —      | introduced only | — / —                                                          |
| [94](#item-94)   | [TOOL@TOPIC:testing//pytest · pytest](../wiki/testing.md#pytest)                                                                                                                         | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [95](#item-95)   | Adapt a Python assertion to compare both counts                                                                                                                                          | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [95](#item-95)   | Adapt a Python assertion to compare both counts                                                                                                                                          | authored | —      | —      | —      | —           | —                | W8     | W8      | —        | —      | used            | unknown / unknown                                              |
| [96](#item-96)   | Aggregate, log event and trace span                                                                                                                                                      | planned  | W9     | —      | —      | —           | —                | —      | —       | —        | —      | introduced only | — / —                                                          |
| [96](#item-96)   | Aggregate, log event and trace span                                                                                                                                                      | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [97](#item-97)   | Authentication and session validity                                                                                                                                                      | planned  | —      | —      | —      | —           | —                | W5     | W5      | —        | —      | used            | unknown / unknown                                              |
| [97](#item-97)   | Authentication and session validity                                                                                                                                                      | authored | —      | —      | —      | —           | —                | —      | W5 × 2  | —        | W5 × 2 | used            | unknown / unknown                                              |
| [98](#item-98)   | Caller frames and argument passing                                                                                                                                                       | planned  | —      | —      | —      | —           | —                | W6     | W6      | —        | —      | used            | unknown / unknown                                              |
| [98](#item-98)   | Caller frames and argument passing                                                                                                                                                       | authored | —      | —      | —      | —           | W6               | W6     | W6 × 3  | —        | W6     | used            | unknown / unknown                                              |
| [99](#item-99)   | Checkout versus embedded build identity                                                                                                                                                  | planned  | —      | —      | —      | —           | —                | W4 × 2 | W4 × 2  | —        | W4     | used            | unknown / unknown                                              |
| [99](#item-99)   | Checkout versus embedded build identity                                                                                                                                                  | authored | —      | —      | —      | —           | —                | —      | W4      | —        | W4     | used            | unknown / unknown                                              |
| [100](#item-100) | Combine SQL predicates for poll and voter                                                                                                                                                | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [100](#item-100) | Combine SQL predicates for poll and voter                                                                                                                                                | authored | —      | W7     | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [101](#item-101) | Committed changes visible to a fresh read                                                                                                                                                | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [101](#item-101) | Committed changes visible to a fresh read                                                                                                                                                | authored | —      | —      | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [102](#item-102) | Compare actual dispatch spacing with the workload schedule                                                                                                                               | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [102](#item-102) | Compare actual dispatch spacing with the workload schedule                                                                                                                               | authored | —      | —      | W9     | —           | —                | —      | W9      | —        | —      | used            | unknown / unknown                                              |
| [103](#item-103) | Compare an unrounded success fraction with an inclusive threshold                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [103](#item-103) | Compare an unrounded success fraction with an inclusive threshold                                                                                                                        | authored | —      | —      | —      | —           | —                | W9     | W9      | —        | —      | used            | unknown / unknown                                              |
| [104](#item-104) | Compare signed-in teacher ID with the target poll owner ID                                                                                                                               | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [104](#item-104) | Compare signed-in teacher ID with the target poll owner ID                                                                                                                               | authored | —      | —      | —      | —           | W5               | —      | W5 × 2  | —        | W5     | used            | unknown / unknown                                              |
| [105](#item-105) | Confirm frozen submission revision and receipt time                                                                                                                                      | planned  | —      | —      | —      | —           | —                | —      | W10     | —        | W10    | used            | unknown / unknown                                              |
| [105](#item-105) | Confirm frozen submission revision and receipt time                                                                                                                                      | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [106](#item-106) | Connection failure versus HTTP response                                                                                                                                                  | planned  | —      | —      | —      | —           | —                | W4     | W4      | —        | —      | used            | unknown / unknown                                              |
| [106](#item-106) | Connection failure versus HTTP response                                                                                                                                                  | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [107](#item-107) | Container identity versus process uptime                                                                                                                                                 | planned  | —      | —      | —      | —           | —                | W3     | W3      | —        | W3     | used            | unknown / unknown                                              |
| [107](#item-107) | Container identity versus process uptime                                                                                                                                                 | authored | —      | —      | —      | —           | —                | —      | W3      | —        | W3     | used            | unknown / unknown                                              |
| [108](#item-108) | Correlate a client attempt with service events by request ID                                                                                                                             | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [108](#item-108) | Correlate a client attempt with service events by request ID                                                                                                                             | authored | —      | —      | W9     | —           | —                | —      | W9      | —        | —      | used            | unknown / unknown                                              |
| [109](#item-109) | Correlate a request with a fresh application event                                                                                                                                       | planned  | —      | —      | W4     | —           | —                | W4 × 2 | W4 × 3  | —        | —      | used            | unknown / unknown                                              |
| [109](#item-109) | Correlate a request with a fresh application event                                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | W4      | —        | W4     | used            | unknown / unknown                                              |
| [110](#item-110) | Directory path containment                                                                                                                                                               | planned  | —      | —      | —      | —           | —                | W3     | W3      | —        | —      | used            | unknown / unknown                                              |
| [110](#item-110) | Directory path containment                                                                                                                                                               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [111](#item-111) | Distinguish checkout state from the running build                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [111](#item-111) | Distinguish checkout state from the running build                                                                                                                                        | authored | —      | —      | —      | —           | —                | W2     | W2 × 2  | —        | W2     | used            | unknown / unknown                                              |
| [112](#item-112) | Distinguish executed checks, skips and setup failures                                                                                                                                    | planned  | —      | —      | —      | —           | —                | —      | —       | W2       | —      | used            | unknown / unknown                                              |
| [112](#item-112) | Distinguish executed checks, skips and setup failures                                                                                                                                    | authored | —      | —      | —      | —           | —                | W8     | W8      | W2       | —      | used            | unknown / unknown                                              |
| [113](#item-113) | Distinguish missing telemetry from an absent request                                                                                                                                     | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [113](#item-113) | Distinguish missing telemetry from an absent request                                                                                                                                     | authored | —      | —      | —      | —           | —                | —      | W9      | —        | W9     | used            | unknown / unknown                                              |
| [114](#item-114) | Distinguish the original commit from a copy label                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [114](#item-114) | Distinguish the original commit from a copy label                                                                                                                                        | authored | —      | —      | —      | —           | —                | W10    | W10     | —        | —      | used            | unknown / unknown                                              |
| [115](#item-115) | Equivalent starting state for independent patch trials                                                                                                                                   | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [115](#item-115) | Equivalent starting state for independent patch trials                                                                                                                                   | authored | —      | —      | —      | —           | —                | W8     | W8      | —        | —      | used            | unknown / unknown                                              |
| [116](#item-116) | Executable lookup on PATH                                                                                                                                                                | planned  | —      | W1     | —      | —           | —                | —      | W1      | —        | W1     | used            | unknown / unknown                                              |
| [116](#item-116) | Executable lookup on PATH                                                                                                                                                                | authored | —      | —      | —      | —           | —                | W1     | W1      | —        | —      | used            | unknown / unknown                                              |
| [117](#item-117) | Execute a self-selected check on the changed case                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | W11     | —        | W11    | used            | unknown / unknown                                              |
| [117](#item-117) | Execute a self-selected check on the changed case                                                                                                                                        | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [118](#item-118) | Filter rows before grouping and counting by choice                                                                                                                                       | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [118](#item-118) | Filter rows before grouping and counting by choice                                                                                                                                       | authored | —      | W7     | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [119](#item-119) | Follow calls from an entry point to the responsible operation                                                                                                                            | planned  | —      | —      | —      | —           | —                | —      | —       | W5       | —      | used            | unknown / unknown                                              |
| [119](#item-119) | Follow calls from an entry point to the responsible operation                                                                                                                            | authored | —      | —      | —      | —           | —                | —      | —       | W5       | —      | used            | unknown / unknown                                              |
| [120](#item-120) | Identify the counting unit and group its records by ID                                                                                                                                   | planned  | —      | —      | —      | —           | —                | W9     | W9      | W7       | —      | used            | unknown / unknown                                              |
| [120](#item-120) | Identify the counting unit and group its records by ID                                                                                                                                   | authored | —      | —      | W9     | —           | —                | —      | W9      | W9 × 2   | —      | used            | unknown / unknown                                              |
| [121](#item-121) | Interpret response status under the supplied API contract                                                                                                                                | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [121](#item-121) | Interpret response status under the supplied API contract                                                                                                                                | authored | —      | —      | —      | —           | —                | W5     | W5      | —        | —      | used            | unknown / unknown                                              |
| [122](#item-122) | Interpret vote response status against the API contract                                                                                                                                  | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [122](#item-122) | Interpret vote response status against the API contract                                                                                                                                  | authored | —      | —      | —      | —           | —                | —      | W6      | —        | W6     | used            | unknown / unknown                                              |
| [123](#item-123) | Invoke the supplied authorization tests                                                                                                                                                  | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [123](#item-123) | Invoke the supplied authorization tests                                                                                                                                                  | authored | —      | —      | —      | —           | W5               | —      | W5      | —        | —      | used            | unknown / unknown                                              |
| [124](#item-124) | Invoke unit and regression checks                                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [124](#item-124) | Invoke unit and regression checks                                                                                                                                                        | authored | —      | —      | —      | —           | W6               | —      | W6      | —        | —      | used            | unknown / unknown                                              |
| [125](#item-125) | Join on account identity rather than display name                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [125](#item-125) | Join on account identity rather than display name                                                                                                                                        | authored | —      | —      | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [126](#item-126) | Keep poll and voter fixed across lookup probes                                                                                                                                           | planned  | —      | —      | —      | —           | —                | W3 × 3 | W3 × 3  | —        | —      | used            | unknown / unknown                                              |
| [126](#item-126) | Keep poll and voter fixed across lookup probes                                                                                                                                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [127](#item-127) | Keep replay edits separate from the frozen submission                                                                                                                                    | planned  | —      | —      | —      | —           | —                | W11    | W11     | —        | —      | used            | unknown / unknown                                              |
| [127](#item-127) | Keep replay edits separate from the frozen submission                                                                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [128](#item-128) | Lab-specific resource retention policy                                                                                                                                                   | planned  | —      | —      | —      | —           | —                | W3     | W3      | —        | —      | used            | unknown / unknown                                              |
| [128](#item-128) | Lab-specific resource retention policy                                                                                                                                                   | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [129](#item-129) | Map service logs to the stalled component                                                                                                                                                | planned  | —      | —      | —      | —           | —                | W3     | W3      | —        | —      | used            | unknown / unknown                                              |
| [129](#item-129) | Map service logs to the stalled component                                                                                                                                                | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [130](#item-130) | Match a results link destination to its poll ID                                                                                                                                          | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [130](#item-130) | Match a results link destination to its poll ID                                                                                                                                          | authored | —      | —      | —      | —           | W2               | W2     | W2 × 2  | —        | —      | used            | unknown / unknown                                              |
| [131](#item-131) | Match response ID to application event                                                                                                                                                   | planned  | —      | —      | W5     | —           | —                | —      | W5      | —        | —      | used            | unknown / unknown                                              |
| [131](#item-131) | Match response ID to application event                                                                                                                                                   | authored | —      | —      | W5     | —           | —                | —      | W5      | —        | —      | used            | unknown / unknown                                              |
| [132](#item-132) | Match response ID to the request log                                                                                                                                                     | planned  | —      | —      | —      | —           | —                | —      | W7      | —        | W7     | used            | unknown / unknown                                              |
| [132](#item-132) | Match response ID to the request log                                                                                                                                                     | authored | —      | —      | —      | —           | —                | W7 × 2 | W7 × 2  | —        | —      | used            | unknown / unknown                                              |
| [133](#item-133) | Match revision identifiers across artifacts                                                                                                                                              | planned  | —      | —      | —      | —           | —                | —      | —       | W2       | —      | used            | unknown / unknown                                              |
| [133](#item-133) | Match revision identifiers across artifacts                                                                                                                                              | authored | —      | —      | —      | —           | —                | W2     | W2 × 2  | W2       | W2     | used            | unknown / unknown                                              |
| [134](#item-134) | Mount source, destination and write path                                                                                                                                                 | planned  | —      | W3     | W3     | —           | —                | W3     | W3 × 2  | W3 × 2   | W3     | used            | unknown / unknown                                              |
| [134](#item-134) | Mount source, destination and write path                                                                                                                                                 | authored | —      | —      | —      | —           | —                | —      | W3      | —        | W3     | used            | unknown / unknown                                              |
| [135](#item-135) | Pinned image versus local build                                                                                                                                                          | planned  | —      | —      | —      | —           | W4               | —      | W4      | —        | —      | used            | unknown / unknown                                              |
| [135](#item-135) | Pinned image versus local build                                                                                                                                                          | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [136](#item-136) | Protected branch approval rules                                                                                                                                                          | planned  | —      | —      | —      | —           | W2               | —      | W2      | —        | —      | used            | unknown / unknown                                              |
| [136](#item-136) | Protected branch approval rules                                                                                                                                                          | authored | —      | —      | —      | —           | —                | W2     | W2      | —        | —      | used            | unknown / unknown                                              |
| [137](#item-137) | Python dictionary lookup and replacement by voter key                                                                                                                                    | planned  | —      | —      | —      | —           | —                | W1     | W1      | —        | —      | used            | unknown / unknown                                              |
| [137](#item-137) | Python dictionary lookup and replacement by voter key                                                                                                                                    | authored | —      | —      | —      | —           | —                | W1     | W1      | —        | —      | used            | unknown / unknown                                              |
| [138](#item-138) | Reassess engineering tradeoffs after constraints change                                                                                                                                  | planned  | —      | —      | —      | —           | W10              | —      | W10     | —        | —      | used            | unknown / unknown                                              |
| [138](#item-138) | Reassess engineering tradeoffs after constraints change                                                                                                                                  | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [139](#item-139) | Reset to identical faulty code between candidates                                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [139](#item-139) | Reset to identical faulty code between candidates                                                                                                                                        | authored | —      | —      | —      | —           | —                | W7     | W7      | —        | —      | used            | unknown / unknown                                              |
| [140](#item-140) | Restore equivalent poll and voter state between trials                                                                                                                                   | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [140](#item-140) | Restore equivalent poll and voter state between trials                                                                                                                                   | authored | —      | —      | —      | —           | —                | W6     | W6      | —        | —      | used            | unknown / unknown                                              |
| [141](#item-141) | Restore the same faulty revision and seed without losing evidence                                                                                                                        | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [141](#item-141) | Restore the same faulty revision and seed without losing evidence                                                                                                                        | authored | —      | —      | W10    | —           | —                | W10    | W10 × 2 | —        | —      | used            | unknown / unknown                                              |
| [142](#item-142) | Reverse proxy route to an upstream service                                                                                                                                               | planned  | —      | —      | —      | —           | W4               | W4     | W4      | —        | —      | used            | unknown / unknown                                              |
| [142](#item-142) | Reverse proxy route to an upstream service                                                                                                                                               | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [143](#item-143) | SSH local forwarding endpoints                                                                                                                                                           | planned  | —      | —      | —      | —           | —                | W4     | W4      | —        | —      | used            | unknown / unknown                                              |
| [143](#item-143) | SSH local forwarding endpoints                                                                                                                                                           | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [144](#item-144) | Select the deployment, poll and observation window                                                                                                                                       | planned  | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [144](#item-144) | Select the deployment, poll and observation window                                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | W9      | —        | W9     | used            | unknown / unknown                                              |
| [145](#item-145) | Separate an HTTP handler from a service rule                                                                                                                                             | planned  | —      | —      | —      | —           | W6               | —      | W6      | —        | —      | used            | unknown / unknown                                              |
| [145](#item-145) | Separate an HTTP handler from a service rule                                                                                                                                             | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [146](#item-146) | Signed token expiry versus central revocation                                                                                                                                            | planned  | —      | —      | —      | —           | W5               | —      | W5      | —        | —      | used            | unknown / unknown                                              |
| [146](#item-146) | Signed token expiry versus central revocation                                                                                                                                            | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [147](#item-147) | Static findings versus observed runtime behavior                                                                                                                                         | planned  | —      | —      | —      | —           | W8               | —      | W8      | —        | —      | used            | unknown / unknown                                              |
| [147](#item-147) | Static findings versus observed runtime behavior                                                                                                                                         | authored | —      | —      | —      | —           | —                | W8     | W8      | —        | —      | used            | unknown / unknown                                              |
| [148](#item-148) | Successful empty lookup versus unavailable storage                                                                                                                                       | planned  | —      | —      | W3     | —           | —                | W3     | W3      | —        | —      | used            | unknown / unknown                                              |
| [148](#item-148) | Successful empty lookup versus unavailable storage                                                                                                                                       | authored | —      | —      | —      | —           | —                | —      | W3      | —        | W3     | used            | unknown / unknown                                              |
| [149](#item-149) | Test boundaries from isolated rule to browser journey                                                                                                                                    | planned  | —      | —      | —      | —           | W8               | —      | W8      | —        | —      | used            | unknown / unknown                                              |
| [149](#item-149) | Test boundaries from isolated rule to browser journey                                                                                                                                    | authored | —      | —      | —      | —           | —                | —      | —       | —        | —      | unused          | — / —                                                          |
| [150](#item-150) | Trace the value that selects a branch                                                                                                                                                    | planned  | —      | —      | —      | —           | —                | —      | W6      | —        | W6     | used            | unknown / unknown                                              |
| [150](#item-150) | Trace the value that selects a branch                                                                                                                                                    | authored | —      | —      | —      | —           | —                | W6     | W6 × 2  | —        | W6     | used            | unknown / unknown                                              |

## Evidence by item

Each demand shows severity, introduction / preparation, location, role, performance, guidance and available context.
Arrows lead from the activity item to its prerequisites.
See [weekly limits](#weekly-limits) for evidence boundaries.

### Item 1

[CMP:communicate-evidence · Communicate evidence for a decision](competencies/cmp/communicate-evidence.md)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · 0–15 minutes · exercise EX-01 · timing unknown · demonstrate · procedure · guided · Report a failing check · Model host, command and result. · design/curriculum/weeks.md#L36-L50
- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Week 2 boundary · timing week-end · practise · explain · guided · Distinguish prediction, observation and interpretation · Example asks for the actual destination and last successful deployment revision. · design/assessment/assessment.md#L694-L700 · earlier teaching W1 demonstrate · later teaching W3 practise, W9 practise, W10 introduce, W10 practise, W11 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · software-project · Development process · timing unknown · practise · explain · unknown · Document reproducible development setup · Containers are one option.
  The lab can supply evidence about required mounts. · external/swp_26/Artifact_Requirements.md#L574 · earlier teaching W1 demonstrate, W2 practise · later teaching W9 practise, W10 introduce, W10 practise, W11 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · report · check report · check · procedure · unknown · Record first-repair observations and competing predictions · Completeness only. · design/assessment/assessment.md#L702-L713 · earlier teaching W1 demonstrate, W2 practise, W3 practise · later teaching W9 practise, W10 introduce, W10 practise, W11 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · software-project · Customer trial · timing unknown · practise · apply · unknown · Record customer use and turn reported problems into traceable actions · Historical trial expectation.
  Telemetry can support follow-up without establishing the customer's experience. · external/swp_26/Assignment_06.md#L198-L206 · earlier teaching W1 demonstrate, W2 practise, W3 practise · later teaching W10 introduce, W10 practise, W11 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · explain · independent · Report conditions, observations, decision and limits · Proposed report prompts available. · design/assessment/exam.md#L43-L59 · earlier teaching W1 demonstrate, W2 practise, W3 practise, W9 practise, W10 introduce · later teaching W11 practise · uncertain teaching W10 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · software-project · 2026 bug report · timing unknown · practise · apply · unknown · Document reproducible steps, environment, expected and actual behavior and fix criteria · Template requirement.
  No prior proficiency inferred. · external/swp_26/Repository_Requirements.md#L126-L132 · earlier teaching W1 demonstrate, W2 practise, W3 practise, W9 practise · later teaching W11 practise · uncertain teaching W10 introduce
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 0–1 min · explain · timing week-end · check · explain · independent · Explain what the replay establishes · Record differences from the submitted report separately. · design/assessment/grading.md#L55-L57 · earlier teaching W1 demonstrate, W2 practise, W3 practise, W9 practise, W10 introduce, W10 practise · uncertain teaching W11 practise
- CMP:communicate-evidence · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · software-project · 2026 customer handover · timing unknown · practise · explain · unknown · Communicate troubleshooting guidance and known limitations · Historical customer-facing documentation requirement.
  Oral reasoning samples only part of this work. · external/swp_26/Artifact_Requirements.md#L584-L595 · earlier teaching W1 demonstrate, W2 practise, W3 practise, W9 practise, W10 introduce, W10 practise

**Authored · used**

- CMP:communicate-evidence · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Evidence check · exercise EX-01 · timing unknown · check · apply · unknown · Report retry and partner-only results · Record outcomes separately. · labs/lab-01/lab/exercises/exercise-01/exercise.ncl · Evidence check
- CMP:communicate-evidence · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · submission · exercise EX-04 · timing unknown · check · explain · independent · Submit predictions, observations and repair rationale · Report and applied repair due before leaving. · labs/lab-10/lab/exercises/exercise-04/README.md#submission

### Item 2

[CMP:determine-requirement · Determine which requirement applies](competencies/cmp/determine-requirement.md)

**Planned · unused**

**Authored · unused**

### Item 3

[CMP:diagnose-discrepancy · Diagnose the cause of a discrepancy](competencies/cmp/diagnose-discrepancy.md)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 3 · timing quiz-start · check · apply · independent · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 3 · later teaching W7 practise, W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Week 5 boundary · timing week-end · check · changed-case · unknown · Distinguish missing authentication from denied ownership · Changed request and API contract.
  Hint level unspecified. · design/plans/plan/PLAN-05/plan.ncl · check · later teaching W7 practise, W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 3 · timing quiz-start · check · apply · independent · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 3 · later teaching W7 practise, W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 4 · timing quiz-start · check · apply · independent · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 4 · later teaching W7 practise, W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · unknown · guided · ACT@PLAN-07//forecast-counts · later teaching W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-03//replay-demo · exercise EX-03 · check CHECK@LAB-07//EX-03//replay-demo · check · explain · guided · Separate extra input from wrong allocation · Replay does not sample debugger use. · labs/lab-07/lab/exercises/exercise-03/exercise.ncl · replay-demo · earlier teaching W7 practise · later teaching W10 introduce
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 3 · timing quiz-start · check · explain · independent · Explain a correct total with a wrong split · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 3 · earlier teaching W7 practise · later teaching W10 introduce
- CMP:diagnose-discrepancy · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · apply · independent · Predict conflicting observations and identify disconfirming evidence · Access to diffs allowed. · design/assessment/exam.md#L27-L31 · earlier teaching W7 practise, W10 introduce
- CMP:diagnose-discrepancy · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 2–4 min · interpret · timing week-end · check · changed-case · independent · Explain how the observed result affects the diagnosis · Compare the observation with the predictions even if it agrees with the report. · design/assessment/grading.md#L62-L66 · earlier teaching W7 practise, W10 introduce

**Authored · used**

- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · check · explain · guided · Explain 3/0, 2/0 and 1/1 · Only the final result is the working API response. · labs/lab-07/lab/exercises/exercise-03/README.md#evidence-check · proficiency unresolved
- CMP:diagnose-discrepancy · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · submission · exercise EX-03 · timing unknown · check · explain · independent · Distinguish competing explanations · Record revision, inputs and observations. · labs/lab-10/lab/exercises/exercise-03/README.md#submission

### Item 4

[CMP:evaluate-check · Judge whether a check can detect a violation](competencies/cmp/evaluate-check.md)

**Planned · used**

- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified
- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:evaluate-check · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-04//repeat-demo · exercise EX-04 · check CHECK@LAB-07//EX-04//repeat-demo · check · apply · guided · Show a wrong split passing the total · Example visible. · labs/lab-07/lab/exercises/exercise-04/exercise.ncl · repeat-demo · later teaching W8 introduce, W8 practise, W10 introduce
- CMP:evaluate-check · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · Proposed paper claim · check quiz · timing unknown · check · changed-case · independent · Judge a different claim · Paper inputs supplied.
  Separate from QUIZ-07. · design/plans/plan/PLAN-07/plan.ncl · checks.quiz · later teaching W8 introduce, W8 practise, W10 introduce
- CMP:evaluate-check · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 4 · timing quiz-start · check · apply · independent · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 4 · later teaching W8 introduce, W10 introduce · uncertain teaching W8 practise
- CMP:evaluate-check · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Proposed prediction · timing unknown · practise · apply · independent · Predict a separating input · Proposed comparison before running patches.
  Draft exercise already names both directions. · design/plans/testing.md#L36-L43 · later teaching W10 introduce · uncertain teaching W8 introduce
- CMP:evaluate-check · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 2 · timing quiz-start · check · apply · independent · Identify a violation missed by passing tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 2 · earlier teaching W8 introduce, W8 practise · later teaching W10 introduce
- CMP:evaluate-check · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · apply · independent · Expose an accepted violation and adapt the check · Run the revision against both results.
  An incomplete check is promised. · design/assessment/exam.md#L32-L37 · earlier teaching W8 introduce, W8 practise, W10 introduce
- CMP:evaluate-check · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 2–4 min · select · timing week-end · check · changed-case · independent · Choose evidence that tests the predictions · Any suitable method.
  A supplied evidence source leaves independent selection untested. · design/assessment/grading.md#L59-L66 · earlier teaching W8 introduce, W8 practise, W10 introduce
- CMP:evaluate-check · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 4–5 min · next check · timing week-end · check · changed-case · independent · Choose a further check and explain the implications of alternative outcomes · Explain possible results.
  A second execution is not prescribed. · design/assessment/exam.md#L71-L72 · earlier teaching W8 introduce, W8 practise, W10 introduce

**Authored · used**

- CMP:evaluate-check · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · changed-case · guided · Predict both outputs on a changed input · Partner changes the case.
  Record help. · labs/lab-07/lab/exercises/exercise-04/README.md#evidence-check · proficiency unresolved · later teaching W8 practise
- CMP:evaluate-check · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · guided · Compare a total-only assertion with the required split · Draft supplies 2/0 and 1/1. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W7 practise
- CMP:evaluate-check · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-02 · timing unknown · check · explain · unknown · Bound the passing claim and give an untested case · No additional example specified. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Evidence check · earlier teaching W7 practise · uncertain teaching W8 practise
- CMP:evaluate-check · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Show the missed difference · Present failing assertion and matching request. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Evidence check · earlier teaching W7 practise · uncertain teaching W8 practise

### Item 5

[CMP:evaluate-repairs · Evaluate competing repairs](competencies/cmp/evaluate-repairs.md)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-04//claim · exercise EX-04 · check CHECK@LAB-07//EX-04//claim · check · explain · unknown · Explain limits of candidate evidence · Saved inputs and explanation. · labs/lab-07/lab/exercises/exercise-04/exercise.ncl · claim · later teaching W10 introduce
- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 4 · timing quiz-start · check · apply · independent · Select the repair supported by the tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 4 · later teaching W10 introduce
- CMP:evaluate-repairs · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · apply · independent · Justify candidate verdicts against the requirements · Separately tested patches and comparison evidence required. · design/assessment/grading.md#L33-L37 · earlier teaching W10 introduce
- CMP:evaluate-repairs · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 1–2 min · predict · timing week-end · check · changed-case · independent · Predict both repairs aloud and justify each prediction before execution · TA changes one input, requirement or observation.
  Diffs remain available. · design/assessment/exam.md#L69-L70 · earlier teaching W10 introduce

**Authored · used**

- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · check · apply · guided · Defend both verdicts · The provided example can supply the separating input. · labs/lab-07/lab/exercises/exercise-04/README.md#evidence-check · proficiency unresolved · later teaching W8 practise
- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · guided · Compare repairs on equivalent inputs · Both directions and per-choice checks prescribed. · labs/lab-08/lab/exercises/exercise-04/exercise.ncl · Draft exercise
- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-04 · timing unknown · check · explain · unknown · Justify a repair and remaining gap · Compare expected and observed counts for every run. · labs/lab-08/lab/exercises/exercise-04/exercise.ncl · Evidence check · uncertain teaching W8 practise
- CMP:evaluate-repairs · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · draft-exercise · exercise EX-04 · timing unknown · check · apply · independent · Choose a distinguishing input and test both candidates · Patches available from the start.
  The input decision remains individual. · labs/lab-10/lab/exercises/exercise-04/README.md#draft-exercise · earlier teaching W8 practise

### Item 6

[CMP:explain-transformation · Explain how code transforms an input](competencies/cmp/explain-transformation.md)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · introduce · unknown · unknown · PLAN-01/lecture · form unspecified
- [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · introduce · unknown · unknown · PLAN-06/lecture · form unspecified
- CMP:explain-transformation · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · quiz · QUIZ-02 check 3 · timing quiz-start · check · apply · independent · Predict a supplied input’s result · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution. · assessment/quizzes/quiz/QUIZ-02.ncl · check 3 · earlier teaching W1 introduce · later teaching W6 introduce
- CMP:explain-transformation · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 1 · timing quiz-start · check · apply · independent · Predict the valid vote branch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 1 · earlier teaching W1 introduce, W6 introduce
- CMP:explain-transformation · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 5 · timing quiz-start · check · apply · independent · Predict the branch for a valid vote · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 5 · earlier teaching W1 introduce, W6 introduce

**Authored · used**

- CMP:explain-transformation · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Evidence check · exercise EX-02 · timing unknown · check · apply · unknown · Compare prediction and changed entry · One supplied switch. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Evidence check

### Item 7

[CMP:inspect-stored-state · Inspect stored state for a specific case](competencies/cmp/inspect-stored-state.md)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · introduce · unknown · unknown · ACT@PLAN-07//lookup · form unspecified
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//join-accounts · introduce · unknown · unknown · ACT@PLAN-07//lookup · proficiency unresolved · form unspecified
- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · unknown · guided · ACT@LAB-03//EX-03//compare · proficiency unresolved · later teaching W7 introduce, W7 practise
- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 2 · timing quiz-start · check · apply · independent · Select a query separating missing data from display failure · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 2 · earlier teaching W3 practise · later teaching W7 introduce, W7 practise
- CMP:inspect-stored-state · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//save-choices · practise · unknown · independent · ACT@LAB-07//EX-02//inspect · proficiency unresolved · earlier teaching W3 practise, W7 introduce
- CMP:inspect-stored-state · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-02//filter-demo · exercise EX-02 · check CHECK@LAB-07//EX-02//filter-demo · check · apply · guided · Relate changed row to refreshed counts · Explain unchanged controls. · labs/lab-07/lab/exercises/exercise-02/exercise.ncl · filter-demo · earlier teaching W3 practise, W7 introduce, W7 practise
- CMP:inspect-stored-state · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 1 · timing quiz-start · check · apply · independent · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 1 · earlier teaching W3 practise, W7 introduce, W7 practise
- CMP:inspect-stored-state · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 5 · timing quiz-start · check · apply · independent · Select the latest vote per voter · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 5 · earlier teaching W3 practise, W7 introduce, W7 practise

**Authored · used**

- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Evidence check · exercise EX-01 · activity baseline · check · apply · unknown · Confirm the initial vote · Record service IDs and database uptime. · labs/lab-03/lab/exercises/exercise-01/exercise.ncl · Evidence check · later teaching W7 practise
- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-01 · timing unknown · check · procedure · unknown · Record the initial poll and choice · Existing vote required.
  Read method unspecified. · labs/lab-06/lab/exercises/exercise-01/exercise.ncl · Evidence check · later teaching W7 practise
- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-03 · timing unknown · check · apply · unknown · Compare stored choice and response before and after repair · A status alone cannot establish persistence. · labs/lab-06/lab/exercises/exercise-03/exercise.ncl · Evidence check · later teaching W7 practise
- CMP:inspect-stored-state · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · apply · independent · Adapt the lookup to Ana · Initial attempt only.
  Record hints and elapsed time. · labs/lab-07/lab/exercises/exercise-02/README.md#try-the-trace-yourself · proficiency unresolved

### Item 8

[CMP:interpret-ci-run · Interpret a CI run](competencies/cmp/interpret-ci-run.md)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · CI evidence · introduce · explain · unknown · Explain what a CI run establishes · Planned explanation only. · design/curriculum/weeks.md#L75
- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified
- CMP:interpret-ci-run · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 2 · timing quiz-start · check · recognize · independent · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 2 · earlier teaching W2 introduce · later teaching W8 introduce, W8 practise
- CMP:interpret-ci-run · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Week 8 boundary · timing week-end · check · apply · unknown · Select the strongest supported CI claim · Use executed checks and name a concrete untested case. · design/plans/plan/PLAN-08/plan.ncl · check · earlier teaching W2 introduce, W8 introduce · uncertain teaching W8 practise
- CMP:interpret-ci-run · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · software-project · 2026 release acceptance · timing unknown · practise · apply · unknown · Verify protected-branch CI evidence · Run links, reports and documented exceptions required. · external/swp_26/Assignment_04.md#L223-L227 · earlier teaching W2 introduce · uncertain teaching W8 introduce
- CMP:interpret-ci-run · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 1 · timing quiz-start · check · apply · independent · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 1 · earlier teaching W2 introduce, W8 introduce, W8 practise
- CMP:interpret-ci-run · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 5 · timing quiz-start · check · apply · independent · Identify the journeys executed by CI · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 5 · earlier teaching W2 introduce, W8 introduce, W8 practise

**Authored · used**

- CMP:interpret-ci-run · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Report the tested revision and behavior · Record both destinations.
  Workflow contents unavailable. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Evidence check · later teaching W8 practise
- CMP:interpret-ci-run · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-01 · timing unknown · check · recognize · unknown · Match local revision to workflow commit · Record the baseline voting result before edits.
  No job diagnosis sampled. · labs/lab-08/lab/exercises/exercise-01/exercise.ncl · Evidence check · uncertain teaching W8 practise
- CMP:interpret-ci-run · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Map workflow steps to the requirement · Green run and matching source specified. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise

### Item 9

[CMP:judge-compliance · Judge compliance with supplied quality criteria](competencies/cmp/judge-compliance.md)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:judge-compliance · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · software-project · 2026 assignments · timing unknown · practise · apply · unknown · Verify maintenance acceptance criteria before merge · Keep affected tests current.
  Running supplied checks samples only part of this work. · external/swp_26/Assignment_06.md#L212-L220 · later teaching W7 practise, W8 practise, W10 introduce
- CMP:judge-compliance · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · software-project · 2026 verification · timing unknown · practise · apply · unknown · Verify acceptance criteria before merge · Maintain affected tests.
  The local exercise compares functions only. · external/swp_26/Assignment_06.md#L216-L220 · earlier teaching W6 practise · later teaching W8 practise, W10 introduce
- CMP:judge-compliance · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · api-filter · check api-filter · check · apply · unknown · Restrict results to the requested poll · Submitted API behavior only.
  No switch. · design/assessment/assessment.md#L602-L624 · earlier teaching W6 practise · later teaching W8 practise, W10 introduce · uncertain teaching W7 practise
- CMP:judge-compliance · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · software-project · 2026 release acceptance · timing unknown · practise · apply · unknown · Document customer acceptance runs · Three active scenarios.
  One browser replay samples only a single journey. · external/swp_26/Assignment_04.md#L257-L271 · earlier teaching W6 practise, W7 practise · later teaching W10 introduce
- CMP:judge-compliance · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 3 · timing quiz-start · check · apply · independent · Judge release acceptance against supplied criteria · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 3 · earlier teaching W6 practise, W7 practise, W8 practise · later teaching W10 introduce
- CMP:judge-compliance · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Week 9 boundary · timing week-end · check · apply · unknown · Justify the performance verdict · Use tested workload, measurement boundary and every attempt. · design/plans/plan/PLAN-09/plan.ncl · check · earlier teaching W6 practise, W7 practise, W8 practise · later teaching W10 introduce
- CMP:judge-compliance · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 4 · timing quiz-start · check · apply · independent · Judge the reliability claim from a load trial · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 4 · earlier teaching W6 practise, W7 practise, W8 practise · later teaching W10 introduce

**Authored · used**

- CMP:judge-compliance · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-04 · timing unknown · check · apply · unknown · Justify the verdict and workload scope · Show denominator and handling of failures. · labs/lab-09/lab/exercises/exercise-04/exercise.ncl · Evidence check
- CMP:judge-compliance · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · draft-exercise · exercise EX-04 · timing unknown · check · apply · independent · Verify the chosen repair on both original cases · Compare fresh baselines with repaired behavior. · labs/lab-10/lab/exercises/exercise-04/README.md#draft-exercise

### Item 10

[CMP:localize-reachability-failure · Localize a service reachability failure](competencies/cmp/localize-reachability-failure.md)

**Planned · used**

- CMP:localize-reachability-failure · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · Changed failure · exercise EX-03 · check CHECK@LAB-04//EX-03//route-demo · check · changed-case · guided · Choose the next check when only the laptop fails · Diagram and view supplied.
  VM success at the assigned IP rules out loopback alone. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · route-demo.evidence
- CMP:localize-reachability-failure · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 2 · timing quiz-start · check · apply · independent · Identify the first failed hop from two probes · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 2
- CMP:localize-reachability-failure · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 4 · timing quiz-start · check · apply · independent · Distinguish binding from routing failure · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 4

**Authored · used**

- CMP:localize-reachability-failure · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · Evidence check · exercise EX-02 · activity probe · check · apply · unknown · Identify the failed hop · Record client, address, status and matching event. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · Evidence check

### Item 11

[CMP:locate-code · Locate code by responsibility](competencies/cmp/locate-code.md)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified
- [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · introduce · unknown · unknown · PLAN-06/lecture · form unspecified
- CMP:locate-code · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 2 · timing quiz-start · check · apply · independent · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 2 · earlier teaching W5 introduce, W6 introduce
- CMP:locate-code · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-02 · exercise EX-02 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-02 · earlier teaching W5 introduce, W6 introduce
- CMP:locate-code · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · unknown · unknown · ACT@LAB-07//EX-02//inspect · proficiency unresolved · earlier teaching W5 introduce, W6 introduce

**Authored · used**

- CMP:locate-code · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Locate the ownership comparison · Fix supplied.
  Inspection comes first. · labs/lab-05/lab/exercises/exercise-03/exercise.ncl · Draft exercise · later teaching W6 practise, W7 practise
- CMP:locate-code · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Match the switch to its HTTP handler · Faulty revision and matching staging fixture specified. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W5 practise · later teaching W7 practise
- CMP:locate-code · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · apply · independent · Before help.
  Record the last step completed alone. · labs/lab-07/backend/presentation/http.py#L115-L123 · Match the POST and concrete poll path to the parameterized vote handler. · proficiency unresolved · earlier teaching W5 practise, W6 practise · later teaching W7 practise
- CMP:locate-code · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · apply · guided · Find the vote write · Optional route through Polls.vote to save_vote. · labs/lab-07/lab/hints.md#trace-the-code · proficiency unresolved · earlier teaching W5 practise, W6 practise
- CMP:locate-code · **unknown** · unknown / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · assume · apply · guided · Trace the results call with hints available. · labs/lab-07/backend/application/use_cases.py#L51-L53 · Separate repository selection from tally allocation. · proficiency unresolved · earlier teaching W5 practise, W6 practise, W7 practise

### Item 12

[CMP:prepare-change · Prepare a focused change for review](competencies/cmp/prepare-change.md)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · introduce · unknown · unknown · PLAN-02/lecture · form unspecified
- CMP:prepare-change · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · quiz · QUIZ-02 check 4 · timing quiz-start · check · apply · independent · Select files for a focused change · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution. · assessment/quizzes/quiz/QUIZ-02.ncl · check 4 · later teaching W2 introduce
- CMP:prepare-change · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 1 · timing quiz-start · check · apply · independent · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 1 · earlier teaching W2 introduce
- CMP:prepare-change · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 5 · timing quiz-start · check · apply · independent · Select the smallest reviewable diff · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 5 · earlier teaching W2 introduce

**Authored · used**

- CMP:prepare-change · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Correct the link and inspect the PR diff · Faulty branch and expected destinations specified.
  No unrelated edits specified. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Draft exercise · later teaching W6 practise
- CMP:prepare-change · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Patch the service branch · Patch contents and amount of guidance unavailable. · labs/lab-06/lab/exercises/exercise-03/exercise.ncl · Draft exercise · earlier teaching W2 practise

### Item 13

[CMP:prevent-credential-disclosure · Prevent credential disclosure](competencies/cmp/prevent-credential-disclosure.md)

**Planned · used**

- CMP:prevent-credential-disclosure · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · software-project · 2026 customer access · timing unknown · assume · apply · unknown · Separate private access details from public evidence · Private submission channel specified. · external/swp_26/Assignment_05.md#L22

**Authored · used**

- CMP:prevent-credential-disclosure · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-02 · timing unknown · assume · apply · unknown · Exclude session credentials from notes · No redaction example in the prompt. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Evidence check

### Item 14

[CMP:reconcile-metric · Reconcile a metric with its source records](competencies/cmp/reconcile-metric.md)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · introduce · unknown · unknown · ACT@PLAN-07//group · form unspecified
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · introduce · unknown · unknown · PLAN-09/lecture · form unspecified
- CMP:reconcile-metric · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 2 · timing quiz-start · check · apply · independent · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 2 · earlier teaching W7 introduce · later teaching W9 introduce
- CMP:reconcile-metric · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Week 9 boundary · timing week-end · check · explain · unknown · Explain the deduplicated failure count · No query authoring specified. · design/plans/plan/PLAN-09/plan.ncl · check · earlier teaching W7 introduce, W9 introduce
- CMP:reconcile-metric · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 2 · timing quiz-start · check · apply · independent · Count distinct failed requests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 2 · earlier teaching W7 introduce, W9 introduce
- CMP:reconcile-metric · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 3 · timing quiz-start · check · explain · independent · Explain dashboard and log disagreement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 3 · earlier teaching W7 introduce, W9 introduce

**Authored · used**

- CMP:reconcile-metric · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · guided · Align dashboard and event filters · Interval and poll specified.
  Snapshots referenced. · labs/lab-09/lab/exercises/exercise-03/exercise.ncl · Draft exercise
- CMP:reconcile-metric · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Explain distinct failures versus error records · Report both counts.
  No actual snapshot supplied. · labs/lab-09/lab/exercises/exercise-03/exercise.ncl · Evidence check · uncertain teaching W9 practise

### Item 15

[CMP:recover-service · Recover one service without losing state](competencies/cmp/recover-service.md)

**Planned · used**

- CMP:recover-service · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 1 · timing quiz-start · check · apply · independent · Predict survival after container replacement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 1
- CMP:recover-service · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 4 · timing quiz-start · check · apply · independent · Select recovery preserving the volume · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 4
- CMP:recover-service · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 5 · timing quiz-start · check · apply · independent · Predict survival after replacement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 5

**Authored · unused**

### Item 16

[CMP:reproduce-discrepancy · Reproduce a discrepancy](competencies/cmp/reproduce-discrepancy.md)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- CMP:reproduce-discrepancy · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 0–1 min · reproduce · timing week-end · check · apply · independent · Reproduce the decisive observation · Frozen work and diffs available.
  Only the decisive part is requested. · design/assessment/exam.md#L66-L68 · earlier teaching W10 introduce

**Authored · used**

- CMP:reproduce-discrepancy · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · unknown · Reproduce the owner failure through the API · Owner specified.
  Request invocation absent. · labs/lab-05/lab/exercises/exercise-03/exercise.ncl · Draft exercise
- CMP:reproduce-discrepancy · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · draft-exercise · exercise EX-03 · timing unknown · check · apply · independent · Reproduce the failure and working comparison · Cases supplied. · labs/lab-10/lab/exercises/exercise-03/README.md#draft-exercise · earlier teaching W5 practise

### Item 17

[CMP:run-known-revision · Run a known revision](competencies/cmp/run-known-revision.md)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · introduce · unknown · unknown · PLAN-01/lecture · form unspecified
- CMP:run-known-revision · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · software-project · 2026 expectations · timing unknown · practise · apply · unknown · Verify a runnable foundation · Mocks allowed.
  Local smoke testing covers only the tested environment. · external/swp_26/Assignment_02.md#L155-L174 · uncertain teaching W1 introduce
- CMP:run-known-revision · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · quiz · QUIZ-02 check 1 · timing quiz-start · check · recognize · independent · Identify the requested revision in a checkout log · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution. · assessment/quizzes/quiz/QUIZ-02.ncl · check 1 · earlier teaching W1 introduce, W1 practise
- CMP:run-known-revision · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · quiz · QUIZ-02 check 2 · timing quiz-start · check · apply · independent · Select a checkout command for a supplied revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution. · assessment/quizzes/quiz/QUIZ-02.ncl · check 2 · earlier teaching W1 introduce, W1 practise
- CMP:run-known-revision · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · quiz · QUIZ-02 check 5 · timing quiz-start · check · apply · independent · Select evidence of a clean run at the requested revision · Printed alternatives and evidence under design/assessment/assessment.md#L166-L178.
  No live execution. · assessment/quizzes/quiz/QUIZ-02.ncl · check 5 · earlier teaching W1 introduce, W1 practise
- CMP:run-known-revision · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 5 · timing quiz-start · check · recognize · independent · Identify the requested revision in a checkout log · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 5 · earlier teaching W1 introduce, W1 practise

**Authored · used**

- CMP:run-known-revision · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Evidence check · exercise EX-03 · timing unknown · check · procedure · unknown · Repeat the smoke test · Show result and repeated steps.
  Revision identity is not sampled. · labs/lab-01/lab/exercises/exercise-03/exercise.ncl · Evidence check · later teaching W2 practise, W8 practise
- CMP:run-known-revision · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Start the local app · No startup invocation. · labs/lab-02/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W8 practise
- CMP:run-known-revision · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Run the original Python tests locally · Original fixture specified.
  Runner invocation absent. · labs/lab-08/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W2 practise
- CMP:run-known-revision · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · evidence-check · exercise EX-02 · timing unknown · check · procedure · independent · Verify startup and separate copies · Setup recipe available.
  No independent environment design. · labs/lab-10/lab/exercises/exercise-02/README.md#evidence-check · earlier teaching W2 practise, W8 practise

### Item 18

[CMP:trace-behavior · Trace system behavior](competencies/cmp/trace-behavior.md)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · introduce · unknown · unknown · PLAN-02/lecture · form unspecified
- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified
- [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · introduce · unknown · unknown · PLAN-06/lecture · form unspecified
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · introduce · unknown · unknown · PLAN-09/lecture · form unspecified
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · quiz · QUIZ-04 check 3 · timing quiz-start · check · apply · independent · Infer the responsible mount · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-04.ncl · check 3 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce · later teaching W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 1 · timing quiz-start · check · apply · independent · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 1 · earlier teaching W2 introduce · later teaching W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Week 5 boundary · timing week-end · check · changed-case · unknown · Distinguish missing authentication from denied ownership · Changed request and API contract.
  Hint level unspecified. · design/plans/plan/PLAN-05/plan.ncl · check · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce · later teaching W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 2 · timing quiz-start · check · apply · independent · Trace the session through the request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 2 · earlier teaching W2 introduce, W5 introduce · later teaching W6 introduce, W9 introduce, W9 practise · uncertain teaching W6 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 3 · timing quiz-start · check · apply · independent · Distinguish missing authentication from denied ownership · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 3 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce · later teaching W6 introduce, W9 introduce, W9 practise · uncertain teaching W6 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 5 · timing quiz-start · check · apply · independent · Trace a browser request to the service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 5 · earlier teaching W2 introduce, W5 introduce · later teaching W6 introduce, W9 introduce, W9 practise · uncertain teaching W6 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · software-project · 2026 assignments · timing unknown · practise · explain · unknown · Explain a multi-component request and its boundaries · SWP requires a sequence diagram.
  Week 6 traces supplied code only. · external/swp_26/Assignment_05.md#L189-L199 · earlier teaching W2 introduce, W5 introduce · later teaching W9 introduce, W9 practise · uncertain teaching W6 introduce
- CMP:trace-behavior · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 3 · timing quiz-start · check · apply · independent · Trace handler to service · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 3 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · later teaching W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 4 · timing quiz-start · check · apply · independent · Identify the incorrect decision in a breakpoint trace · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 4 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · later teaching W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · unknown · guided · ACT@PLAN-07//forecast-counts · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · later teaching W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-03//replay-demo · exercise EX-03 · check CHECK@LAB-07//EX-03//replay-demo · check · explain · guided · Separate extra input from wrong allocation · Replay does not sample debugger use. · labs/lab-07/lab/exercises/exercise-03/exercise.ncl · replay-demo · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · later teaching W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 3 · timing quiz-start · check · explain · independent · Explain a correct total with a wrong split · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 3 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · later teaching W9 introduce, W9 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Week 9 boundary · timing week-end · check · apply · unknown · Match fresh request events · Staff instrumentation and seeded activity. · design/plans/plan/PLAN-09/plan.ncl · check · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise, W9 introduce · uncertain teaching W9 practise
- CMP:trace-behavior · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · First request comparison · exercise EX-02 · timing unknown · practise · apply · independent · Choose the next observation for a timeout · Proposal supplies only symptom and question.
  Draft gives the ID strategy. · design/plans/observability.md#L104-L109 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise · uncertain teaching W9 introduce
- CMP:trace-behavior · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 1 · timing quiz-start · check · apply · independent · Trace related events across services · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 1 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **ok** · earlier / sufficient · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **ok** · earlier / sufficient · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · apply · independent · Predict conflicting observations and identify disconfirming evidence · Access to diffs allowed. · design/assessment/exam.md#L27-L31 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **ok** · earlier / sufficient · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 2–4 min · interpret · timing week-end · check · changed-case · independent · Explain how the observed result affects the diagnosis · Compare the observation with the predictions even if it agrees with the report. · design/assessment/grading.md#L62-L66 · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W2 introduce, W5 introduce, W6 introduce, W6 practise, W9 introduce, W9 practise

**Authored · used**

- CMP:trace-behavior · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Evidence check · exercise EX-02 · timing unknown · check · apply · unknown · Show the change responsible for the destination · Cite a working revision and the change. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Evidence check · later teaching W5 practise, W6 practise, W8 practise
- CMP:trace-behavior · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · guided · Trace the session through the request · Inspect page, request, session presence and status. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Draft exercise · later teaching W6 practise, W8 practise
- CMP:trace-behavior · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Compare the local branch with the staging event · Equivalent switch in separate environments. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W5 practise · later teaching W8 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · unknown / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · check · explain · guided · Explain 3/0, 2/0 and 1/1 · Only the final result is the working API response. · labs/lab-07/lab/exercises/exercise-03/README.md#evidence-check · proficiency unresolved · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W5 practise, W6 practise · later teaching W8 practise
- CMP:trace-behavior · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Match the failed journey to staging logs · Replay through closure.
  Correlation fields unspecified. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Draft exercise · earlier teaching W5 practise, W6 practise
- CMP:trace-behavior · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-02 · timing unknown · check · apply · unknown · Show events for both attempts · Same closed poll, successful request and timeout. · labs/lab-09/lab/exercises/exercise-02/exercise.ncl · Evidence check · earlier teaching W5 practise, W6 practise, W8 practise
- CMP:trace-behavior · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · draft-exercise · exercise EX-03 · timing unknown · check · apply · independent · Match observations for the same input · Request lookup guided.
  Student interprets the evidence. · labs/lab-10/lab/exercises/exercise-03/README.md#draft-exercise · earlier teaching W5 practise, W6 practise, W8 practise
- CMP:diagnose-discrepancy → CMP:trace-behavior · **unknown** · unknown / sufficient · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · submission · exercise EX-03 · timing unknown · check · explain · independent · Distinguish competing explanations · Record revision, inputs and observations. · labs/lab-10/lab/exercises/exercise-03/README.md#submission · → CMP:trace-behavior · apply · The course diagnosis criterion requires matching observations across a boundary for the same input to discriminate between explanations. · design/competencies/cmp/diagnose-discrepancy.md#L12-L18 · earlier teaching W5 practise, W6 practise, W8 practise

### Item 19

[CMP:verify-access-rule · Verify an access rule](competencies/cmp/verify-access-rule.md)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified
- CMP:verify-access-rule · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 1 · timing quiz-start · check · apply · independent · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 1 · earlier teaching W5 introduce
- CMP:verify-access-rule · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 4 · timing quiz-start · check · apply · independent · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 4 · earlier teaching W5 introduce
- CMP:verify-access-rule · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 5 · timing quiz-start · check · apply · independent · Apply an ownership rule · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 5 · earlier teaching W5 introduce

**Authored · used**

- CMP:verify-access-rule · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · guided · Compare teachers on the same open poll · Non-owner first.
  Check state before owner closure. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise
- CMP:verify-access-rule · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-04 · timing unknown · check · apply · unknown · Compare responses and resulting states · Both actors specified.
  No independent case selection shown. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Evidence check · uncertain teaching W5 practise

### Item 20

[CMP:verify-deployment · Verify a deployed revision](competencies/cmp/verify-deployment.md)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · introduce · unknown · unknown · PLAN-02/lecture · form unspecified
- CMP:verify-deployment · **unknown** · earlier / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Week 2 boundary · timing week-end · check · apply · unknown · Compare staging with main and replay both links · Show merged change and explain stale page.
  Workflow supplied. · design/plans/plan/PLAN-02/plan.ncl · check, limit · earlier teaching W2 introduce · later teaching W4 practise, W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 3 · timing quiz-start · check · apply · independent · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 3 · earlier teaching W2 introduce · later teaching W4 practise, W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 4 · timing quiz-start · check · apply · independent · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 4 · earlier teaching W2 introduce · later teaching W4 practise, W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · EX@LAB-03//EX-04 · exercise EX-04 · timing entry · assume · unknown · unknown · EX@LAB-03//EX-04 · earlier teaching W2 introduce · later teaching W4 practise, W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//deploy-patch · assume · apply · unknown · Staging procedure provided. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations deploy-patch · Verify the serving revision before attributing persistence to the patch. · proficiency unresolved · earlier teaching W2 introduce · later teaching W4 practise, W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · EX@LAB-04//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-04//EX-03 · earlier teaching W2 introduce · later teaching W5 practise · uncertain teaching W4 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · proficiency unresolved · earlier teaching W2 introduce · later teaching W5 practise · uncertain teaching W4 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · software-project · Sprint release · timing unknown · practise · apply · unknown · Make the released increment accessible to the customer and TA · Agreed access method allowed.
  One laptop check cannot establish continued availability. · external/swp_26/Assignment_04.md#L233-L244 · earlier teaching W2 introduce · later teaching W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 3 · timing quiz-start · check · apply · independent · Match a staging response to its build · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 3 · earlier teaching W2 introduce, W4 practise · uncertain teaching W5 practise
- CMP:verify-deployment · **unknown** · earlier / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · software-project · 2026 customer access · timing unknown · practise · apply · unknown · Provide customer and TA access to the increment · No owner-only poll rule specified. · external/swp_26/Assignment_05.md#L279 · earlier teaching W2 introduce, W4 practise

**Authored · used**

- CMP:verify-deployment · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · unknown · Compare staging with main and replay both links · Prepared mismatch.
  No deployment steps in draft. · labs/lab-02/lab/exercises/exercise-04/exercise.ncl · Draft exercise

### Item 21

[CONCEPT@TOPIC:access//authorization · Authorization](../wiki/access.md#authorization)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18 · uncertain teaching W5 introduce
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 1 · timing quiz-start · check · apply · independent · Apply ownership to a request · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 1 · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18 · earlier teaching W5 introduce
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · quiz · QUIZ-06 check 4 · timing quiz-start · check · apply · independent · Select a case exposing excessive access · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-06.ncl · check 4 · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18 · earlier teaching W5 introduce
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 5 · timing quiz-start · check · apply · independent · Apply an ownership rule · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 5 · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18 · earlier teaching W5 introduce

**Authored · used**

- CONCEPT@TOPIC:access//authorization · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · apply · unknown · Recognize the owner should be allowed to close · Fresh open poll and faulty revision. · labs/lab-05/lab/exercises/exercise-03/exercise.ncl · Draft exercise
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · guided · Compare teachers on the same open poll · Non-owner first.
  Check state before owner closure. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18
- CMP:verify-access-rule → CONCEPT@TOPIC:access//authorization · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-04 · timing unknown · check · apply · unknown · Compare responses and resulting states · Both actors specified.
  No independent case selection shown. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Evidence check · → CONCEPT@TOPIC:access//authorization · apply · Choosing permitted and restricted controls requires applying the action and resource rule to each actor. · design/competencies/cmp/verify-access-rule.md#L12-L18
- CONCEPT@TOPIC:access//authorization · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//close-and-switch-user · assume · procedure · unknown · Mira closes the poll.
  Switch back to Ana. · labs/lab-07/lab/exercises/exercise-02/README.md#try-the-trace-yourself · Use the owner account to close before viewing totals.

### Item 22

[CONCEPT@TOPIC:containers/storage//bind-mount · Bind mount](../wiki/containers/storage.md#bind-mount)

**Planned · unused**

**Authored · unused**

### Item 23

[CONCEPT@TOPIC:containers/storage//container-writable-layer · Container writable layer](../wiki/containers/storage.md#container-writable-layer)

**Planned · used**

- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified
- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · unknown · unknown · Leave the layer and volume labels visible.
  Separate container identity from process uptime. · ACT@PLAN-03//layers · knowledge explain · form unspecified
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer → CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · later teaching W3 practise · uncertain teaching W3 introduce
- CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · assume · unknown · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · ACT@PLAN-03//predict-storage · knowledge apply · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 introduce
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer → CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · practise · unknown · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · ACT@PLAN-03//predict-storage · knowledge apply, explain · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 introduce
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer → CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · knowledge apply · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · earlier teaching W3 introduce · later teaching W3 practise
- CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · knowledge apply · earlier teaching W3 introduce · later teaching W3 practise
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer → CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · → CONCEPT@TOPIC:containers/storage//container-writable-layer · explain · The restart guarantee concerns writes in the retained container layer. · wiki/containers/storage.md#restart-preserves-writable-layer · earlier teaching W3 introduce, W3 practise · later teaching W3 practise
- CONCEPT@TOPIC:containers/storage//container-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 introduce, W3 practise

**Authored · unused**

### Item 24

[CONCEPT@TOPIC:containers/storage//named-volume · Named volume](../wiki/containers/storage.md#named-volume)

**Planned · used**

- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified
- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · introduce · unknown · unknown · Leave the layer and volume labels visible.
  Separate container identity from process uptime. · ACT@PLAN-03//layers · knowledge explain · form unspecified
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · assume · unknown · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · ACT@PLAN-03//predict-storage · knowledge apply · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 introduce
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · assume · unknown · guided · Ask what evidence would distinguish a disconnected volume from deletion. · ACT@PLAN-03//predict-source · knowledge recognize · changed case · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 introduce
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · EX@LAB-03//EX-04 · exercise EX-04 · timing entry · assume · unknown · unknown · EX@LAB-03//EX-04 · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 practise
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · knowledge apply · earlier teaching W3 introduce · uncertain teaching W3 practise
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · knowledge recognize · earlier teaching W3 introduce · later teaching W3 practise · uncertain teaching W3 practise
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · assume · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · knowledge recognize · changed case · earlier teaching W3 introduce, W3 practise · later teaching W3 practise · uncertain teaching W3 practise
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//explain-retained-state · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · knowledge explain · earlier teaching W3 introduce, W3 practise · uncertain teaching W3 practise
- CONCEPT@TOPIC:containers/storage//named-volume · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-04//mount-demo · check CHECK@LAB-03//EX-04//mount-demo · check · unknown · guided · Supply the inspection command and record the prediction before hints. · CHECK@LAB-03//EX-04//mount-demo · knowledge explain · changed case · earlier teaching W3 introduce, W3 practise · uncertain teaching W3 practise

**Authored · unused**

### Item 25

[CONCEPT@TOPIC:database//composite-key · Composite key](../wiki/database.md#composite-key)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//keys · activity keys · introduce · unknown · unknown · ACT@PLAN-07//keys · form unspecified
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//keys · activity keys · operation OP@PLAN-07//ACT:keys//match-voter-account · introduce · unknown · unknown · Use polls 41 and 42 throughout the lecture.
  Ask students to explain how the same rule applies to the lab polls.
  Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment. · ACT@PLAN-07//keys · knowledge explain · form unspecified
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//identify · activity identify · practise · unknown · guided · ACT@PLAN-07//identify · earlier teaching W7 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//identify · activity identify · operation OP@PLAN-07//ACT:identify//mark-affected-row · practise · unknown · guided · Show two accounts with the same display name.
  Ask for a reason before revealing the key. · ACT@PLAN-07//identify · knowledge apply, explain · earlier teaching W7 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · assume · unknown · unknown · Leave a copy of this lookup available for the lab.
  Show how to refresh after a committed change. · ACT@PLAN-07//lookup · knowledge apply · earlier teaching W7 introduce, W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-02 · exercise EX-02 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-02 · earlier teaching W7 introduce, W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-03 · earlier teaching W7 introduce, W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · assume · unknown · independent · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row. · ACT@LAB-07//EX-02//inspect · knowledge apply · changed case · earlier teaching W7 introduce, W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · assume · unknown · guided · ACT@LAB-07//EX-02//join · earlier teaching W7 introduce, W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · assume · unknown · guided · ACT@LAB-07//EX-03//compare · earlier teaching W7 introduce, W7 practise

**Authored · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · identify · activity identify · operation OP@PLAN-07//ACT:identify//mark-affected-row · introduce · explain · guided · Explain why both IDs matter · Same activity as the initial prediction.
  No earlier credit within the operation. · lectures/lecture-07/lecture.ncl · key
- CONCEPT@TOPIC:database//composite-key · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · identify · activity identify · operation OP@PLAN-07//ACT:identify//mark-affected-row · practise · apply · guided · Select the changed row · Poll and account IDs distinguish repeated names. · lectures/lecture-07/lecture.ncl · mark · later teaching W7 practise
- CONCEPT@TOPIC:database//composite-key · **ok** · earlier / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · assume · apply · independent · Ben’s lookup supplied.
  Student chooses the changed filter. · labs/lab-07/backend/infrastructure/postgres.py#L64-L73 · The pair identifies the row updated on conflict. · earlier teaching W7 practise, W7 introduce · later teaching W7 practise
- CONCEPT@TOPIC:database//composite-key · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · apply · guided · Compare both polls and voters · Supplied join available on request. · labs/lab-07/lab/hints.md#compare-rows · earlier teaching W7 practise, W7 introduce

### Item 26

[CONCEPT@TOPIC:database//current-state-and-event-history · Current state and event history](../wiki/database.md#current-state-and-event-history)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · introduce · unknown · unknown · ACT@PLAN-07//group · form unspecified
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · practise · apply · unknown · Predict the current choice · Two voters and one switch supplied. · design/curriculum/weeks.md#L25-L34 · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · later teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · demonstrate · apply · guided · Predict the current choice · Step through replacement after prediction. · design/curriculum/weeks.md#L25-L34 · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · later teaching W7 practise, W7 introduce
- CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · practise · unknown · guided · ACT@PLAN-07//history · later teaching W7 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · practise · unknown · guided · ACT@PLAN-07//history · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · later teaching W7 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · unknown · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · ACT@PLAN-07//history · knowledge apply · later teaching W7 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · unknown · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · ACT@PLAN-07//history · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · later teaching W7 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-03 · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · earlier teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practise · unknown · independent · Attempt individually.
  Record progress at ten minutes or the first hint. · ACT@LAB-07//EX-02//inspect · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · earlier teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-02//filter-demo · check CHECK@LAB-07//EX-02//filter-demo · check · unknown · guided · Record any supplied lookup and ask how the changed row accounts for the refreshed counts. · CHECK@LAB-07//EX-02//filter-demo · knowledge explain · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · earlier teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · assume · unknown · independent · Collect the competing predictions before the replay. · ACT@LAB-07//EX-03//predict · knowledge apply · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · earlier teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · api-count · check api-count · check · apply · unknown · Count both switch directions and combined case · Independent fixture resets.
  Cannot identify the changed row. · design/assessment/assessment.md#L602-L624 · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · uncertain teaching W7 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update · earlier teaching W7 practise, W7 introduce

**Authored · used**

- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Predict the current choice · Switch specified. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Predict the current choice · Same switch pattern as Week 1. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Draft exercise · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · introduce · explain · guided · Separate accepted updates from current rows · Compare histories with and without reliable ordering. · lectures/lecture-07/lecture.ncl · latest, order · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · assume · apply · independent · Two polls, one switch.
  Record help after the first attempt. · labs/lab-07/lab/exercises/exercise-02/README.md#starting-case · Replace Ana’s choice only in poll 17. · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update
- CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · assume · apply · independent · Ben provides a comparison. · labs/lab-07/lab/exercises/exercise-03/README.md#make-competing-predictions · Predict different stored rows for a lost update and an allocation error.
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · apply · unknown · Derive both expected allocations · Two voters and both switch directions specified. · labs/lab-08/lab/exercises/exercise-04/exercise.ncl · Draft exercise · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update
- PRIN@TOPIC:database//latest-accepted-update → CONCEPT@TOPIC:database//current-state-and-event-history · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Results requirement · exercise EX-03 · timing unknown · assume · apply · independent · Predict both counts after closure · Only current votes in the selected poll count.
  Include zeros. · labs/lab-10/docs/functional-requirements/fr/FR-005.md#behavior · → CONCEPT@TOPIC:database//current-state-and-event-history · explain · Selecting the last accepted update per key requires distinguishing the current value from the sequence of updates. · wiki/database.md#latest-accepted-update

### Item 27

[CONCEPT@TOPIC:networking//loopback-address · Loopback address](../wiki/networking.md#loopback-address)

**Planned · used**

- [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · PLAN-04/lecture · introduce · unknown · unknown · PLAN-04/lecture · form unspecified
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · PLAN-04/lecture · introduce · unknown · unknown · PLAN-04/lecture · form unspecified · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · later teaching W4 practise · uncertain teaching W4 introduce
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · Destination prediction · practise · apply · unknown · Predict accepted destinations · Order relative to the summary introduction is unknown. · lectures/lecture-04/session.ncl · focus · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · later teaching W4 practise · uncertain teaching W4 introduce
- CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · EX@LAB-04//EX-02 · exercise EX-02 · timing entry · assume · unknown · unknown · EX@LAB-04//EX-02 · earlier teaching W4 introduce · later teaching W4 practise
- CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · unknown · guided · Supply the host-labelled curl command and expected poll ID. · ACT@LAB-04//EX-02//probe · earlier teaching W4 introduce
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge apply · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce, W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · assume · apply · guided · Direct requests with method, path and port fixed. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.operations predict-and-try-assigned-ip · Predict access to the assigned IP from both clients. · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce, W4 practise
- CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · assume · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge apply · earlier teaching W4 introduce, W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge explain · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce, W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise
- CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · assume · apply · guided · Repeat the same three requests individually. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · Draft exercise · Keep VM loopback distinct from the assigned IP on both clients. · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//recheck-publication · assume · apply · guided · Refresh the viewer through SSH. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · retest.operations recheck-publication · Check the viewer binding separately because tunnel access does not establish direct exposure. · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise
- CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · knowledge recognize · changed case · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//loopback-address · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · knowledge explain, apply · changed case · → CONCEPT@TOPIC:networking//loopback-address · explain · Whether the destination is local depends on where the client runs. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise

**Authored · unused**

### Item 28

[CONCEPT@TOPIC:networking//published-port · Published port](../wiki/networking.md#published-port)

**Planned · used**

- [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · PLAN-04/lecture · introduce · unknown · unknown · PLAN-04/lecture · form unspecified
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · PLAN-04/lecture · introduce · unknown · unknown · PLAN-04/lecture · form unspecified · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · later teaching W4 practise · uncertain teaching W4 introduce
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · Destination prediction · practise · apply · unknown · Predict accepted destinations · Order relative to the summary introduction is unknown. · lectures/lecture-04/session.ncl · focus · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · later teaching W4 practise · uncertain teaching W4 introduce
- CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · EX@LAB-04//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-04//EX-03 · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge apply · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · later teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · assume · apply · guided · Direct requests with method, path and port fixed. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.operations predict-and-try-assigned-ip · Predict access to the assigned IP from both clients. · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · later teaching W4 practise
- CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · assume · apply · unknown · Inspection assumed.
  The diagram is supplied. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · capabilities.binding · Read the running host binding on port 8080. · earlier teaching W4 introduce · later teaching W4 practise
- CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge explain · earlier teaching W4 introduce
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge explain · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce
- CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · assume · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · knowledge recognize · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//recheck-publication · assume · apply · guided · Refresh the viewer through SSH. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · retest.operations recheck-publication · Check the viewer binding separately because tunnel access does not establish direct exposure. · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise
- CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · knowledge explain · changed case · earlier teaching W4 introduce · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication → CONCEPT@TOPIC:networking//published-port · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · knowledge explain, apply · changed case · → CONCEPT@TOPIC:networking//published-port · explain · The host address of the publication determines which direct requests can use it. · wiki/networking.md#loopback-only-publication · earlier teaching W4 introduce · uncertain teaching W4 practise

**Authored · unused**

### Item 29

[CONCEPT@TOPIC:testing//measurement-boundary · Measurement boundary](../wiki/testing.md#measurement-boundary)

**Planned · introduced only**

- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · introduce · unknown · unknown · PLAN-09/lecture · form unspecified

**Authored · used**

- CONCEPT@TOPIC:testing//measurement-boundary · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · unknown · Identify the start and end of timing · Client report referenced. · labs/lab-09/lab/exercises/exercise-04/exercise.ncl · Draft exercise

### Item 30

[CONCEPT@TOPIC:testing//test-oracle · Test oracle](../wiki/testing.md#test-oracle)

**Planned · used**

- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · check · apply · unknown · Choose a distinguishing assertion · Compare the two proposed tallies. · design/curriculum/weeks.md#L25-L34 · later teaching W7 practise, W8 introduce
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · assume · apply · guided · Host-labelled command and known poll ID. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · capabilities.response · Check the poll ID because a default proxy response can also succeed. · later teaching W7 practise, W8 introduce
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · unknown · guided · ACT@PLAN-07//forecast-counts · later teaching W7 practise, W8 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · unknown · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · ACT@PLAN-07//forecast-counts · knowledge apply · later teaching W7 practise, W8 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · unknown · independent · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · ACT@PLAN-07//forecast-counts · knowledge apply · changed case · earlier teaching W7 practise · later teaching W7 practise, W8 introduce · uncertain teaching W7 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · unknown · guided · Record whether the two-B example supplied the decision. · ACT@LAB-07//EX-04//choose · knowledge apply · earlier teaching W7 practise · later teaching W8 introduce
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · assume · unknown · guided · Ask for a verdict against the rule for each candidate. · ACT@LAB-07//EX-04//judge · knowledge apply · earlier teaching W7 practise · later teaching W8 introduce
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-04//repeat-demo · check CHECK@LAB-07//EX-04//repeat-demo · check · unknown · guided · The visible example can supply the input. · CHECK@LAB-07//EX-04//repeat-demo · knowledge apply · earlier teaching W7 practise · later teaching W8 introduce
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-04//claim · check CHECK@LAB-07//EX-04//claim · check · unknown · unknown · CHECK@LAB-07//EX-04//claim · knowledge explain · earlier teaching W7 practise · later teaching W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-04//repeat-demo · exercise EX-04 · check CHECK@LAB-07//EX-04//repeat-demo · check · apply · guided · Show a wrong split passing the total · Example visible. · labs/lab-07/lab/exercises/exercise-04/exercise.ncl · repeat-demo · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · later teaching W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · Proposed paper claim · check quiz · timing unknown · check · changed-case · independent · Judge a different claim · Paper inputs supplied.
  Separate from QUIZ-07. · design/plans/plan/PLAN-07/plan.ncl · checks.quiz · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · later teaching W8 introduce · uncertain teaching W7 practise
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 4 · timing quiz-start · check · apply · independent · Select an input distinguishing two counting rules · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 4 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · later teaching W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · uncertain teaching W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Proposed prediction · timing unknown · practise · apply · independent · Predict a separating input · Proposed comparison before running patches.
  Draft exercise already names both directions. · design/plans/testing.md#L36-L43 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · uncertain teaching W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · earlier / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 2 · timing quiz-start · check · apply · independent · Identify a violation missed by passing tests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 2 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise, W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise, W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · apply · independent · Expose an accepted violation and adapt the check · Run the revision against both results.
  An incomplete check is promised. · design/assessment/exam.md#L32-L37 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise, W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 2–4 min · select · timing week-end · check · changed-case · independent · Choose evidence that tests the predictions · Any suitable method.
  A supplied evidence source leaves independent selection untested. · design/assessment/grading.md#L59-L66 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise, W8 introduce
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · earlier / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 4–5 min · next check · timing week-end · check · changed-case · independent · Choose a further check and explain the implications of alternative outcomes · Explain possible results.
  A second execution is not prescribed. · design/assessment/exam.md#L71-L72 · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise, W8 introduce

**Authored · used**

- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-04 · timing unknown · check · apply · unknown · Verify rejection and unchanged vote · Compare both responses and stored choices from the same closed state. · labs/lab-06/lab/exercises/exercise-04/exercise.ncl · Evidence check · later teaching W7 practise, W8 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · apply · guided · Compare totals and per-choice counts · A missing SQL group maps to an API zero. · lectures/lecture-07/lecture.ncl#L340-L383 · later teaching W8 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · assume · apply · guided · Two B votes visible in the example. · labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check · Choose a pair where totals agree but allocations differ. · earlier teaching W7 practise · later teaching W8 practise
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · changed-case · guided · Predict both outputs on a changed input · Partner changes the case.
  Record help. · labs/lab-07/lab/exercises/exercise-04/README.md#evidence-check · proficiency unresolved · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · later teaching W8 practise
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / sufficient · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · guided · Compare a total-only assertion with the required split · Draft supplies 2/0 and 1/1. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · uncertain teaching W8 practise
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / sufficient · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-02 · timing unknown · check · explain · unknown · Bound the passing claim and give an untested case · No additional example specified. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Evidence check · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · uncertain teaching W8 practise
- CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · guided · Check both choices after the switch · Target observations specified.
  Python expression left to student. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Draft exercise · earlier teaching W7 practise
- CMP:evaluate-check → CONCEPT@TOPIC:testing//test-oracle · **unknown** · unknown / sufficient · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Show the missed difference · Present failing assertion and matching request. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Evidence check · → CONCEPT@TOPIC:testing//test-oracle · apply · To identify a violation that escapes a check, determine which observed values decide whether it passes. · design/competencies/cmp/evaluate-check.md#L12-L20 · earlier teaching W7 practise · uncertain teaching W8 practise

### Item 31

[LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · Diagnose the cause of a discrepancy (challenge-explanation/basic)](competencies/cmp/diagnose-discrepancy.md)

**Planned · used**

- LVL@CMP:diagnose-discrepancy//challenge-explanation/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · practise · unknown · guided · ACT@LAB-07//EX-03//explain

**Authored · unused**

### Item 32

[LVL@CMP:diagnose-discrepancy//compare-causes/basic · Diagnose the cause of a discrepancy (compare-causes/basic)](competencies/cmp/diagnose-discrepancy.md)

**Planned · used**

- LVL@CMP:diagnose-discrepancy//compare-causes/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · practise · unknown · independent · Collect the competing predictions before the replay. · ACT@LAB-07//EX-03//predict

**Authored · unused**

### Item 33

[LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · Diagnose the cause of a discrepancy (explain-mechanism/basic)](competencies/cmp/diagnose-discrepancy.md)

**Planned · used**

- LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · later teaching W7 practise
- LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-04//mount-demo · check CHECK@LAB-03//EX-04//mount-demo · check · unknown · guided · Supply the inspection command and record the prediction before hints. · CHECK@LAB-03//EX-04//mount-demo · changed case · later teaching W7 practise · uncertain teaching W3 practise
- LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//trace-divergence · practise · unknown · guided · ACT@PLAN-07//forecast-counts · earlier teaching W3 practise · later teaching W7 practise
- LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · unknown · guided · ACT@LAB-07//EX-03//explain · earlier teaching W3 practise, W7 practise
- LVL@CMP:diagnose-discrepancy//explain-mechanism/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-03//replay-demo · check CHECK@LAB-07//EX-03//replay-demo · check · unknown · guided · CHECK@LAB-07//EX-03//replay-demo · earlier teaching W3 practise, W7 practise

**Authored · unused**

### Item 34

[LVL@CMP:evaluate-check//find-escape/basic · Judge whether a check can detect a violation (find-escape/basic)](competencies/cmp/evaluate-check.md)

**Planned · used**

- LVL@CMP:evaluate-check//find-escape/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//judge-unseen-case · practise · unknown · independent · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · ACT@PLAN-07//forecast-counts · changed case
- LVL@CMP:evaluate-check//find-escape/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-04//repeat-demo · check CHECK@LAB-07//EX-04//repeat-demo · check · unknown · guided · The visible example can supply the input. · CHECK@LAB-07//EX-04//repeat-demo · earlier teaching W7 practise
- LVL@CMP:evaluate-check//find-escape/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-04//claim · check CHECK@LAB-07//EX-04//claim · check · unknown · unknown · CHECK@LAB-07//EX-04//claim · earlier teaching W7 practise

**Authored · unused**

### Item 35

[LVL@CMP:evaluate-check//strengthen-check/basic · Judge whether a check can detect a violation (strengthen-check/basic)](competencies/cmp/evaluate-check.md)

**Planned · used**

- LVL@CMP:evaluate-check//strengthen-check/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · unknown · guided · ACT@LAB-07//EX-04//vary

**Authored · unused**

### Item 36

[LVL@CMP:evaluate-repairs//compare-runs/basic · Evaluate competing repairs (compare-runs/basic)](competencies/cmp/evaluate-repairs.md)

**Planned · used**

- LVL@CMP:evaluate-repairs//compare-runs/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · unknown · guided · Ask for a verdict against the rule for each candidate. · ACT@LAB-07//EX-04//judge

**Authored · unused**

### Item 37

[LVL@CMP:evaluate-repairs//judge-criteria/basic · Evaluate competing repairs (judge-criteria/basic)](competencies/cmp/evaluate-repairs.md)

**Planned · used**

- LVL@CMP:evaluate-repairs//judge-criteria/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · unknown · guided · ACT@LAB-07//EX-04//judge

**Authored · unused**

### Item 38

[LVL@CMP:evaluate-repairs//predict-patches/basic · Evaluate competing repairs (predict-patches/basic)](competencies/cmp/evaluate-repairs.md)

**Planned · used**

- LVL@CMP:evaluate-repairs//predict-patches/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · practise · unknown · guided · Record whether the two-B example supplied the decision. · ACT@LAB-07//EX-04//choose

**Authored · unused**

### Item 39

[LVL@CMP:inspect-stored-state//compare-rows/basic · Inspect stored state for a specific case (compare-rows/basic)](competencies/cmp/inspect-stored-state.md)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · introduce · unknown · unknown · ACT@PLAN-07//lookup · form unspecified
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · later teaching W3 practise, W7 introduce, W7 practise · uncertain teaching W3 practise
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 practise · later teaching W7 introduce, W7 practise · uncertain teaching W3 practise
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · changed case · later teaching W3 practise, W7 introduce, W7 practise · uncertain teaching W3 practise
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · unknown · guided · ACT@LAB-03//EX-04//repair · earlier teaching W3 practise · later teaching W7 introduce, W7 practise · uncertain teaching W3 practise
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · unknown · guided · ACT@LAB-07//EX-02//join · earlier teaching W3 practise, W7 introduce
- LVL@CMP:inspect-stored-state//compare-rows/basic · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-02//filter-demo · check CHECK@LAB-07//EX-02//filter-demo · check · unknown · guided · Record any supplied lookup and ask how the changed row accounts for the refreshed counts. · CHECK@LAB-07//EX-02//filter-demo · earlier teaching W3 practise, W7 introduce, W7 practise

**Authored · unused**

### Item 40

[LVL@CMP:inspect-stored-state//compare-rows/intermediate · Inspect stored state for a specific case (compare-rows/intermediate)](competencies/cmp/inspect-stored-state.md)

**Planned · used**

- LVL@CMP:inspect-stored-state//compare-rows/intermediate · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · unknown · independent · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row. · ACT@LAB-07//EX-02//inspect · changed case · later teaching W7 practise
- LVL@CMP:inspect-stored-state//compare-rows/intermediate · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · unknown · independent · ACT@LAB-07//EX-02//inspect · earlier teaching W7 practise

**Authored · unused**

### Item 41

[LVL@CMP:inspect-stored-state//select-record/basic · Inspect stored state for a specific case (select-record/basic)](competencies/cmp/inspect-stored-state.md)

**Planned · introduced only**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · introduce · unknown · unknown · Leave a copy of this lookup available for the lab.
  Show how to refresh after a committed change. · ACT@PLAN-07//lookup · form unspecified

**Authored · unused**

### Item 42

[LVL@CMP:judge-compliance//judge-observations/basic · Judge compliance with supplied quality criteria (judge-observations/basic)](competencies/cmp/judge-compliance.md)

**Planned · used**

- LVL@CMP:judge-compliance//judge-observations/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · unknown · guided · ACT@LAB-07//EX-04//judge

**Authored · unused**

### Item 43

[LVL@CMP:localize-reachability-failure//bound-failure/basic · Localize a service reachability failure (bound-failure/basic)](competencies/cmp/localize-reachability-failure.md)

**Planned · used**

- LVL@CMP:localize-reachability-failure//bound-failure/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe

**Authored · unused**

### Item 44

[LVL@CMP:localize-reachability-failure//compare-probes/basic · Localize a service reachability failure (compare-probes/basic)](competencies/cmp/localize-reachability-failure.md)

**Planned · used**

- LVL@CMP:localize-reachability-failure//compare-probes/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · uncertain teaching W4 practise
- LVL@CMP:localize-reachability-failure//compare-probes/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · uncertain teaching W4 practise
- LVL@CMP:localize-reachability-failure//compare-probes/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · changed case · earlier teaching W4 practise · uncertain teaching W4 practise

**Authored · unused**

### Item 45

[LVL@CMP:locate-code//find-handler/basic · Locate code by responsibility (find-handler/basic)](competencies/cmp/locate-code.md)

**Planned · used**

- LVL@CMP:locate-code//find-handler/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · unknown · guided · ACT@LAB-07//EX-02//join

**Authored · unused**

### Item 46

[LVL@CMP:locate-code//follow-calls/basic · Locate code by responsibility (follow-calls/basic)](competencies/cmp/locate-code.md)

**Planned · used**

- LVL@CMP:locate-code//follow-calls/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · practise · unknown · guided · ACT@LAB-07//EX-02//page

**Authored · unused**

### Item 47

[LVL@CMP:reconcile-metric//match-population/basic · Reconcile a metric with its source records (match-population/basic)](competencies/cmp/reconcile-metric.md)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · introduce · unknown · unknown · ACT@PLAN-07//group · form unspecified
- LVL@CMP:reconcile-metric//match-population/basic · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · unknown · guided · ACT@LAB-07//EX-03//compare · earlier teaching W7 introduce
- LVL@CMP:reconcile-metric//match-population/basic · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-03//replay-demo · check CHECK@LAB-07//EX-03//replay-demo · check · unknown · guided · CHECK@LAB-07//EX-03//replay-demo · earlier teaching W7 introduce, W7 practise

**Authored · unused**

### Item 48

[LVL@CMP:reconcile-metric//recompute-metric/basic · Reconcile a metric with its source records (recompute-metric/basic)](competencies/cmp/reconcile-metric.md)

**Planned · used**

- LVL@CMP:reconcile-metric//recompute-metric/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · practise · unknown · guided · ACT@LAB-07//EX-02//page · uncertain teaching W7 practise
- LVL@CMP:reconcile-metric//recompute-metric/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//predict-faulty-counts · practise · unknown · guided · ACT@LAB-07//EX-03//compare · later teaching W7 practise · uncertain teaching W7 practise
- LVL@CMP:reconcile-metric//recompute-metric/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-tallies-with-rows · practise · unknown · guided · ACT@LAB-07//EX-03//explain · earlier teaching W7 practise · uncertain teaching W7 practise

**Authored · unused**

### Item 49

[LVL@CMP:recover-service//capture-baseline/basic · Recover one service without losing state (capture-baseline/basic)](competencies/cmp/recover-service.md)

**Planned · used**

- LVL@CMP:recover-service//capture-baseline/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · unknown · guided · ACT@LAB-03//EX-01//baseline · uncertain teaching W3 practise
- LVL@CMP:recover-service//capture-baseline/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//record-baseline · practise · unknown · guided · ACT@LAB-03//EX-02//recover · uncertain teaching W3 practise

**Authored · unused**

### Item 50

[LVL@CMP:recover-service//isolate-restart/basic · Recover one service without losing state (isolate-restart/basic)](competencies/cmp/recover-service.md)

**Planned · used**

- LVL@CMP:recover-service//isolate-restart/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · unknown · guided · ACT@LAB-03//EX-02//recover

**Authored · unused**

### Item 51

[LVL@CMP:recover-service//verify-recovery/basic · Recover one service without losing state (verify-recovery/basic)](competencies/cmp/recover-service.md)

**Planned · used**

- LVL@CMP:recover-service//verify-recovery/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · unknown · guided · ACT@LAB-03//EX-02//recover
- LVL@CMP:recover-service//verify-recovery/basic · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-02//recovery-demo · check CHECK@LAB-03//EX-02//recovery-demo · check · unknown · guided · CHECK@LAB-03//EX-02//recovery-demo · earlier teaching W3 practise

**Authored · unused**

### Item 52

[LVL@CMP:run-known-revision//start-and-check/basic · Run a known revision (start-and-check/basic)](competencies/cmp/run-known-revision.md)

**Planned · used**

- LVL@CMP:run-known-revision//start-and-check/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · practise · unknown · guided · ACT@LAB-07//EX-01//start · later teaching W7 practise
- LVL@CMP:run-known-revision//start-and-check/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · unknown · guided · ACT@LAB-07//EX-01//start · earlier teaching W7 practise

**Authored · unused**

### Item 53

[LVL@CMP:trace-behavior//compare-trace/basic · Trace system behavior (compare-trace/basic)](competencies/cmp/trace-behavior.md)

**Planned · used**

- LVL@CMP:trace-behavior//compare-trace/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · later teaching W7 practise
- LVL@CMP:trace-behavior//compare-trace/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · unknown · guided · ACT@LAB-07//EX-03//compare · earlier teaching W4 practise

**Authored · unused**

### Item 54

[LVL@CMP:trace-behavior//match-events/basic · Trace system behavior (match-events/basic)](competencies/cmp/trace-behavior.md)

**Planned · used**

- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · unknown · guided · ACT@LAB-04//EX-02//probe · later teaching W7 practise · uncertain teaching W4 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · unknown · guided · ACT@LAB-04//EX-03//retest · later teaching W7 practise · uncertain teaching W4 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · changed case · earlier teaching W4 practise · later teaching W7 practise · uncertain teaching W4 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · unknown · guided · ACT@LAB-07//EX-01//start · earlier teaching W4 practise · uncertain teaching W7 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-01//baseline-check · check CHECK@LAB-07//EX-01//baseline-check · check · unknown · guided · CHECK@LAB-07//EX-01//baseline-check · earlier teaching W4 practise, W7 practise · uncertain teaching W7 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · practise · unknown · guided · ACT@LAB-07//EX-02//join · earlier teaching W4 practise · uncertain teaching W7 practise
- LVL@CMP:trace-behavior//match-events/basic · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-02//filter-demo · check CHECK@LAB-07//EX-02//filter-demo · check · unknown · guided · Record any supplied lookup and ask how the changed row accounts for the refreshed counts. · CHECK@LAB-07//EX-02//filter-demo · earlier teaching W4 practise, W7 practise · uncertain teaching W7 practise

**Authored · unused**

### Item 55

[LVL@CMP:verify-deployment//match-build/basic · Verify a deployed revision (match-build/basic)](competencies/cmp/verify-deployment.md)

**Planned · used**

- LVL@CMP:verify-deployment//match-build/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practise · unknown · guided · ACT@LAB-04//EX-01//verify-build · uncertain teaching W4 practise
- LVL@CMP:verify-deployment//match-build/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-01//build-demo · check CHECK@LAB-04//EX-01//build-demo · check · unknown · guided · CHECK@LAB-04//EX-01//build-demo · earlier teaching W4 practise · uncertain teaching W4 practise
- LVL@CMP:verify-deployment//match-build/basic · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practise · unknown · guided · ACT@LAB-04//EX-03//retest · uncertain teaching W4 practise

**Authored · unused**

### Item 56

[PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · A replacement can reuse mounted data](../wiki/containers/storage.md#replacement-reuses-mounted-data)

**Planned · used**

- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · assume · apply · guided · Two paths, one volume and a replacement. · lectures/lecture-03/session.ncl · predict-storage.results · Predict the mounted write separately from the discarded layer. · later teaching W3 practise · uncertain teaching W3 introduce
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · unknown · guided · Ask what evidence would distinguish a disconnected volume from deletion. · ACT@PLAN-03//predict-source · knowledge apply · changed case · later teaching W3 practise · uncertain teaching W3 introduce
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · knowledge apply · changed case · earlier teaching W3 introduce, W3 practise · later teaching W3 practise
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · unknown · guided · ACT@LAB-03//EX-04//repair · earlier teaching W3 introduce, W3 practise
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-04//mount-demo · check CHECK@LAB-03//EX-04//mount-demo · check · unknown · guided · Supply the inspection command and record the prediction before hints. · CHECK@LAB-03//EX-04//mount-demo · knowledge apply, explain · changed case · earlier teaching W3 introduce, W3 practise

**Authored · unused**

### Item 57

[PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · A container keeps its writable layer across restarts](../wiki/containers/storage.md#restart-preserves-writable-layer)

**Planned · used**

- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · practise · unknown · guided · Collect individual predictions before pair discussion.
  Reveal only the container IDs first. · ACT@PLAN-03//predict-storage · knowledge apply, explain · later teaching W3 practise · uncertain teaching W3 introduce
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//predict-outcomes · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · knowledge apply · earlier teaching W3 introduce, W3 practise · later teaching W3 practise
- PRIN@TOPIC:containers/storage//restart-preserves-writable-layer · **unknown** · earlier / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 introduce, W3 practise

**Authored · unused**

### Item 58

[PRIN@TOPIC:database//latest-accepted-update · The latest accepted update determines a replacement value](../wiki/database.md#latest-accepted-update)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · demonstrate · apply · guided · Predict the current choice · Step through replacement after prediction. · design/curriculum/weeks.md#L25-L34
- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · introduce · unknown · unknown · PLAN-10/lecture · form unspecified
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · practise · apply · unknown · Predict the current choice · Two voters and one switch supplied. · design/curriculum/weeks.md#L25-L34 · later teaching W7 practise, W10 introduce · uncertain teaching W1 demonstrate
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · practise · unknown · guided · ACT@PLAN-07//history · earlier teaching W1 practise, W1 demonstrate · later teaching W7 practise, W10 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · practise · unknown · guided · Collect predictions before displaying the current view.
  Ask what information would be missing without the order. · ACT@PLAN-07//history · knowledge apply · earlier teaching W1 practise, W1 demonstrate · later teaching W7 practise, W10 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-03 · earlier teaching W1 practise, W1 demonstrate, W7 practise · later teaching W10 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · practise · unknown · independent · Attempt individually.
  Record progress at ten minutes or the first hint. · ACT@LAB-07//EX-02//inspect · knowledge apply · earlier teaching W1 practise, W1 demonstrate, W7 practise · later teaching W10 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-02//filter-demo · check CHECK@LAB-07//EX-02//filter-demo · check · unknown · guided · Record any supplied lookup and ask how the changed row accounts for the refreshed counts. · CHECK@LAB-07//EX-02//filter-demo · knowledge explain · earlier teaching W1 practise, W1 demonstrate, W7 practise · later teaching W10 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//predict · exercise EX-03 · activity predict · operation OP@LAB-07//EX-03//ACT:predict//predict-stored-choice · assume · unknown · independent · Collect the competing predictions before the replay. · ACT@LAB-07//EX-03//predict · knowledge apply · earlier teaching W1 practise, W1 demonstrate, W7 practise · later teaching W10 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · api-count · check api-count · check · apply · unknown · Count both switch directions and combined case · Independent fixture resets.
  Cannot identify the changed row. · design/assessment/assessment.md#L602-L624 · earlier teaching W1 practise, W1 demonstrate · later teaching W10 introduce · uncertain teaching W7 practise

**Authored · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · history · activity history · operation OP@PLAN-07//ACT:history//tally-updates-separately · introduce · explain · guided · Separate accepted updates from current rows · Compare histories with and without reliable ordering. · lectures/lecture-07/lecture.ncl · latest, order
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Predict the current choice · Switch specified. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · later teaching W2 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Predict the current choice · Same switch pattern as Week 1. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W1 practise · later teaching W7 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//predict-switch-counts · assume · apply · independent · Two polls, one switch.
  Record help after the first attempt. · labs/lab-07/lab/exercises/exercise-02/README.md#starting-case · Replace Ana’s choice only in poll 17. · earlier teaching W1 practise, W2 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · apply · unknown · Derive both expected allocations · Two voters and both switch directions specified. · labs/lab-08/lab/exercises/exercise-04/exercise.ncl · Draft exercise · earlier teaching W1 practise, W2 practise, W7 introduce
- PRIN@TOPIC:database//latest-accepted-update · **unknown** · earlier / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Results requirement · exercise EX-03 · timing unknown · assume · apply · independent · Predict both counts after closure · Only current votes in the selected poll count.
  Include zeros. · labs/lab-10/docs/functional-requirements/fr/FR-005.md#behavior · earlier teaching W1 practise, W2 practise, W7 introduce

### Item 59

[PRIN@TOPIC:database//moving-preserves-total · Moving one item between groups preserves the total](../wiki/database.md#moving-preserves-total)

**Planned · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · introduce · unknown · unknown · ACT@PLAN-07//group · form unspecified
- PRIN@TOPIC:database//moving-preserves-total · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · check · explain · unknown · Explain why the total misses a wrong distribution · Two outcomes supplied. · design/curriculum/weeks.md#L25-L34 · later teaching W7 introduce, W7 practise
- PRIN@TOPIC:database//moving-preserves-total · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · practise · unknown · guided · ACT@PLAN-07//forecast-counts · earlier teaching W7 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//moving-preserves-total · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//forecast-counts · activity forecast-counts · operation OP@PLAN-07//ACT:forecast-counts//predict-groups · practise · unknown · guided · Ask pairs to name the next values to inspect if the total agrees.
  Keep the post-assessment individual: no neighbour discussion before answers are committed. · ACT@PLAN-07//forecast-counts · knowledge apply · earlier teaching W7 introduce · uncertain teaching W7 practise
- PRIN@TOPIC:database//moving-preserves-total · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-04 · exercise EX-04 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-04 · earlier teaching W7 introduce, W7 practise
- PRIN@TOPIC:database//moving-preserves-total · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//choose · exercise EX-04 · activity choose · operation OP@LAB-07//EX-04//ACT:choose//choose-pair-predict · assume · unknown · guided · Record whether the two-B example supplied the decision. · ACT@LAB-07//EX-04//choose · knowledge apply · earlier teaching W7 introduce, W7 practise

**Authored · used**

- PRIN@TOPIC:database//moving-preserves-total · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · explain · unknown · Explain why the switch preserves two votes · Expected and wrong allocations supplied. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise

### Item 60

[PRIN@TOPIC:networking//loopback-only-publication · A loopback-only publication excludes direct requests to the host IP](../wiki/networking.md#loopback-only-publication)

**Planned · used**

- [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · PLAN-04/lecture · introduce · unknown · unknown · PLAN-04/lecture · form unspecified
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · Destination prediction · practise · apply · unknown · Predict accepted destinations · Order relative to the summary introduction is unknown. · lectures/lecture-04/session.ncl · focus · later teaching W4 practise · uncertain teaching W4 introduce
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge apply · earlier teaching W4 introduce, W4 practise · later teaching W4 practise · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · assume · apply · guided · Direct requests with method, path and port fixed. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.operations predict-and-try-assigned-ip · Predict access to the assigned IP from both clients. · earlier teaching W4 introduce, W4 practise · later teaching W4 practise · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//explain-destinations · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · knowledge explain · earlier teaching W4 introduce, W4 practise · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · earlier teaching W4 introduce, W4 practise · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//recheck-publication · assume · apply · guided · Refresh the viewer through SSH. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · retest.operations recheck-publication · Check the viewer binding separately because tunnel access does not establish direct exposure. · earlier teaching W4 introduce, W4 practise · uncertain teaching W4 practise
- PRIN@TOPIC:networking//loopback-only-publication · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · assessment · CHECK@LAB-04//EX-03//route-demo · check CHECK@LAB-04//EX-03//route-demo · check · unknown · guided · Provide the host diagram and prepared view, then ask about a laptop-only failure. · CHECK@LAB-04//EX-03//route-demo · knowledge explain, apply · changed case · earlier teaching W4 introduce, W4 practise · uncertain teaching W4 practise

**Authored · unused**

### Item 61

[TOOL@TOPIC:backend//fastapi · FastAPI](../wiki/backend.md#fastapi)

**Planned · unused**

- [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · mention · unknown · unknown · PLAN-06/lecture

**Authored · unused**

### Item 62

[TOOL@TOPIC:backend//python-debugger · Python debugger](../wiki/backend.md#python-debugger)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · Session lookup · demonstrate · procedure · guided · Pause, inspect the caller and resume · Planned demonstration in session lookup. · lectures/lecture-05/session.ncl · focus
- [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · demonstrate · unknown · unknown · PLAN-06/lecture
- TOOL@TOPIC:backend//python-debugger · **unknown** · earlier / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Week 6 boundary · timing week-end · check · apply · unknown · Pause a second request and show input and caller · Live observation required.
  Passing tests cannot demonstrate debugger use. · design/plans/plan/PLAN-06/plan.ncl · check · earlier teaching W5 demonstrate, W6 demonstrate

**Authored · used**

- TOOL@TOPIC:backend//python-debugger · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Launch the local app under the debugger · No launch command. · labs/lab-05/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W6 practise · uncertain teaching W5 practise
- TOOL@TOPIC:backend//python-debugger · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · procedure · guided · Step through session lookup · Local owner already signed in. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Draft exercise · later teaching W6 practise · uncertain teaching W5 practise
- TOOL@TOPIC:backend//python-debugger · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · independent · Choose a breakpoint in the ownership check · Student chooses the line within the named check. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise · later teaching W6 practise · uncertain teaching W5 practise
- TOOL@TOPIC:backend//python-debugger · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Start the API under the local debugger · No launch command. · labs/lab-06/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W5 practise · uncertain teaching W6 practise
- TOOL@TOPIC:backend//python-debugger · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · independent · Choose a breakpoint · Student selects the stop for the supplied closed-poll switch. · labs/lab-06/lab/exercises/exercise-04/exercise.ncl · Draft exercise · earlier teaching W5 practise · uncertain teaching W6 practise

### Item 63

[TOOL@TOPIC:backend//swagger-ui · Swagger UI](../wiki/backend.md#swagger-ui)

**Planned · unused**

**Authored · unused**

### Item 64

[TOOL@TOPIC:browser//browser · Browser](../wiki/browser.md#browser)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · mention · unknown · unknown · PLAN-02/lecture
- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · mention · unknown · unknown · PLAN-05/lecture
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · mention · unknown · unknown · PLAN-09/lecture
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//capture-switch · assume · unknown · unknown · ACT@LAB-07//EX-02//inspect · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//refresh-personal-choice · assume · unknown · unknown · ACT@LAB-07//EX-02//page · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//close-and-switch-user · assume · unknown · unknown · ACT@LAB-07//EX-02//page · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · practise · unknown · guided · ACT@LAB-07//EX-02//page · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · practise · unknown · guided · ACT@LAB-07//EX-03//explain · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Locate both results links · Poll list specified. · labs/lab-02/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W5 practise
- TOOL@TOPIC:browser//browser · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Select the owner and open the poll · Owner account supplied. · labs/lab-05/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W2 practise

### Item 65

[TOOL@TOPIC:browser//browser-devtools · Browser DevTools](../wiki/browser.md#browser-devtools)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · mention · unknown · unknown · PLAN-05/lecture
- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · unknown · guided · ACT@LAB-07//EX-01//start · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//capture-switch · assume · unknown · unknown · ACT@LAB-07//EX-02//inspect · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · practise · unknown · guided · ACT@LAB-07//EX-02//join · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//compare-displayed-counts · practise · unknown · guided · ACT@LAB-07//EX-02//page · earlier teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//explain · exercise EX-03 · activity explain · operation OP@LAB-07//EX-03//ACT:explain//compare-live-with-replay · practise · unknown · guided · ACT@LAB-07//EX-03//explain · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:browser//browser-devtools · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//capture-switch · assume · procedure · unknown · Preservation requested before the switch. · labs/lab-07/lab/exercises/exercise-02/README.md#try-the-trace-yourself · Retain the vote exchange across navigation.

### Item 66

[TOOL@TOPIC:containers/storage//docker · Docker](../wiki/containers/storage.md#docker)

**Planned · used**

- TOOL@TOPIC:containers/storage//docker · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Week 1 boundary · timing week-end · check · apply · unknown · Distinguish an unavailable daemon from an inactive shell · Proposed individual setup comparison.
  Quiz timing unspecified. · design/delivery/lab-lifecycle.md#L35-L44
- TOOL@TOPIC:containers/storage//docker · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Week 1 boundary · timing week-end · check · procedure · guided · Reach the daemon · Proposed local script reports blocked checks separately. · design/assessment/assessment.md#L670-L688

**Authored · used**

- TOOL@TOPIC:containers/storage//docker · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Reach the daemon · No probe supplied. · labs/lab-01/lab/exercises/exercise-01/exercise.ncl · Draft exercise

### Item 67

[TOOL@TOPIC:containers/storage//docker-compose · Docker Compose](../wiki/containers/storage.md#docker-compose)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · mention · unknown · unknown · PLAN-10/lecture
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · unknown · guided · ACT@LAB-03//EX-01//baseline · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//record-baseline · practise · unknown · guided · ACT@LAB-03//EX-02//recover · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · practise · unknown · guided · ACT@LAB-03//EX-02//recover · earlier teaching W3 practise · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · unknown · guided · ACT@LAB-03//EX-02//recover · earlier teaching W3 practise · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-02//recovery-demo · check CHECK@LAB-03//EX-02//recovery-demo · check · unknown · guided · CHECK@LAB-03//EX-02//recovery-demo · earlier teaching W3 practise · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 practise · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · practise · unknown · guided · Supply the replacement command.
  Ask why a successful restart test concealed the missing mount. · ACT@LAB-03//EX-03//compare · earlier teaching W3 practise · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · changed case · earlier teaching W3 practise · later teaching W3 practise, W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · unknown · guided · ACT@LAB-03//EX-04//repair · earlier teaching W3 practise · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-04//mount-demo · check CHECK@LAB-03//EX-04//mount-demo · check · unknown · guided · Supply the inspection command and record the prediction before hints. · CHECK@LAB-03//EX-04//mount-demo · changed case · earlier teaching W3 practise · later teaching W7 practise · uncertain teaching W3 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · assume · unknown · unknown · ACT@LAB-04//EX-02//probe · earlier teaching W3 practise · later teaching W7 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · earlier teaching W3 practise · later teaching W7 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · practise · unknown · guided · ACT@LAB-07//EX-01//start · earlier teaching W3 practise

**Authored · used**

- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · procedure · guided · Identify application and database services · docker compose ps supplied. · labs/lab-03/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W10 practise
- TOOL@TOPIC:containers/storage//docker-compose · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Start dev · exercise EX-02 · timing unknown · practise · procedure · guided · Start one copy at a time · Commands provided.
  Ports shared, volumes separated by directory. · labs/lab-10/lab/setup.md#L16-L32 · earlier teaching W3 practise

### Item 68

[TOOL@TOPIC:database//pgadmin · pgAdmin](../wiki/database.md#pgadmin)

**Planned · introduced only**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · PLAN-07/lecture · demonstrate · unknown · unknown · PLAN-07/lecture
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//keys · activity keys · operation OP@PLAN-07//ACT:keys//match-voter-account · demonstrate · unknown · unknown · Use polls 41 and 42 throughout the lecture.
  Ask students to explain how the same rule applies to the lab polls.
  Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment. · ACT@PLAN-07//keys
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · demonstrate · unknown · unknown · Leave a copy of this lookup available for the lab.
  Show how to refresh after a committed change. · ACT@PLAN-07//lookup
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//join-accounts · demonstrate · unknown · unknown · ACT@PLAN-07//lookup
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · demonstrate · unknown · unknown · ACT@PLAN-07//lookup
- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · demonstrate · unknown · unknown · ACT@PLAN-07//group

**Authored · unused**

### Item 69

[TOOL@TOPIC:database//postgresql · PostgreSQL](../wiki/database.md#postgresql)

**Planned · unused**

**Authored · unused**

### Item 70

[TOOL@TOPIC:database//psql · psql](../wiki/database.md#psql)

**Planned · used**

- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · mention · unknown · unknown · PLAN-10/lecture
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · practise · unknown · independent · Supply the two-column lookup for Ben in poll 17 and ask for Ana’s row. · ACT@LAB-07//EX-02//inspect · changed case · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//save-choices · practise · unknown · independent · ACT@LAB-07//EX-02//inspect · earlier teaching W7 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//repeat-lookup · practise · unknown · independent · ACT@LAB-07//EX-02//inspect · earlier teaching W7 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//join-accounts · practise · unknown · guided · ACT@LAB-07//EX-02//join · earlier teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-02//filter-demo · check CHECK@LAB-07//EX-02//filter-demo · check · unknown · guided · Record any supplied lookup and ask how the changed row accounts for the refreshed counts. · CHECK@LAB-07//EX-02//filter-demo · earlier teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · practise · unknown · guided · ACT@LAB-07//EX-03//compare · uncertain teaching W7 practise
- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-03//replay-demo · check CHECK@LAB-07//EX-03//replay-demo · check · unknown · guided · CHECK@LAB-07//EX-03//replay-demo · earlier teaching W7 practise · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:database//psql · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Storage inspection · exercise EX-03 · timing unknown · practise · procedure · guided · Inspect current choices · Optional table command.
  No SQL authoring requirement. · labs/lab-10/lab/setup.md#L44-L53

### Item 71

[TOOL@TOPIC:devshell//direnv · direnv](../wiki/devshell.md#direnv)

**Planned · unused**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · mention · unknown · unknown · PLAN-01/lecture

**Authored · unused**

### Item 72

[TOOL@TOPIC:devshell//gitlens · GitLens](../wiki/devshell.md#gitlens)

**Planned · unused**

**Authored · unused**

### Item 73

[TOOL@TOPIC:devshell//nickel · Nickel](../wiki/devshell.md#nickel)

**Planned · unused**

**Authored · unused**

### Item 74

[TOOL@TOPIC:devshell//nix · Nix](../wiki/devshell.md#nix)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · demonstrate · unknown · unknown · PLAN-01/lecture
- TOOL@TOPIC:devshell//nix · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Shell versus host · practise · explain · unknown · Compare tool availability · Focus only. · lectures/lecture-01/session.ncl · focus · uncertain teaching W1 demonstrate
- TOOL@TOPIC:devshell//nix · **unknown** · earlier / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Week 1 boundary · timing week-end · check · procedure · guided · Activate the shell · Local readiness and CI are separate. · design/assessment/assessment.md#L670-L688 · earlier teaching W1 demonstrate, W1 practise

**Authored · used**

- TOOL@TOPIC:devshell//nix · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Activate the shell · No command supplied. · labs/lab-01/lab/exercises/exercise-01/exercise.ncl · Draft exercise · uncertain teaching W1 practise
- TOOL@TOPIC:devshell//nix · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · unknown · Activate the shell · Repeat before the smoke test. · labs/lab-01/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncertain teaching W1 practise

### Item 75

[TOOL@TOPIC:devshell//pnpm · pnpm](../wiki/devshell.md#pnpm)

**Planned · used**

- TOOL@TOPIC:devshell//pnpm · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · practise · unknown · guided · ACT@LAB-07//EX-01//start

**Authored · unused**

### Item 76

[TOOL@TOPIC:devshell//vs-code · VS Code](../wiki/devshell.md#vs-code)

**Planned · used**

- TOOL@TOPIC:devshell//vs-code · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · unknown · unknown · ACT@LAB-07//EX-02//inspect · later teaching W7 practise
- TOOL@TOPIC:devshell//vs-code · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · unknown · guided · ACT@LAB-07//EX-02//join · later teaching W7 practise
- TOOL@TOPIC:devshell//vs-code · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · practise · unknown · guided · ACT@LAB-07//EX-02//page · earlier teaching W7 practise

**Authored · unused**

### Item 77

[TOOL@TOPIC:integration//git · Git](../wiki/integration.md#git)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · demonstrate · unknown · unknown · PLAN-02/lecture
- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · mention · unknown · unknown · PLAN-10/lecture
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · 110–135 minutes · exercise EX-02 · timing unknown · practise · procedure · guided · Obtain a fresh checkout · Guided fork and checkout.
  No revision selection. · design/curriculum/weeks.md#L36-L50 · later teaching W2 demonstrate, W2 practise, W4 practise, W7 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · software-project · 2026 individual contributions · timing unknown · practise · apply · unknown · Push an individual commit · Historical individual requirement. · external/swp_26/Assignment_03.md#L105-L110 · earlier teaching W1 practise · later teaching W4 practise, W7 practise · uncertain teaching W2 demonstrate
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Before pull · exercise EX-04 · timing unknown · assume · apply · guided · Verify fork, branch and clean tree · Interpret remote and status output before the supplied fast-forward pull. · design/plans/integration.md#L70-L82 · earlier teaching W1 practise · later teaching W4 practise, W7 practise · uncertain teaching W2 demonstrate, W2 practise
- TOOL@TOPIC:integration//git · **ok** · earlier / sufficient · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//apply-mount-patch · assume · procedure · unknown · Patch supplied, prior application assumed. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations apply-mount-patch · Apply and inspect the mount diff. · earlier teaching W1 practise, W2 demonstrate, W2 practise · later teaching W4 practise, W7 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · unknown · guided · ACT@LAB-04//EX-01//verify-build · earlier teaching W1 practise, W2 demonstrate, W2 practise · later teaching W7 practise
- TOOL@TOPIC:integration//git · **ok** · earlier / sufficient · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//advance-checkout · assume · procedure · unknown · Binding patch supplied. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · retest.operations advance-checkout · Advance the checkout and inspect the binding diff. · earlier teaching W1 practise, W2 demonstrate, W2 practise · later teaching W7 practise · uncertain teaching W4 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · practise · unknown · guided · ACT@LAB-07//EX-01//start · earlier teaching W1 practise, W2 demonstrate, W2 practise, W4 practise · uncertain teaching W7 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · unknown · guided · ACT@LAB-07//EX-03//compare · earlier teaching W1 practise, W2 demonstrate, W2 practise, W4 practise · uncertain teaching W7 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · unknown · guided · Ask for a verdict against the rule for each candidate. · ACT@LAB-07//EX-04//judge · earlier teaching W1 practise, W2 demonstrate, W2 practise, W4 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · unknown · guided · ACT@LAB-07//EX-04//judge · earlier teaching W1 practise, W2 demonstrate, W2 practise, W4 practise, W7 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:integration//git · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · unknown · guided · ACT@LAB-07//EX-04//vary · earlier teaching W1 practise, W2 demonstrate, W2 practise, W4 practise, W7 practise · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · guided · Apply the patch · Patch described as guided. · labs/lab-01/lab/exercises/exercise-03/exercise.ncl · Draft exercise · later teaching W2 practise, W8 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Check out the requested revision · Revision supplied, command absent. · labs/lab-02/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W1 practise · later teaching W8 practise · uncertain teaching W2 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Trace a destination through branch history · Full history promised. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W1 practise · later teaching W8 practise · uncertain teaching W2 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / sufficient · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · assume · procedure · guided · Ordered apply and reverse commands. · labs/lab-07/lab/exercises/exercise-03/README.md#version-and-reset · Restore the baseline without mixing candidate changes or reloading the live server. · earlier teaching W1 practise, W2 practise · later teaching W8 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Check out the workflow revision · Passing run referenced.
  No command. · labs/lab-08/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W1 practise, W2 practise
- TOOL@TOPIC:integration//git · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Copy preparation · exercise EX-02 · timing unknown · assume · procedure · guided · Record revision and check cleanliness · Commands supplied.
  Extracted copies exclude .git. · labs/lab-10/lab/setup.md#prepare-the-copies · earlier teaching W1 practise, W2 practise, W8 practise

### Item 78

[TOOL@TOPIC:integration//github · GitHub](../wiki/integration.md#github)

**Planned · used**

- [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · demonstrate · unknown · unknown · PLAN-02/lecture
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · software-project · 2026 expectations · timing unknown · practise · apply · unknown · Review a pull request · Each member must approve and comment.
  Guided patch review alone cannot establish comment quality. · external/swp_26/Assignment_03.md#L105-L110 · later teaching W2 demonstrate, W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · 135–165 minutes · exercise EX-03 · timing unknown · practise · procedure · guided · Review a pull request · Illustrated approval steps proposed. · design/curriculum/weeks.md#L36-L50 · later teaching W2 demonstrate, W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Readiness submission · exercise EX-03 · timing unknown · practise · procedure · guided · Submit readiness evidence · Link results in the report and submit both by PR.
  Completion allowed until session 2. · design/assessment/assessment.md#L670-L688 · later teaching W2 demonstrate, W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · software-project · 2026 individual contributions · timing unknown · practise · apply · unknown · Open an issue-linked PR and approve a peer change · SWP also requires a meaningful comment.
  SET approval metadata cannot establish its quality. · external/swp_26/Assignment_03.md#L105-L110 · earlier teaching W1 practise · uncertain teaching W2 demonstrate, W2 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Fresh fork · practise · procedure · guided · Grant partner access and require approval on main · Course procedure.
  The one-time blocked merge demonstration has no fixed week. · design/delivery/collaboration.md#L8-L14 · earlier teaching W1 practise · uncertain teaching W2 demonstrate, W2 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Author and reviewer · exercise EX-03 · timing unknown · check · procedure · unknown · Show partner approval and resulting merge · Inspect metadata for both roles.
  Review prose is ungraded. · design/delivery/collaboration.md#L47-L56 · earlier teaching W1 practise · uncertain teaching W2 demonstrate, W2 practise

**Authored · used**

- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Verify repository access · No access instructions. · labs/lab-01/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · procedure · unknown · Fork the repository · Guide absent from draft. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · later teaching W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Review a pull request · Inspect the supplied diff. · labs/lab-01/lab/exercises/exercise-03/exercise.ncl · Draft exercise · later teaching W2 practise · uncertain teaching W1 practise
- TOOL@TOPIC:integration//github · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · unknown · Merge after review · Inspect diff and CI first. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Draft exercise · earlier teaching W1 practise

### Item 79

[TOOL@TOPIC:integration//github-actions · GitHub Actions](../wiki/integration.md#github-actions)

**Planned · unused**

- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · mention · unknown · unknown · PLAN-08/lecture

**Authored · used**

- TOOL@TOPIC:integration//github-actions · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · unknown · Run the changed workflow against faulty behavior · No trigger instructions. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Draft exercise

### Item 80

[TOOL@TOPIC:integration//lab-script · Course script (./lab)](../wiki/integration.md#lab-script)

**Planned · used**

- TOOL@TOPIC:integration//lab-script · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Deploy · exercise EX-04 · timing unknown · practise · procedure · guided · Deploy main after updating the VM checkout · Proposed ./lab deploy and separate laptop check. · design/plans/integration.md#L70-L88
- TOOL@TOPIC:integration//lab-script · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//deploy-patch · assume · unknown · unknown · ACT@LAB-03//EX-04//repair · earlier teaching W2 practise

**Authored · unused**

### Item 81

[TOOL@TOPIC:networking//curl · curl](../wiki/networking.md#curl)

**Planned · used**

- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-01//baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · practise · unknown · guided · ACT@LAB-03//EX-01//baseline · later teaching W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//record-baseline · practise · unknown · guided · ACT@LAB-03//EX-02//recover · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//submit-save · practise · unknown · guided · ACT@LAB-03//EX-02//recover · earlier teaching W3 practise · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-02//recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · practise · unknown · guided · ACT@LAB-03//EX-02//recover · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-02//recovery-demo · check CHECK@LAB-03//EX-02//recovery-demo · check · unknown · guided · CHECK@LAB-03//EX-02//recovery-demo · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//restart-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 practise · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · practise · unknown · guided · ACT@LAB-03//EX-03//compare · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//recreate-postgresql · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · changed case · earlier teaching W3 practise · later teaching W3 practise, W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · unknown · guided · ACT@LAB-03//EX-04//repair · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W3 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practise · unknown · guided · ACT@LAB-04//EX-01//verify-build · earlier teaching W3 practise · uncertain teaching W4 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//request-loopback · practise · unknown · guided · Supply the host-labelled curl command and expected poll ID. · ACT@LAB-04//EX-02//probe · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · earlier teaching W3 practise, W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practise · unknown · guided · ACT@LAB-04//EX-03//retest · earlier teaching W3 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · earlier teaching W3 practise, W4 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:networking//curl · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//repeat-requests · practise · unknown · guided · Repeat the supplied probes after redeployment and verify the known poll ID. · ACT@LAB-04//EX-03//retest · earlier teaching W3 practise, W4 practise · uncertain teaching W4 practise

**Authored · unused**

### Item 82

[TOOL@TOPIC:observability//openobserve · OpenObserve](../wiki/observability.md#openobserve)

**Planned · used**

- [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · mention · unknown · unknown · PLAN-05/lecture
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · demonstrate · unknown · unknown · PLAN-09/lecture
- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · First request comparison · exercise EX-02 · timing unknown · demonstrate · procedure · guided · Filter by the successful request ID · Query and response match proposed. · design/plans/observability.md#L101-L102
- [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · PLAN-10/lecture · mention · unknown · unknown · PLAN-10/lecture
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · practise · unknown · guided · ACT@LAB-04//EX-02//probe · later teaching W4 practise, W9 demonstrate · uncertain teaching W4 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · unknown · guided · ACT@LAB-04//EX-02//probe · earlier teaching W4 practise · later teaching W4 practise, W9 demonstrate · uncertain teaching W4 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-02//probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · practise · unknown · guided · If several events match, pause other traffic and repeat the request in a fresh time window.
  If the control event is missing, check the stream, filters, time window and ingestion delay.
  Repeat the successful control before interpreting silence. · ACT@LAB-04//EX-02//probe · earlier teaching W4 practise · later teaching W9 demonstrate · uncertain teaching W4 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · practise · unknown · guided · ACT@LAB-04//EX-03//retest · later teaching W4 practise, W9 demonstrate · uncertain teaching W4 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//recheck-publication · practise · unknown · guided · ACT@LAB-04//EX-03//retest · earlier teaching W4 practise · later teaching W9 demonstrate · uncertain teaching W4 practise

**Authored · used**

- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-01 · timing unknown · check · procedure · unknown · Verify local events are visible · Also confirm voting is open. · labs/lab-05/lab/exercises/exercise-01/exercise.ncl · Evidence check · later teaching W6 practise, W9 practise, W10 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Locate matching staging logs · Viewer named in lab stack.
  No filter provided. · labs/lab-06/lab/exercises/exercise-01/exercise.ncl · Draft exercise · later teaching W9 practise, W10 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-01 · timing unknown · practise · procedure · unknown · Open the staging event stream · Client and closed poll supplied.
  No command. · labs/lab-09/lab/exercises/exercise-01/exercise.ncl · Draft exercise · earlier teaching W6 practise · later teaching W10 practise
- TOOL@TOPIC:observability//openobserve · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Request match · exercise EX-03 · timing unknown · practise · procedure · guided · Match response ID to a log event · Filter and fallback Compose logs supplied.
  Publication can lag. · labs/lab-10/lab/setup.md#match-a-request · earlier teaching W6 practise, W9 practise

### Item 83

[TOOL@TOPIC:python//poe · Poe the Poet (poe)](../wiki/python.md#poe)

**Planned · unused**

**Authored · unused**

### Item 84

[TOOL@TOPIC:python//pyright · Pyright](../wiki/python.md#pyright)

**Planned · unused**

**Authored · unused**

### Item 85

[TOOL@TOPIC:python//python-interpreter · Python interpreter](../wiki/python.md#python-interpreter)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · demonstrate · unknown · unknown · PLAN-01/lecture
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Week 1 boundary · timing week-end · check · procedure · guided · Locate Python and run the tally check · Platform guide permitted.
  Record partner-only steps. · design/plans/plan/PLAN-01/plan.ncl · check, limit · earlier teaching W1 demonstrate · later teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · unknown · guided · ACT@LAB-07//EX-03//compare · earlier teaching W1 demonstrate · uncertain teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-03//replay-demo · check CHECK@LAB-07//EX-03//replay-demo · check · unknown · guided · CHECK@LAB-07//EX-03//replay-demo · earlier teaching W1 demonstrate, W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · unknown · guided · Ask for a verdict against the rule for each candidate. · ACT@LAB-07//EX-04//judge · earlier teaching W1 demonstrate · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · unknown · guided · ACT@LAB-07//EX-04//judge · earlier teaching W1 demonstrate, W7 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · unknown · guided · ACT@LAB-07//EX-04//vary · earlier teaching W1 demonstrate, W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · earlier / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · assessment · CHECK@LAB-07//EX-04//repeat-demo · check CHECK@LAB-07//EX-04//repeat-demo · check · unknown · guided · The visible example can supply the input. · CHECK@LAB-07//EX-04//repeat-demo · earlier teaching W1 demonstrate, W7 practise · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:python//python-interpreter · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · procedure · unknown · Run the counter · Supplied counter referenced. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · later teaching W2 practise
- TOOL@TOPIC:python//python-interpreter · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · procedure · unknown · Run the tally test · Test referenced without invocation. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Draft exercise · earlier teaching W1 practise

### Item 86

[TOOL@TOPIC:python//ruff · Ruff](../wiki/python.md#ruff)

**Planned · unused**

**Authored · unused**

### Item 87

[TOOL@TOPIC:python//ty · ty](../wiki/python.md#ty)

**Planned · unused**

**Authored · unused**

### Item 88

[TOOL@TOPIC:python//uv · uv](../wiki/python.md#uv)

**Planned · used**

- TOOL@TOPIC:python//uv · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · practise · unknown · guided · ACT@LAB-07//EX-01//start · uncertain teaching W7 practise
- TOOL@TOPIC:python//uv · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-03//compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//record-replay-inputs · practise · unknown · guided · ACT@LAB-07//EX-03//compare · uncertain teaching W7 practise
- TOOL@TOPIC:python//uv · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · practise · unknown · guided · Ask for a verdict against the rule for each candidate. · ACT@LAB-07//EX-04//judge · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//uv · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//verdict-and-rerun · practise · unknown · guided · ACT@LAB-07//EX-04//judge · earlier teaching W7 practise · later teaching W7 practise · uncertain teaching W7 practise
- TOOL@TOPIC:python//uv · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-04//vary · exercise EX-04 · activity vary · operation OP@LAB-07//EX-04//ACT:vary//predict-partner-output · practise · unknown · guided · ACT@LAB-07//EX-04//vary · earlier teaching W7 practise · uncertain teaching W7 practise

**Authored · unused**

### Item 89

[TOOL@TOPIC:shell//jq · jq](../wiki/shell.md#jq)

**Planned · unused**

**Authored · unused**

### Item 90

[TOOL@TOPIC:shell//ripgrep · ripgrep](../wiki/shell.md#ripgrep)

**Planned · unused**

**Authored · unused**

### Item 91

[TOOL@TOPIC:shell//terminal-and-shell · Terminal and shell](../wiki/shell.md#terminal-and-shell)

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · PLAN-01/lecture · mention · unknown · unknown · PLAN-01/lecture
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Pre-class checklist · timing before-lecture · assume · procedure · guided · Run the prerequisite check · Platform guide proposed.
  Completion can continue in class. · design/curriculum/weeks.md#L10-L23 · later teaching W7 practise
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · assume · procedure · guided · Seeded project, uptime probe and keyed lookup promised. · labs/lab-03/lab/exercises/exercise-01/exercise.ncl · Draft exercise · Run the supplied docker compose ps command. · later teaching W7 practise
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · assume · procedure · guided · Host, commit and SSH commands supplied. · labs/lab-04/lab/exercises/exercise-01/exercise.ncl · verify-build.operations connect-and-compare-checkout · Execute the checkout check on the assigned VM. · later teaching W7 practise
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-01//start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · practise · unknown · guided · ACT@LAB-07//EX-01//start · uncertain teaching W7 practise
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · practise · unknown · guided · ACT@LAB-07//EX-02//join · uncertain teaching W7 practise

**Authored · used**

- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · procedure · unknown · Open a fresh terminal · Required for the repeat run. · labs/lab-01/lab/exercises/exercise-03/exercise.ncl · Draft exercise
- TOOL@TOPIC:shell//terminal-and-shell · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//start-and-launch · assume · procedure · guided · Supplied shell commands with locked dependencies. · labs/lab-07/lab/setup.md#L18-L26 · Export the checkout revision before Compose, uv, pnpm and Uvicorn startup.

### Item 92

[TOOL@TOPIC:ssh//ssh · SSH](../wiki/ssh.md#ssh)

**Planned · used**

- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · VM login · exercise EX-04 · timing unknown · practise · procedure · guided · Connect to staging · Example alias and clone command provided. · design/plans/integration.md#L41-L67 · later teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//connect-and-compare-checkout · practise · unknown · guided · ACT@LAB-04//EX-01//verify-build · earlier teaching W2 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-01//verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · practise · unknown · guided · ACT@LAB-04//EX-01//verify-build · earlier teaching W2 practise, W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · practise · procedure · guided · Open the private viewer · Proposed ssh -N -L example needs release-specific ports and account. · design/plans/networking.md#L66-L76 · earlier teaching W2 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//advance-checkout · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · earlier teaching W2 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · practise · unknown · guided · ACT@LAB-04//EX-03//retest · earlier teaching W2 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · earlier teaching W2 practise, W4 practise · later teaching W4 practise · uncertain teaching W4 practise
- TOOL@TOPIC:ssh//ssh · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//recheck-publication · practise · unknown · guided · ACT@LAB-04//EX-03//retest · earlier teaching W2 practise, W4 practise · uncertain teaching W4 practise

**Authored · unused**

### Item 93

[TOOL@TOPIC:testing//playwright · Playwright](../wiki/testing.md#playwright)

**Planned · unused**

**Authored · unused**

### Item 94

[TOOL@TOPIC:testing//pytest · pytest](../wiki/testing.md#pytest)

**Planned · introduced only**

- [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · demonstrate · unknown · unknown · PLAN-08/lecture

**Authored · unused**

### Item 95

Adapt a Python assertion to compare both counts

**Planned · unused**

**Authored · used**

- Adapt a Python assertion to compare both counts · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · apply · unknown · Edit the supplied test · No assertion syntax shown. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 96

Aggregate, log event and trace span

**Planned · introduced only**

- [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · Slow request · introduce · explain · guided · Choose evidence for frequency, occurrence or duration · Proposed timeline of handler and database call.
  Cross-service tracing is an extension. · design/plans/observability.md#L68-L81

**Authored · unused**

### Item 97

Authentication and session validity

**Planned · used**

- Authentication and session validity · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · Revocation comparison · assume · explain · unknown · Distinguish a valid session from a transported credential · Needed to compare server lookup and token expiry. · lectures/lecture-05/session.ncl · focus · uncatalogued

**Authored · used**

- Authentication and session validity · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-02 · timing unknown · check · explain · unknown · Establish whether the teacher was signed in · Use contract and event together. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Evidence check · uncatalogued
- Authentication and session validity · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-04 · timing unknown · check · explain · unknown · Distinguish denial from a missing session · No expired-session replay specified. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Evidence check · uncatalogued

### Item 98

Caller frames and argument passing

**Planned · used**

- Caller frames and argument passing · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · Inline comparison · assume · explain · unknown · Account for the extra call · Tracing the separated rule requires following arguments across functions. · lectures/lecture-06/session.ncl · focus · uncatalogued

**Authored · used**

- Caller frames and argument passing · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · apply · unknown · Inspect the caller and service input · Local pause requested without a frame walkthrough. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued
- Caller frames and argument passing · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Explain the second request’s caller and input · Second request parameters unspecified. · labs/lab-06/lab/exercises/exercise-03/exercise.ncl · Evidence check · uncatalogued
- Caller frames and argument passing · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · unknown · Inspect caller and open flag · Revert, reset and repeat. · labs/lab-06/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 99

Checkout versus embedded build identity

**Planned · used**

- Checkout versus embedded build identity · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · verify-build · exercise EX-01 · activity verify-build · operation OP@LAB-04//EX-01//ACT:verify-build//build-deploy-and-probe · assume · explain · guided · Supplied identity probe runs on the VM. · labs/lab-04/lab/exercises/exercise-01/exercise.ncl · verify-build.support · A matching checkout cannot identify the serving process when build metadata is absent. · uncatalogued
- Checkout versus embedded build identity · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · Build evidence · exercise EX-01 · check CHECK@LAB-04//EX-01//build-demo · check · explain · guided · Distinguish checkout and serving revision · Commands supplied.
  Probe selection untested. · labs/lab-04/lab/exercises/exercise-01/exercise.ncl · build-demo.evidence · uncatalogued
- Checkout versus embedded build identity · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//probe-before-redeploy · assume · apply · guided · Identity probe before redeployment. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · retest.operations probe-before-redeploy · Compare the old serving revision with the updated checkout. · uncatalogued

**Authored · used**

- Checkout versus embedded build identity · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · Evidence check · exercise EX-01 · activity verify-build · check · apply · unknown · Identify the first revision mismatch · Address missing build identity explicitly. · labs/lab-04/lab/exercises/exercise-01/exercise.ncl · Evidence check · uncatalogued

### Item 100

Combine SQL predicates for poll and voter

**Planned · unused**

**Authored · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//filter-choices · demonstrate · procedure · guided · Filter by both IDs · Example uses poll 41 and voter 8.
  Adapting the predicate is a later decision. · lectures/lecture-07/lookup.sql#L1-L3
- Combine SQL predicates for poll and voter · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//adapt-lookup · assume · apply · independent · Ben’s lookup supplied.
  Student chooses the changed filter. · labs/lab-07/lab/exercises/exercise-02/README.md#try-the-trace-yourself · Select Ana in 17 without including her unchanged vote in 18. · uncatalogued

### Item 101

Committed changes visible to a fresh read

**Planned · unused**

**Authored · used**

- Committed changes visible to a fresh read · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//rerun-after-switch · assume · explain · guided · Separate writer and reader sessions. · lectures/lecture-07/README.md#L40-L48 · Refresh after the writer commits to distinguish a stale read from a lost update. · uncatalogued

### Item 102

Compare actual dispatch spacing with the workload schedule

**Planned · unused**

**Authored · used**

- Compare actual dispatch spacing with the workload schedule · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · guided · Check spacing against recorded starts · 100 ms setting given.
  Configuration alone cannot establish achieved load. · labs/lab-09/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 103

Compare an unrounded success fraction with an inclusive threshold

**Planned · unused**

**Authored · used**

- Compare an unrounded success fraction with an inclusive threshold · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · apply · unknown · Compare outcomes with 99% · Threshold supplied.
  Denominator must include timeouts and other failures. · labs/lab-09/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 104

Compare signed-in teacher ID with the target poll owner ID

**Planned · unused**

**Authored · used**

- Compare signed-in teacher ID with the target poll owner ID · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Explain the compared identifiers and response · No faulty expression supplied in the draft. · labs/lab-05/lab/exercises/exercise-03/exercise.ncl · Evidence check · uncatalogued
- Compare signed-in teacher ID with the target poll owner ID · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · unknown · Inspect caller and both IDs before resuming · Corrected revision and second teacher supplied. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 105

Confirm frozen submission revision and receipt time

**Planned · used**

- Confirm frozen submission revision and receipt time · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Week 10 boundary · timing week-end · check · procedure · independent · Confirm receipt · Timing sheet specifies evidence but gives no submission command. · design/assessment/exam.md#L86-L99 · uncatalogued

**Authored · unused**

### Item 106

Connection failure versus HTTP response

**Planned · used**

- Connection failure versus HTTP response · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//predict-and-try-assigned-ip · assume · recognize · guided · Direct requests with method, path and port fixed. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · capabilities.requests · Record a failed connection separately from an HTTP error. · uncatalogued

**Authored · unused**

### Item 107

Container identity versus process uptime

**Planned · used**

- Container identity versus process uptime · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · isolate · activity isolate · operation OP@PLAN-03//ACT:isolate//mark-stalled-service · assume · recognize · guided · Staff mark service start times on the supplied timeline. · lectures/lecture-03/session.ncl · isolate.results · A stable ID alone cannot exclude a restart. · uncatalogued
- Container identity versus process uptime · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//retry-and-verify · assume · apply · guided · Compare the retry with the initial probes. · labs/lab-03/lab/exercises/exercise-02/exercise.ncl · recover.operations retry-and-verify · Exclude a database restart using both ID and uptime. · uncatalogued
- Container identity versus process uptime · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Retry evidence · exercise EX-02 · check CHECK@LAB-03//EX-02//recovery-demo · check · apply · guided · Establish database continuity · Supplied probes.
  A successful retry alone is insufficient. · labs/lab-03/lab/exercises/exercise-02/exercise.ncl · recovery-demo.evidence · uncatalogued

**Authored · used**

- Container identity versus process uptime · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Evidence check · exercise EX-02 · activity recover · check · apply · unknown · Rule out a database restart · Show the retry, original vote and uptime. · labs/lab-03/lab/exercises/exercise-02/exercise.ncl · Evidence check · uncatalogued

### Item 108

Correlate a client attempt with service events by request ID

**Planned · unused**

**Authored · used**

- Correlate a client attempt with service events by request ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · procedure · guided · Find the timed-out attempt · Use the client ID recorded before dispatch when response headers are absent. · labs/lab-09/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 109

Correlate a request with a fresh application event

**Planned · used**

- Correlate a request with a fresh application event · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · practise · apply · guided · Match a fresh event · Repeat the successful control after checking filters and ingestion delay. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.support · uncatalogued
- Correlate a request with a fresh application event · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//match-control-event · assume · apply · guided · Filtered stream and successful control. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · capabilities.events · Compare time, path and status before using missing events as evidence. · uncatalogued
- Correlate a request with a fresh application event · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//match-events · assume · apply · guided · One request at a time. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · Evidence check · Associate each expected poll response with a distinct fresh event. · uncatalogued

**Authored · used**

- Correlate a request with a fresh application event · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · Evidence check · exercise EX-03 · activity retest · check · apply · unknown · Match a fresh event · Verify the poll and viewer restriction separately. · labs/lab-04/lab/exercises/exercise-03/exercise.ncl · Evidence check · uncatalogued

### Item 110

Directory path containment

**Planned · used**

- Directory path containment · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · assume · apply · guided · Labelled diagram with two writes. · lectures/lecture-03/session.ncl · layers.task · Determine whether each write is inside the mounted directory. · uncatalogued

**Authored · unused**

### Item 111

Distinguish checkout state from the running build

**Planned · unused**

**Authored · used**

- Distinguish checkout state from the running build · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · explain · unknown · Distinguish merged code from serving code · Old staging build explicitly specified. · labs/lab-02/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued
- Distinguish checkout state from the running build · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Evidence check · exercise EX-04 · timing unknown · check · explain · unknown · Explain stale results after merge · Show running revisions before and after deployment. · labs/lab-02/lab/exercises/exercise-04/exercise.ncl · Evidence check · uncatalogued

### Item 112

Distinguish executed checks, skips and setup failures

**Planned · used**

- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · CI evidence · introduce · explain · unknown · Explain what a CI run establishes · Planned explanation only. · design/curriculum/weeks.md#L75 · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 2 · timing quiz-start · check · recognize · independent · Identify the tested revision · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 2 · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · PLAN-08/lecture · introduce · unknown · unknown · PLAN-08/lecture · form unspecified · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Week 8 boundary · timing week-end · check · apply · unknown · Select the strongest supported CI claim · Use executed checks and name a concrete untested case. · design/plans/plan/PLAN-08/plan.ncl · check · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · software-project · 2026 release acceptance · timing unknown · practise · apply · unknown · Verify protected-branch CI evidence · Run links, reports and documented exceptions required. · external/swp_26/Assignment_04.md#L223-L227 · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · quiz · QUIZ-09 check 1 · timing quiz-start · check · apply · independent · Determine which journeys ran · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-09.ncl · check 1 · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 5 · timing quiz-start · check · apply · independent · Identify the journeys executed by CI · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 5 · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued

**Authored · used**

- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Report the tested revision and behavior · Record both destinations.
  Workflow contents unavailable. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Evidence check · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Evidence check · exercise EX-01 · timing unknown · check · recognize · unknown · Match local revision to workflow commit · Record the baseline voting result before edits.
  No job diagnosis sampled. · labs/lab-08/lab/exercises/exercise-01/exercise.ncl · Evidence check · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- CMP:interpret-ci-run → Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Map workflow steps to the requirement · Green run and matching source specified. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise · → Distinguish executed checks, skips and setup failures · recognize · A conclusion about which checks ran depends on distinguishing a test result from unavailable evidence. · design/competencies/cmp/interpret-ci-run.md#L12-L18 · uncatalogued
- Distinguish executed checks, skips and setup failures · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · recognize · unknown · Identify an assertion failure · A setup error would not show that the changed check detected the fault. · labs/lab-08/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 113

Distinguish missing telemetry from an absent request

**Planned · unused**

**Authored · used**

- Distinguish missing telemetry from an absent request · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-02 · timing unknown · check · explain · unknown · Bound the conclusion from an empty search · No fallback procedure in the prompt. · labs/lab-09/lab/exercises/exercise-02/exercise.ncl · Evidence check · uncatalogued

### Item 114

Distinguish the original commit from a copy label

**Planned · unused**

**Authored · used**

- Distinguish the original commit from a copy label · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Run labels · exercise EX-02 · timing unknown · assume · explain · unknown · Identify the tested state · REVISION uses the copy name during startup. · labs/lab-10/lab/setup.md#L16-L26 · uncatalogued

### Item 115

Equivalent starting state for independent patch trials

**Planned · unused**

**Authored · used**

- Equivalent starting state for independent patch trials · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · procedure · unknown · Restore the fixture for each patch and direction · Fresh fixtures required.
  No reset command. · labs/lab-08/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 116

Executable lookup on PATH

**Planned · used**

- [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Missing tool · exercise EX-01 · timing unknown · demonstrate · explain · guided · Locate the selected executable · Contrast a fresh terminal with the project shell. · design/curriculum/weeks.md#L74
- Executable lookup on PATH · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Week 1 boundary · timing week-end · check · procedure · guided · Locate the selected executable · TA requests a fresh terminal.
  Project instructions allowed. · design/delivery/lab-lifecycle.md#L35-L44 · uncatalogued

**Authored · used**

- Executable lookup on PATH · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · procedure · unknown · Locate the selected executable · Python named, lookup command absent. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 117

Execute a self-selected check on the changed case

**Planned · used**

- Execute a self-selected check on the changed case · **unknown** · unknown / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · 2–4 min · execute · timing week-end · check · changed-case · independent · Run the chosen check · Tool choice is open.
  No particular debugger, SQL client or workflow is required. · design/assessment/exam.md#L70-L71 · uncatalogued

**Authored · unused**

### Item 118

Filter rows before grouping and counting by choice

**Planned · unused**

**Authored · used**

- [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · group · activity group · operation OP@PLAN-07//ACT:group//group-before-after · demonstrate · procedure · guided · Count current choices within a poll · Filtered SQL grouped by choice. · lectures/lecture-07/count.sql#L1-L6
- Filter rows before grouping and counting by choice · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · compare · exercise EX-03 · activity compare · operation OP@LAB-07//EX-03//ACT:compare//group-filtered-choices · assume · apply · guided · Supplied query and filter. · labs/lab-07/lab/exercises/exercise-03/README.md#replay-the-counts · Identify the extra row from poll 18. · uncatalogued

### Item 119

Follow calls from an entry point to the responsible operation

**Planned · used**

- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · PLAN-05/lecture · introduce · unknown · unknown · PLAN-05/lecture · form unspecified · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · PLAN-06/lecture · introduce · unknown · unknown · PLAN-06/lecture · form unspecified · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · quiz · QUIZ-07 check 2 · timing quiz-start · check · apply · independent · Choose a caller argument inspection point · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-07.ncl · check 2 · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · EX@LAB-07//EX-02 · exercise EX-02 · timing entry · assume · unknown · unknown · EX@LAB-07//EX-02 · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · ACT@LAB-07//EX-02//inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · unknown · unknown · ACT@LAB-07//EX-02//inspect · proficiency unresolved · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued

**Authored · used**

- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Locate the ownership comparison · Fix supplied.
  Inspection comes first. · labs/lab-05/lab/exercises/exercise-03/exercise.ncl · Draft exercise · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · unknown · Match the switch to its HTTP handler · Faulty revision and matching staging fixture specified. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Draft exercise · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · inspect · exercise EX-02 · activity inspect · operation OP@LAB-07//EX-02//ACT:inspect//locate-handler · assume · apply · independent · Before help.
  Record the last step completed alone. · labs/lab-07/backend/presentation/http.py#L115-L123 · Match the POST and concrete poll path to the parameterized vote handler. · proficiency unresolved · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//trace-handler-write · practise · apply · guided · Find the vote write · Optional route through Polls.vote to save_vote. · labs/lab-07/lab/hints.md#trace-the-code · proficiency unresolved · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued
- CMP:locate-code → Follow calls from an entry point to the responsible operation · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · page · exercise EX-02 · activity page · operation OP@LAB-07//EX-02//ACT:page//follow-results-handler · assume · apply · guided · Trace the results call with hints available. · labs/lab-07/backend/application/use_cases.py#L51-L53 · Separate repository selection from tally allocation. · proficiency unresolved · → Follow calls from an entry point to the responsible operation · apply · Finding the decision requires distinguishing code that forwards an input from code that acts on it. · design/competencies/cmp/locate-code.md#L12-L18 · uncatalogued

### Item 120

Identify the counting unit and group its records by ID

**Planned · used**

- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · ACT@PLAN-07//group · activity group · introduce · unknown · unknown · ACT@PLAN-07//group · form unspecified · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · quiz · QUIZ-08 check 2 · timing quiz-start · check · apply · independent · Compute per-choice counts after a switch · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-08.ncl · check 2 · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · PLAN-09/lecture · introduce · unknown · unknown · PLAN-09/lecture · form unspecified · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lecture · One attempt versus frequency · assume · recognize · unknown · Distinguish repeated events from separate requests · Needed to compare logs, dashboard and trace. · lectures/lecture-09/session.ncl · focus · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Week 9 boundary · timing week-end · check · explain · unknown · Explain the deduplicated failure count · No query authoring specified. · design/plans/plan/PLAN-09/plan.ncl · check · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 2 · timing quiz-start · check · apply · independent · Count distinct failed requests · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 2 · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · quiz · QUIZ-10 check 3 · timing quiz-start · check · explain · independent · Explain dashboard and log disagreement · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-10.ncl · check 3 · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued

**Authored · used**

- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · guided · Align dashboard and event filters · Interval and poll specified.
  Snapshots referenced. · labs/lab-09/lab/exercises/exercise-03/exercise.ncl · Draft exercise · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued
- Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · guided · Group error records by request ID · Compare grouped records with final client outcomes. · labs/lab-09/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued
- CMP:reconcile-metric → Identify the counting unit and group its records by ID · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-03 · timing unknown · check · explain · unknown · Explain distinct failures versus error records · Report both counts.
  No actual snapshot supplied. · labs/lab-09/lab/exercises/exercise-03/exercise.ncl · Evidence check · → Identify the counting unit and group its records by ID · apply · Recomputing an aggregate requires identifying what each record represents and which records belong to one counted entity. · design/competencies/cmp/reconcile-metric.md#L12-L18 · uncatalogued

### Item 121

Interpret response status under the supplied API contract

**Planned · unused**

**Authored · used**

- Interpret response status under the supplied API contract · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · explain · unknown · Interpret sign-in evidence · Contract referenced without response examples. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 122

Interpret vote response status against the API contract

**Planned · unused**

**Authored · used**

- Interpret vote response status against the API contract · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-02 · timing unknown · check · apply · unknown · Compare returned status with the contract · No status code specified in the draft. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Evidence check · uncatalogued

### Item 123

Invoke the supplied authorization tests

**Planned · unused**

**Authored · used**

- Invoke the supplied authorization tests · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · procedure · unknown · Run the authorization tests · No runner invocation in the draft. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

### Item 124

Invoke unit and regression checks

**Planned · unused**

**Authored · used**

- Invoke unit and regression checks · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · procedure · unknown · Run both checks · No test invocation or assertions supplied. · labs/lab-06/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 125

Join on account identity rather than display name

**Planned · unused**

**Authored · used**

- Join on account identity rather than display name · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lecture · lookup · activity lookup · operation OP@PLAN-07//ACT:lookup//join-accounts · assume · recognize · guided · Supplied join with two matching display names. · lectures/lecture-07/join.sql#L1-L5 · Map voter_id to accounts.id to avoid confusing the two Sams. · uncatalogued

### Item 126

Keep poll and voter fixed across lookup probes

**Planned · used**

- Keep poll and voter fixed across lookup probes · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · baseline · exercise EX-01 · activity baseline · operation OP@LAB-03//EX-01//ACT:baseline//start-inspect-lookup · assume · recognize · guided · Seeded project, uptime probe and keyed lookup promised. · labs/lab-03/lab/exercises/exercise-01/exercise.ncl · baseline.task · Establish Ada’s A in poll 31 as the baseline. · uncatalogued
- Keep poll and voter fixed across lookup probes · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//replace-postgresql · assume · procedure · guided · Replacement command supplied after evidence capture. · labs/lab-03/lab/exercises/exercise-03/exercise.ncl · compare.operations replace-postgresql · Repeat the same lookup after readiness to isolate the effect of replacement. · uncatalogued
- Keep poll and voter fixed across lookup probes · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · assume · apply · guided · Repeat the source changes on staging with a fresh vote. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations save-and-replace-in-staging · Use poll 32 consistently on staging rather than comparing against the local poll 31 fixture. · uncatalogued

**Authored · unused**

### Item 127

Keep replay edits separate from the frozen submission

**Planned · used**

- Keep replay edits separate from the frozen submission · **unknown** · unknown / unknown · [W11](plans/plan/PLAN-11/README.md) · [limits](#plan-11) · exam · Before the individual slot · timing unknown · assume · procedure · unknown · Isolate the replay workspace · No fixed pre-session deadline or student provisioning procedure. · design/plans/plan/PLAN-11/plan.ncl · software-requirements · uncatalogued

**Authored · unused**

### Item 128

Lab-specific resource retention policy

**Planned · used**

- Lab-specific resource retention policy · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//explain-retained-state · assume · explain · guided · Explain automatic cleanup only. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations explain-retained-state · Volume persistence alone cannot predict what the deployment script removes. · uncatalogued

**Authored · unused**

### Item 129

Map service logs to the stalled component

**Planned · used**

- Map service logs to the stalled component · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · recover · exercise EX-02 · activity recover · operation OP@LAB-03//EX-02//ACT:recover//restart-hung-app · assume · apply · guided · Project listing and logs supplied.
  Students choose the service. · labs/lab-03/lab/exercises/exercise-02/exercise.ncl · recover.decisions · Target only the application because the timeout alone does not locate the failure. · uncatalogued

**Authored · unused**

### Item 130

Match a results link destination to its poll ID

**Planned · unused**

**Authored · used**

- Match a results link destination to its poll ID · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · apply · unknown · Identify the wrong destination · Compare both links before tracing history. · labs/lab-02/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued
- Match a results link destination to its poll ID · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-03 · timing unknown · practise · apply · unknown · Test both destinations locally · Both expected targets supplied. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 131

Match response ID to application event

**Planned · used**

- Match response ID to application event · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Week 5 boundary · timing week-end · practise · apply · guided · Match the response to its event · Planned browser and documented API comparison with the same identity. · design/curriculum/weeks.md#L78 · uncatalogued

**Authored · used**

- Match response ID to application event · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lab · Draft exercise · exercise EX-02 · timing unknown · practise · apply · guided · Match the response to its event · Use the response ID. · labs/lab-05/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 132

Match response ID to the request log

**Planned · used**

- Match response ID to the request log · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · CHECK@LAB-07//EX-01//baseline-check · exercise EX-01 · check CHECK@LAB-07//EX-01//baseline-check · check · procedure · guided · Match the reload and revision · Startup label and draft polls only. · labs/lab-07/lab/exercises/exercise-01/README.md#evidence-check · uncatalogued

**Authored · used**

- Match response ID to the request log · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · start · exercise EX-01 · activity start · operation OP@LAB-07//EX-01//ACT:start//reload-and-match · assume · procedure · guided · Response header and log fields named. · labs/lab-07/lab/exercises/exercise-01/README.md#evidence-check · Verify the event belongs to the reload before comparing revision labels. · uncatalogued
- Match response ID to the request log · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · join · exercise EX-02 · activity join · operation OP@LAB-07//EX-02//ACT:join//match-request-id · assume · apply · guided · Optional header lookup hint. · labs/lab-07/lab/hints.md#match-one-request · The request ID identifies the exchange.
  Poll and voter identify storage. · uncatalogued

### Item 133

Match revision identifiers across artifacts

**Planned · used**

- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · PLAN-02/lecture · introduce · unknown · unknown · PLAN-02/lecture · form unspecified · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Week 2 boundary · timing week-end · check · apply · unknown · Compare staging with main and replay both links · Show merged change and explain stale page.
  Workflow supplied. · design/plans/plan/PLAN-02/plan.ncl · check, limit · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 3 · timing quiz-start · check · apply · independent · Compare deployed and merged revisions · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 3 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · quiz · QUIZ-03 check 4 · timing quiz-start · check · apply · independent · Select a check covering both deployed links · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-03.ncl · check 4 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · EX@LAB-03//EX-04 · exercise EX-04 · timing entry · assume · unknown · unknown · EX@LAB-03//EX-04 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//deploy-patch · assume · apply · unknown · Staging procedure provided. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations deploy-patch · Verify the serving revision before attributing persistence to the patch. · proficiency unresolved · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · EX@LAB-04//EX-03 · exercise EX-03 · timing entry · assume · unknown · unknown · EX@LAB-04//EX-03 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · ACT@LAB-04//EX-03//retest · exercise EX-03 · activity retest · operation OP@LAB-04//EX-03//ACT:retest//redeploy-and-compare · assume · unknown · unknown · ACT@LAB-04//EX-03//retest · proficiency unresolved · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · software-project · Sprint release · timing unknown · practise · apply · unknown · Make the released increment accessible to the customer and TA · Agreed access method allowed.
  One laptop check cannot establish continued availability. · external/swp_26/Assignment_04.md#L233-L244 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · quiz · QUIZ-05 check 3 · timing quiz-start · check · apply · independent · Match a staging response to its build · Printed choices under design/assessment/assessment.md#L166-L178.
  No tool execution. · assessment/quizzes/quiz/QUIZ-05.ncl · check 3 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · software-project · 2026 customer access · timing unknown · practise · apply · unknown · Provide customer and TA access to the increment · No owner-only poll rule specified. · external/swp_26/Assignment_05.md#L279 · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued

**Authored · used**

- Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Evidence check · exercise EX-01 · timing unknown · check · recognize · unknown · Record the checkout revision · Also record both poll IDs before editing. · labs/lab-02/lab/exercises/exercise-01/exercise.ncl · Evidence check · uncatalogued
- Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · recognize · unknown · Identify the revision attached to the CI run · The PR alone does not identify what ran. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued
- CMP:verify-deployment → Match revision identifiers across artifacts · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-04 · timing unknown · practise · apply · unknown · Compare staging with main and replay both links · Prepared mismatch.
  No deployment steps in draft. · labs/lab-02/lab/exercises/exercise-04/exercise.ncl · Draft exercise · → Match revision identifiers across artifacts · apply · Verifying the serving build requires matching its identifier to the intended revision even when behavior looks correct. · design/competencies/cmp/verify-deployment.md#L12-L19 · uncatalogued

### Item 134

Mount source, destination and write path

**Planned · used**

- [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · layers · activity layers · operation OP@PLAN-03//ACT:layers//trace-writes · demonstrate · apply · guided · Trace writes on either side of a mount · Labelled paths and destinations. · lectures/lecture-03/session.ncl · layers.task
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · PLAN-03/lecture · introduce · unknown · unknown · PLAN-03/lecture · form unspecified · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · predict-storage · activity predict-storage · operation OP@PLAN-03//ACT:predict-storage//mark-surviving-records · assume · apply · guided · Two paths, one volume and a replacement. · lectures/lecture-03/session.ncl · predict-storage.results · Predict the mounted write separately from the discarded layer. · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · ACT@PLAN-03//predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · unknown · guided · Ask what evidence would distinguish a disconnected volume from deletion. · ACT@PLAN-03//predict-source · knowledge apply · changed case · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//compare-mount · assume · apply · guided · Compare the mount and data directory. · labs/lab-03/lab/exercises/exercise-03/exercise.ncl · compare.operations compare-mount · Explain why a mount at /backup misses writes under /data. · uncatalogued
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · unknown · guided · Provide the staging procedure.
  Compare mount source and destination before and after replacement.
  The patch cannot restore discarded data. · ACT@LAB-03//EX-04//repair · knowledge apply · changed case · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-locally-and-replace · practise · apply · guided · Compare original and empty volumes · Reattach the original and check each replacement. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · repair.operations save-locally-and-replace · uncatalogued
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · ACT@LAB-03//EX-04//repair · exercise EX-04 · activity repair · operation OP@LAB-03//EX-04//ACT:repair//save-and-replace-in-staging · practise · unknown · guided · ACT@LAB-03//EX-04//repair · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- PRIN@TOPIC:containers/storage//replacement-reuses-mounted-data → Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · assessment · CHECK@LAB-03//EX-04//mount-demo · check CHECK@LAB-03//EX-04//mount-demo · check · unknown · guided · Supply the inspection command and record the prediction before hints. · CHECK@LAB-03//EX-04//mount-demo · knowledge apply, explain · changed case · → Mount source, destination and write path · explain · A repeated destination alone cannot identify the retained source.
  A named volume and a host directory are alternatives. · wiki/containers/storage.md#replacement-reuses-mounted-data · uncatalogued
- Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Changed source · exercise EX-04 · check CHECK@LAB-03//EX-04//mount-demo · check · changed-case · guided · Predict visibility with another empty volume at /data · Prediction before hints.
  Supplied inspection command leaves probe choice untested. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · mount-demo.evidence, limit · uncatalogued

**Authored · used**

- Mount source, destination and write path · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Evidence check · exercise EX-04 · activity repair · check · apply · unknown · Show volume identity and vote after each change · Also explain cleanup. · labs/lab-03/lab/exercises/exercise-04/exercise.ncl · Evidence check · uncatalogued

### Item 135

Pinned image versus local build

**Planned · used**

- Pinned image versus local build · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · Source versus pinned image · practise · explain · unknown · Compare build time and divergence from CI · Focus statement only. · lectures/lecture-04/session.ncl · focus · uncatalogued

**Authored · unused**

### Item 136

Protected branch approval rules

**Planned · used**

- Protected branch approval rules · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lecture · Direct push comparison · practise · explain · unknown · Compare review visibility and partner dependence · Same change in both workflows. · lectures/lecture-02/session.ncl · focus · uncatalogued

**Authored · used**

- Protected branch approval rules · **unknown** · unknown / unknown · [W2](plans/plan/PLAN-02/README.md) · [limits](#plan-02) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · recognize · unknown · Inspect protection on main · Rule configuration absent from draft. · labs/lab-02/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 137

Python dictionary lookup and replacement by voter key

**Planned · used**

- Python dictionary lookup and replacement by voter key · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lecture · Opening demonstration · assume · apply · unknown · Trace the changed voter entry · Prediction precedes the proposed walkthrough. · design/curriculum/weeks.md#L25-L34 · uncatalogued

**Authored · used**

- Python dictionary lookup and replacement by voter key · **unknown** · unknown / unknown · [W1](plans/plan/PLAN-01/README.md) · [limits](#plan-01) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · apply · unknown · Trace the changed voter entry · Needed to relate output to the update. · labs/lab-01/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 138

Reassess engineering tradeoffs after constraints change

**Planned · used**

- Reassess engineering tradeoffs after constraints change · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · lecture · Incident review · practise · changed-case · unknown · Explain the lost benefit and remaining cost · Incident and alternatives unspecified. · lectures/lecture-10/session.ncl · focus · uncatalogued

**Authored · unused**

### Item 139

Reset to identical faulty code between candidates

**Planned · unused**

**Authored · used**

- Reset to identical faulty code between candidates · **unknown** · unknown / unknown · [W7](plans/plan/PLAN-07/README.md) · [limits](#plan-07) · lab · judge · exercise EX-04 · activity judge · operation OP@LAB-07//EX-04//ACT:judge//run-both-functions · assume · procedure · guided · Check both candidates separately. · labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check · Reverse each candidate before trying the other on the same inputs. · uncatalogued

### Item 140

Restore equivalent poll and voter state between trials

**Planned · unused**

**Authored · used**

- Restore equivalent poll and voter state between trials · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-03 · timing unknown · assume · procedure · unknown · Restore the seed after capturing the failure · Keep the open poll and original choice fixed. · labs/lab-06/lab/exercises/exercise-03/exercise.ncl · Draft exercise · uncatalogued

### Item 141

Restore the same faulty revision and seed without losing evidence

**Planned · unused**

**Authored · used**

- Restore the same faulty revision and seed without losing evidence · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Case reset · exercise EX-03 · timing unknown · practise · procedure · guided · Save observations and reset votes and poll states · Supplied psql transaction retains logs and edits. · labs/lab-10/lab/setup.md#run-the-cases · uncatalogued
- Restore the same faulty revision and seed without losing evidence · **unknown** · unknown / unknown · [W10](plans/plan/PLAN-10/README.md) · [limits](#plan-10) · exam · Separate trials · exercise EX-04 · timing unknown · assume · procedure · guided · Apply each candidate to its own faulty baseline · Stop, reset and rebuild instructions supplied.
  Preserve evidence. · labs/lab-10/lab/setup.md#compare-repairs · uncatalogued

### Item 142

Reverse proxy route to an upstream service

**Planned · used**

- Reverse proxy route to an upstream service · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lecture · Laptop path · practise · explain · unknown · Trace the request through Caddy · No ordered lecture activities. · lectures/lecture-04/session.ncl · focus · uncatalogued
- Reverse proxy route to an upstream service · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//inspect-publication-route · assume · explain · unknown · Inspection assumed.
  The diagram is supplied. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.operations inspect-publication-route · Separate Caddy forwarding from the publication that admits a connection. · uncatalogued

**Authored · unused**

### Item 143

SSH local forwarding endpoints

**Planned · used**

- SSH local forwarding endpoints · **unknown** · unknown / unknown · [W4](plans/plan/PLAN-04/README.md) · [limits](#plan-04) · lab · probe · exercise EX-02 · activity probe · operation OP@LAB-04//EX-02//ACT:probe//check-viewer-binding · assume · procedure · guided · Prepared filtered viewer and tunnel. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · probe.operations check-viewer-binding · Reach the private viewer through SSH without forwarding the application test. · uncatalogued

**Authored · unused**

### Item 144

Select the deployment, poll and observation window

**Planned · unused**

**Authored · used**

- Select the deployment, poll and observation window · **unknown** · unknown / unknown · [W9](plans/plan/PLAN-09/README.md) · [limits](#plan-09) · lab · Evidence check · exercise EX-01 · timing unknown · check · procedure · unknown · Verify host, poll ID and time range · Before the two requests. · labs/lab-09/lab/exercises/exercise-01/exercise.ncl · Evidence check · uncatalogued

### Item 145

Separate an HTTP handler from a service rule

**Planned · used**

- Separate an HTTP handler from a service rule · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lecture · Inline comparison · practise · explain · unknown · Compare isolation and tracing cost · Focus only.
  No demonstration sequence. · lectures/lecture-06/session.ncl · focus · uncatalogued

**Authored · unused**

### Item 146

Signed token expiry versus central revocation

**Planned · used**

- Signed token expiry versus central revocation · **unknown** · unknown / unknown · [W5](plans/plan/PLAN-05/README.md) · [limits](#plan-05) · lecture · Revocation comparison · practise · explain · unknown · Compare revocation before expiry · Focus only.
  No implementation required. · lectures/lecture-05/session.ncl · focus · uncatalogued

**Authored · unused**

### Item 147

Static findings versus observed runtime behavior

**Planned · used**

- Static findings versus observed runtime behavior · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · Evidence types · practise · explain · unknown · Contrast static and dynamic evidence · Planned coverage comparison.
  No worked report. · design/curriculum/weeks.md#L81 · uncatalogued

**Authored · used**

- Static findings versus observed runtime behavior · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lab · Draft exercise · exercise EX-02 · timing unknown · assume · explain · unknown · Interpret static reports against the voting requirement · Reports referenced without contents. · labs/lab-08/lab/exercises/exercise-02/exercise.ncl · Draft exercise · uncatalogued

### Item 148

Successful empty lookup versus unavailable storage

**Planned · used**

- Successful empty lookup versus unavailable storage · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lecture · predict-source · activity predict-source · operation OP@PLAN-03//ACT:predict-source//compare-lookups · practise · apply · guided · Separate an empty result from service failure · Printed lookup outcomes. · lectures/lecture-03/session.ncl · predict-source.task · uncatalogued
- Successful empty lookup versus unavailable storage · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · compare · exercise EX-03 · activity compare · operation OP@LAB-03//EX-03//ACT:compare//run-unavailable-control · assume · apply · guided · Unavailable-storage control for the same key. · labs/lab-03/lab/exercises/exercise-03/exercise.ncl · compare.operations run-unavailable-control · A failed query cannot establish absence. · uncatalogued

**Authored · used**

- Successful empty lookup versus unavailable storage · **unknown** · unknown / unknown · [W3](plans/plan/PLAN-03/README.md) · [limits](#plan-03) · lab · Evidence check · exercise EX-03 · activity compare · check · apply · unknown · Distinguish failed and empty queries · Compare IDs, lookups and the write path. · labs/lab-03/lab/exercises/exercise-03/exercise.ncl · Evidence check · uncatalogued

### Item 149

Test boundaries from isolated rule to browser journey

**Planned · used**

- Test boundaries from isolated rule to browser journey · **unknown** · unknown / unknown · [W8](plans/plan/PLAN-08/README.md) · [limits](#plan-08) · lecture · Unit versus browser · practise · explain · unknown · Compare which failures each check can reveal · Only a focus statement.
  Rendering and integration are named. · lectures/lecture-08/session.ncl · focus · uncatalogued

**Authored · unused**

### Item 150

Trace the value that selects a branch

**Planned · used**

- Trace the value that selects a branch · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Week 6 boundary · timing week-end · check · explain · unknown · Identify the branch-selecting value · Second request.
  No guarantee of independent probe choice. · design/plans/plan/PLAN-06/plan.ncl · check · uncatalogued

**Authored · used**

- Trace the value that selects a branch · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Evidence check · exercise EX-02 · timing unknown · check · explain · unknown · Identify the branch-selecting value · Open poll with Ana switching from A to B. · labs/lab-06/lab/exercises/exercise-02/exercise.ncl · Evidence check · uncatalogued
- Trace the value that selects a branch · **unknown** · unknown / unknown · [W6](plans/plan/PLAN-06/README.md) · [limits](#plan-06) · lab · Draft exercise · exercise EX-04 · timing unknown · assume · apply · unknown · Change the closed-poll decision · Introduce a small defect in a reset local copy. · labs/lab-06/lab/exercises/exercise-04/exercise.ncl · Draft exercise · uncatalogued

## Weekly limits

### PLAN-01

[Review source](plans/plan/PLAN-01/coverage.ncl)

- authored · unavailable · lab · Week 1 boundary · timing week-end · Lecture and reading · Only a focus statement.
  No walkthrough or assigned passage with a completion deadline.
  The proposed platform checklist does not establish reading completion. · lectures/lecture-01/session.ncl · focus
- authored · partial · lab · Week 1 boundary · timing week-end · Lab prompts · Draft instructions and evidence prompts exist.
  No operation IDs establish within-exercise order. · labs/lab-01/README.md · exercises 1–3
- authored · unavailable · lab · Week 1 boundary · timing week-end · Starter and commands · No implementation, platform commands, counter, smoke assertions, readiness script or review patch to inspect. · design/plans/plan/PLAN-01/brief.md · EX@LAB-01//EX-01–03
- planned · partial · lab · Week 1 boundary · timing week-end · Individual setup · Proposed tool lookup and shell versus daemon diagnosis.
  No scheduled changed-case check or proof of individual success from a partner run. · design/delivery/lab-lifecycle.md#L35-L44
- planned · complete · lab · Week 1 boundary · timing week-end · Opening quiz · No quiz in session 1.
  Quiz 1 opens session 2. · design/assessment/assessment.md#L168-L177
- planned · partial · lab · Week 1 boundary · timing week-end · Later quiz demands · Revision recognition, checkout command selection, clean-run evidence, input prediction and file selection.
  Guided checkout and a fixed patch leave selection practice uncertain.
  Blueprint only. · assessment/quizzes/quiz/QUIZ-02.ncl · checks 1–5
- planned · partial · lab · Week 1 boundary · timing week-end · Later revision recall · Session 3 revisits log recognition.
  Neither later quiz is a Week 1 event. · assessment/quizzes/quiz/QUIZ-03.ncl · check 5
- authored · partial · lab · Week 1 boundary · timing week-end · Exam transfer · Defense requires prediction on changed input before execution.
  Repeating the same switch does not demonstrate transfer.
  No fixed Week 1 setup item identified. · assessment/exam.md#L42
- planned · partial · lab · Week 1 boundary · timing week-end · Project transfer · Historical expectations only.
  No incoming diagnostic or confirmed 2027 requirement. · design/curriculum/swp-evidence.md · Weeks 2–3
- assumptions · Prior C and Java programming experience · Running Java programs is expected background.
  No Python fluency or measured setup proficiency follows. · design/curriculum/overview.md#L179-L185

### PLAN-02

[Review source](plans/plan/PLAN-02/coverage.ncl)

- planned · partial · quiz · QUIZ-02 · timing quiz-start · Opening quiz · Week 1 only.
  Guided checkout and a supplied patch leave command, evidence and file selection practice uncertain.
  Week 2 teaching comes later. · design/assessment/assessment.md#L166-L178
- authored · unavailable · quiz · QUIZ-02 · timing quiz-start · Question evidence · Blueprint only.
  Actual stimuli, distractors and changed-case demands unavailable. · assessment/quizzes/quiz/QUIZ-02.ncl · checks 1–5
- authored · unavailable · lab · Week 2 boundary · timing week-end · Lecture and reading · No worked lecture or assigned passage with a deadline identified.
  No teaching credit for wiki availability. · lectures/lecture-02/session.ncl · focus
- authored · partial · lab · Week 2 boundary · timing week-end · Lab prompts · Draft prompts and evidence checks only.
  Timing within activities is unresolved. · labs/lab-02/README.md · exercises 1–4
- authored · unavailable · lab · Week 2 boundary · timing week-end · Starter, commands and checks · No application, branch history, tally test, CI workflow, deployment script or running build to inspect.
  Integration commands are proposals. · labs/lab-02/lab/lab.ncl · software-requirements
- planned · partial · lab · Week 2 boundary · timing week-end · Session 3 transfer · Diff selection, tested revision, build comparison and two-link check selection.
  Following prescribed links leaves independent check selection uncertain. · assessment/quizzes/quiz/QUIZ-03.ncl · checks 1–4
- planned · partial · lab · Week 2 boundary · timing week-end · Session 4 recall · Smallest reviewable diff revisited.
  No Week 2 quiz credit. · assessment/quizzes/quiz/QUIZ-04.ncl · check 5
- planned · partial · lab · Week 2 boundary · timing week-end · Exam transfer · Compare patches from a common state and submit a retrievable revision.
  No fixed merged-link case identified in assessment/exam.md · candidate cases. · design/assessment/exam.md#L32-L47
- planned · partial · lab · Week 2 boundary · timing week-end · Participation · Blocked-merge quiz proposed without a session.
  SWP expectations are historical and supply no entry diagnostic. · design/delivery/collaboration.md#L47-L56
- assumptions · CMP:run-known-revision · Week 1 setup precedes local startup.
  Partner-assisted success does not verify individual readiness or revision selection. · design/plans/plan/PLAN-02/plan.ncl · requires (setup), lab

### PLAN-03

[Review source](plans/plan/PLAN-03/coverage.ncl)

- planned · partial · quiz · QUIZ-03 · timing quiz-start · Opening quiz · Four Week 2 demands and Week 1 revision recall.
  Earlier prescribed link checks leave independent selection uncertain. · assessment/quizzes/quiz/QUIZ-03.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-03 · timing quiz-start · Quiz items · Coverage table only.
  Actual questions and alternatives unavailable. · assessment/quizzes/quiz/QUIZ-03.md · Draft coverage
- authored · partial · lab · Week 3 boundary · timing week-end · Lecture · Schedule describes a timeline, diagrams and transcripts.
  Separate presentation materials unavailable. · lectures/lecture-03/session.ncl · isolate through predict-source
- authored · partial · lab · Week 3 boundary · timing week-end · Reading · Student reading identified without a completion point.
  No earlier teaching credit. · design/plans/containers.md#L3-L4
- authored · partial · lab · Week 3 boundary · timing week-end · Storage passage · Explains layers, volume reuse and bind mounts.
  Examples require comparing paths and IDs. · wiki/containers/storage.md#L5-L70
- authored · partial · lab · Week 3 boundary · timing week-end · Worked investigation · Greenhouse example compares sources at one destination and introduces a two-part lookup key.
  No scheduled deadline. · wiki/examples/data-loss-after-redeployment.md#L8-L32
- planned · partial · lab · Week 3 boundary · timing week-end · Transfer · The changed host directory asks about a bind mount.
  Named-volume practice alone cannot establish familiarity with host paths. · design/plans/containers.md#worked-example
- authored · unavailable · lab · Week 3 boundary · timing week-end · Pilot implementation · No runnable fixture, patch or keyed lookup in the lab.
  Exit codes, failure control and replacement command remain open. · labs/lab-03/lab/lab.ncl · software-requirements
- authored · partial · lab · Week 3 boundary · timing week-end · Lab prompts · Project listing command present.
  Draft checks across four exercises do not establish executable probe behavior. · labs/lab-03/lab/exercises/exercise-01/exercise.ncl · Draft exercise
- planned · partial · lab · Week 3 boundary · timing week-end · Session 4 · Survival, query selection, mount diagnosis and safe recovery.
  Running a supplied lookup leaves independent query selection uncertain. · assessment/quizzes/quiz/QUIZ-04.ncl · checks 1–4
- planned · partial · lab · Week 3 boundary · timing week-end · Session 5 · Replacement prediction revisited. · assessment/quizzes/quiz/QUIZ-05.ncl · check 5
- planned · partial · lab · Week 3 boundary · timing week-end · Candidate exam transfer · Distinguish a staging path issue from a connection change.
  No confirmed container-specific item. · assessment/exam.md#L30
- planned · partial · lab · Week 3 boundary · timing week-end · Software Project · Historical configuration documentation requirement.
  No Docker mandate or incoming proficiency established. · external/swp_26/Assignment_05.md#L122-L124
- assumptions · CMP:prepare-change · Prior patch application, without evidence of independent patch design. · design/plans/plan/PLAN-03/plan.ncl · background
- assumptions · CMP:verify-deployment · Previous staging deployment expected.
  No individual diagnostic supplied. · design/plans/plan/PLAN-03/plan.ncl · background, requires

### PLAN-04

[Review source](plans/plan/PLAN-04/coverage.ncl)

- planned · partial · quiz · QUIZ-04 · timing quiz-start · Opening quiz · Four Week 3 storage demands and one Week 2 diff decision.
  Supplied probes leave independent query selection uncertain. · assessment/quizzes/quiz/QUIZ-04.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-04 · timing quiz-start · Quiz evidence · Blueprint only.
  No question stimuli or alternatives to inspect. · assessment/quizzes/quiz/QUIZ-04.md · Draft coverage
- authored · partial · lab · Week 4 boundary · timing week-end · Lecture · Scenario and intended coverage available.
  No slide sequence or worked lecture transcript. · lectures/lecture-04/session.ncl · problem, focus, introduce
- authored · partial · lab · Week 4 boundary · timing week-end · Reading · Student reading and example linked without a completion point.
  No prior teaching credit. · design/plans/networking.md#L3-L4
- authored · partial · lab · Week 4 boundary · timing week-end · Proxy and tunnel passages · Following the upstream requires URL components.
  Local forwarding requires distinguishing both loopback endpoints. · wiki/networking.md#L46-L78
- authored · partial · lab · Week 4 boundary · timing week-end · Worked investigation · Connection trace identifies a laptop proxy while the VM reaches its assigned IP.
  No guaranteed preparation before route-demo. · wiki/examples/unreachable-forecast.md#L7-L29
- planned · partial · lab · Week 4 boundary · timing week-end · Three-request comparison · Worked example includes the laptop-only variant.
  Timing relative to the practical check is unclear. · design/plans/networking.md#L20-L49
- planned · partial · lab · Week 4 boundary · timing week-end · Other proposals · Moving the client into a container and diagnosing port conflicts are proposed checks without scheduled prompts. · design/plans/networking.md#L54-L64
- authored · partial · lab · Week 4 boundary · timing week-end · Draft commands · Drafts specify probes and evidence.
  Host-labelled curl, deployment and build commands are promised without runnable lab invocations. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · capabilities.requests
- authored · unavailable · lab · Week 4 boundary · timing week-end · Starter and rehearsal · No running API, application events, embedded build ID or binding patch to inspect.
  VM smoke checks cannot verify laptop access. · labs/lab-04/lab/lab.ncl · software-requirements
- planned · partial · lab · Week 4 boundary · timing week-end · Session 5 · Trace the request, locate failure from two probes, match the build and distinguish binding from routing. · assessment/quizzes/quiz/QUIZ-05.ncl · checks 1–4
- planned · partial · lab · Week 4 boundary · timing week-end · Session 6 · Browser-to-service tracing recurs. · assessment/quizzes/quiz/QUIZ-06.ncl · check 5
- planned · partial · lab · Week 4 boundary · timing week-end · Defense transfer · Changed evidence requires matching the poll and request before tracing rendering.
  No fixed staging diagnosis established. · assessment/exam.md#L42-L46
- planned · partial · lab · Week 4 boundary · timing week-end · Release verification · Historical expectation only.
  No incoming proficiency or mandated network configuration inferred. · external/swp_26/Assignment_04.md#L233-L244
- assumptions · CMP:verify-deployment · Prior staging use and patch application expected.
  No individual verification supplied. · design/plans/plan/PLAN-04/plan.ncl · background
- assumptions · TOOL@TOPIC:containers/storage//docker-compose · Inspect a running container before interpreting its publication. · labs/lab-04/lab/exercises/exercise-02/exercise.ncl · Assume

### PLAN-05

[Review source](plans/plan/PLAN-05/coverage.ncl)

- planned · partial · quiz · QUIZ-05 · timing quiz-start · Opening quiz · Four Week 4 demands and one Week 3 prediction.
  Earlier three-request practice differs from diagnosis with two probes. · assessment/quizzes/quiz/QUIZ-05.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-05 · timing quiz-start · Quiz items · Blueprint only.
  Actual evidence and alternatives unavailable. · assessment/quizzes/quiz/QUIZ-05.md · Draft coverage
- authored · unavailable · lab · Week 5 boundary · timing week-end · Lecture · No walkthrough, code trace or slides beyond the session focus. · lectures/lecture-05/session.ncl · focus
- authored · partial · lab · Week 5 boundary · timing week-end · Browser reading · No completion deadline.
  The results-page example does not establish prior ownership practice. · design/plans/browser.md#L3-L4
- authored · partial · lab · Week 5 boundary · timing week-end · Network panel · Demonstrates isolating one exchange and checking fresh state.
  Requires identifying method, URL and payload. · wiki/browser.md#L20-L30
- authored · partial · lab · Week 5 boundary · timing week-end · Event correlation · Same-second requests require ID matching.
  No scheduled completion. · wiki/examples/wrong-temperature.md#L9-L22
- authored · partial · lab · Week 5 boundary · timing week-end · Security reading · Linked without a deadline.
  No prior teaching credit. · design/plans/security.md#L3-L4
- authored · partial · lab · Week 5 boundary · timing week-end · Ownership and session passage · Explains identity, resource permission and session expiry.
  Status interpretation requires the API contract. · wiki/access.md#L3-L46
- authored · partial · lab · Week 5 boundary · timing week-end · Download example · Separate signed-in clients and expected file contents matter even when status indicates success. · wiki/examples/wrong-file.md#L3-L16
- planned · partial · lab · Week 5 boundary · timing week-end · Worked comparison · Expired session and voter readback extend the draft.
  No scheduled order or guaranteed rehearsal. · design/plans/security.md#L8-L34
- authored · partial · lab · Week 5 boundary · timing week-end · Draft prompts · No activity IDs, API contract, runnable patch, debugger launch or authorization test command.
  The stack alone cannot establish pytest practice. · design/plans/plan/PLAN-05/brief.md · EX@LAB-05//EX-01–04
- authored · unavailable · lab · Week 5 boundary · timing week-end · Starter · Running sessions, close action and state lookup missing.
  Cannot verify the comparison. · design/delivery/full-pilot.md#L56-L58
- planned · partial · lab · Week 5 boundary · timing week-end · Fixture · Resettable poll, request IDs and events specified.
  Account provisioning excluded. · labs/lab-05/lab/lab.ncl · software-requirements
- planned · partial · lab · Week 5 boundary · timing week-end · Formative check · Changed request, breakpoint, value and caller.
  Timing unspecified.
  Guided participation cannot certify independent choice. · design/competencies/README.md#L236-L242
- planned · partial · lab · Week 5 boundary · timing week-end · Session 6 · Apply ownership, trace session, diagnose denial and select an excessive-access case.
  Prescribed actors leave case selection uncertain. · assessment/quizzes/quiz/QUIZ-06.ncl · checks 1–4
- planned · partial · lab · Week 5 boundary · timing week-end · Session 7 · Ownership application revisited. · assessment/quizzes/quiz/QUIZ-07.ncl · check 5
- planned · partial · lab · Week 5 boundary · timing week-end · Exam transfer · Candidate caller inspection uses a fresh vote.
  No fixed ownership item identified. · assessment/exam.md#L42-L47
- planned · partial · lab · Week 5 boundary · timing week-end · Software Project · Historical private evidence requirement.
  No incoming diagnostic. · external/swp_26/Assignment_04.md#L34
- assumptions · CMP:trace-behavior · Staging precedes this investigation.
  Prior request tracing does not establish session or ownership knowledge. · design/plans/plan/PLAN-05/plan.ncl · requires, limit

### PLAN-06

[Review source](plans/plan/PLAN-06/coverage.ncl)

- planned · partial · quiz · QUIZ-06 · timing quiz-start · Opening quiz · Four Week 5 decisions and one Week 4 trace.
  Prescribed teacher roles leave independent case selection uncertain. · assessment/quizzes/quiz/QUIZ-06.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-06 · timing quiz-start · Question evidence · Blueprint only.
  Actual prompts and alternatives unavailable. · assessment/quizzes/quiz/QUIZ-06.md · Draft coverage
- authored · unavailable · lab · Week 6 boundary · timing week-end · Lecture · Only a focus statement.
  No code walkthrough or ordered activities. · lectures/lecture-06/session.ncl · focus
- authored · partial · lab · Week 6 boundary · timing week-end · Student reading · No scheduled completion point identified.
  Linked passages receive no prior teaching credit. · design/plans/backend.md#L3-L4
- authored · partial · lab · Week 6 boundary · timing week-end · Debugger passage · Explains repeatable requests, frame selection and separate committed reads.
  Assumes route matching and target process identification. · wiki/backend.md#L3-L36
- authored · partial · lab · Week 6 boundary · timing week-end · Worked trace · Compare predicted and observed service values on a private replay with its own ID.
  Requires matching builds and inputs. · wiki/examples/wrong-temperature.md#L29-L42
- planned · partial · lab · Week 6 boundary · timing week-end · Local workflow · Proposed single-worker launch and staging log comparison use a count example.
  No confirmed Week 6 launch configuration. · design/plans/backend.md#L38-L55
- planned · partial · lab · Week 6 boundary · timing week-end · Transfer limit · Wrong-choice diagnosis is separate from the status decision.
  Its proposed branch cannot identify the Week 6 defect. · design/plans/backend.md#L63-L72
- authored · partial · lab · Week 6 boundary · timing week-end · Draft prompts · No implementation, API contract, patch, seed reset, test command or assertions.
  Exercise sections do not establish operation order. · design/plans/plan/PLAN-06/brief.md · EX@LAB-06//EX-01–04
- planned · partial · lab · Week 6 boundary · timing week-end · Starter requirements · Handler, staging events and resettable tests requested.
  Tool listing alone cannot establish pytest practice. · labs/lab-06/lab/lab.ncl · software-requirements
- authored · unavailable · lab · Week 6 boundary · timing week-end · Pilot · No executable handler or ID propagation in the pilot specification.
  Cross-environment correlation remains unverified. · design/delivery/full-pilot.md#L30-L33
- planned · partial · lab · Week 6 boundary · timing week-end · Formative check · Changed request and student breakpoint choice.
  Guided participation does not establish independent proficiency. · design/competencies/README.md#L236-L243
- planned · partial · lab · Week 6 boundary · timing week-end · Session 7 · Predict a branch, choose a caller inspection point, trace handler to service and identify the incorrect decision.
  Explicit prediction practice uncertain. · assessment/quizzes/quiz/QUIZ-07.ncl · checks 1–4
- planned · partial · lab · Week 6 boundary · timing week-end · Session 8 · Valid-vote branch prediction recurs. · assessment/quizzes/quiz/QUIZ-08.ncl · check 5
- planned · partial · lab · Week 6 boundary · timing week-end · Defense transfer · Candidate fresh-vote pause and caller inspection.
  No fixed status item identified. · assessment/exam.md#L42-L47
- planned · partial · lab · Week 6 boundary · timing week-end · Software Project · Historical maintenance and architecture expectations.
  No prior proficiency or Week 6 architecture authorship assumed. · design/plans/plan/PLAN-06/plan.ncl · swp, limit
- assumptions · TOOL@TOPIC:backend//python-debugger · Earlier caller inspection is requested.
  No diagnostic establishes unaided debugger setup or breakpoint choice. · labs/lab-05/lab/exercises/exercise-04/exercise.ncl · Draft exercise

### PLAN-07

[Review source](plans/plan/PLAN-07/coverage.ncl)

- planned · partial · quiz · QUIZ-07 · timing quiz-start · Opening quiz · Four Week 6 demands and Week 5 ownership.
  Reading a trace does not establish live stepping. · assessment/quizzes/quiz/QUIZ-07.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-07 · timing quiz-start · Quiz items · Blueprint only.
  Actual stimuli and alternatives unavailable. · assessment/quizzes/quiz/QUIZ-07.md · Draft coverage
- authored · partial · lab · Week 7 boundary · timing week-end · Reading · Prediction before exercise 2 proposed.
  No completion deadline for the linked passages. · design/plans/database.md#L3-L14
- authored · partial · lab · Week 7 boundary · timing week-end · Database passage · Keys, state and replacement require distinguishing identity and accepted order.
  No scheduled reading credit. · wiki/database.md#L5-L66
- authored · partial · lab · Week 7 boundary · timing week-end · Meal example · Correct total and wrong allocation require checking the passenger within the flight. · wiki/examples/meal-counts.md#L3-L15
- authored · partial · lab · Week 7 boundary · timing week-end · Lecture fixture · Two Sams and two polls.
  Standalone current_votes table differs from the app’s current_choices. · lectures/lecture-07/fixture.sql#L1-L10
- authored · partial · lab · Week 7 boundary · timing week-end · Correlation · Header and JSON event identify an exchange.
  No guarantee of unaided route discovery. · labs/lab-07/backend/presentation/http.py#L35-L46
- authored · partial · lab · Week 7 boundary · timing week-end · Working selection · Repository filters by poll before passing choices to the tally. · labs/lab-07/backend/infrastructure/postgres.py#L82-L87
- authored · partial · lab · Week 7 boundary · timing week-end · Working allocation · Both buckets start at zero.
  Increment by actual choice. · labs/lab-07/backend/domain/rules.py#L57-L61
- authored · partial · lab · Week 7 boundary · timing week-end · Acceptance rule · After closure include zero counts and only current votes from this poll. · labs/lab-07/docs/functional-requirements/fr/FR-005.md#behavior
- authored · partial · lab · Week 7 boundary · timing week-end · Replay fault · Unfiltered choices and assignment to A are separate defects. · labs/lab-07/lab/exercises/exercise-03/change.patch#L1-L17
- authored · partial · lab · Week 7 boundary · timing week-end · First repair · Restores selection only.
  Total can pass while the split fails. · labs/lab-07/lab/exercises/exercise-03/candidate-a.patch#L1-L9
- authored · partial · lab · Week 7 boundary · timing week-end · Candidate comparison · An even split for every pair agrees with the visible mixed case.
  Function tests exclude storage and routing. · labs/lab-07/lab/exercises/exercise-04/candidate-b.patch#L1-L12
- planned · partial · lab · Week 7 boundary · timing week-end · Defense pilot · Predict both repairs on changed evidence.
  Candidate cases do not establish the assigned exam task. · assessment/exam.md#L34-L45
- planned · partial · lab · Week 7 boundary · timing week-end · Grading boundary · Local replay and function checks cannot establish deployed behavior.
  Submitted checker and report workflow remain separate. · design/curriculum/week-7.md#L38-L49
- planned · partial · lab · Week 7 boundary · timing week-end · Session 8 · Select latest votes, count choices, explain a misleading total and choose a distinguishing input. · assessment/quizzes/quiz/QUIZ-08.ncl · checks 1–4
- planned · partial · lab · Week 7 boundary · timing week-end · Session 9 · Latest vote selection recurs. · assessment/quizzes/quiz/QUIZ-09.ncl · check 5
- planned · partial · lab · Week 7 boundary · timing week-end · Exam transfer · Independent patch comparison and adapted check required.
  Visible examples leave independent case design uncertain. · design/assessment/exam.md#L32-L40
- planned · partial · lab · Week 7 boundary · timing week-end · Software Project · Historical criteria must be observable and testable.
  No incoming proficiency established. · external/swp_26/Process_Requirements.md#L62-L70
- assumptions · CMP:trace-behavior · Prior request correlation and persistence practice expected. · design/plans/plan/PLAN-07/plan.ncl · background
- assumptions · CMP:locate-code · First attempt before hints.
  Week 6 asks for handler location without verifying unaided route matching. · design/curriculum/week-7.md#L18-L36

### PLAN-08

[Review source](plans/plan/PLAN-08/coverage.ncl)

- planned · partial · quiz · QUIZ-08 · timing quiz-start · Opening quiz · Four Week 7 actions and Week 6 branch prediction.
  Week 8 lecture and lab follow this check. · assessment/quizzes/quiz/QUIZ-08.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-08 · timing quiz-start · Quiz items · Blueprint only.
  Actual inputs and alternatives unavailable. · assessment/quizzes/quiz/QUIZ-08.md · Draft coverage
- authored · unavailable · lab · Week 8 boundary · timing week-end · Lecture · No slide sequence, workflow report or unit and browser demonstration beyond the focus. · lectures/lecture-08/session.ncl · focus
- authored · partial · lab · Week 8 boundary · timing week-end · Reading · Student passages linked without a scheduled completion point.
  No prior teaching credit. · design/plans/testing.md#L3-L4
- authored · partial · lab · Week 8 boundary · timing week-end · Test boundaries · Explains static checks, test scope and skipped execution.
  Assumes revision matching and reading expected values. · wiki/testing.md#L52-L86
- authored · partial · lab · Week 8 boundary · timing week-end · Worked investigation · Requires comparing file contents and counting qualifying outcomes.
  Timely HTTP success alone misses a wrong file. · wiki/examples/wrong-file.md#L20-L28
- planned · partial · lab · Week 8 boundary · timing week-end · Assertion comparison · Four runs proposed.
  Appended vote is prediction only.
  Correct counts can still hide a change to the wrong voter. · design/plans/testing.md#L8-L32
- authored · partial · lab · Week 8 boundary · timing week-end · Practice repair table · Reverse order separates greatest from latest.
  Expected counts are calibration evidence.
  No student execution established. · design/assessment/grading.md#L95-L109
- planned · partial · lab · Week 8 boundary · timing week-end · Support and order · Proposal asks for independent prediction and a no-switch control.
  Draft EX-04 supplies directions and omits that control. · design/plans/testing.md#L36-L43
- authored · partial · lab · Week 8 boundary · timing week-end · Draft prompts · No implementation, commands, actual workflow, reports, patches or reset instructions.
  Within-exercise timing unresolved. · design/plans/plan/PLAN-08/brief.md · EX@LAB-08//EX-01–04
- planned · partial · lab · Week 8 boundary · timing week-end · Starter · Browser journey, staging events and two repairs requested.
  Stack names alone cannot establish tool practice. · labs/lab-08/lab/lab.ncl · software-requirements
- authored · unavailable · lab · Week 8 boundary · timing week-end · CI pilot · No executable changed-vote workflow test or contrasting runs. · design/delivery/full-pilot.md#L39-L41
- authored · unavailable · lab · Week 8 boundary · timing week-end · Local pilot · Executable variants and assertions missing. · design/delivery/full-pilot.md#L60-L61
- planned · partial · lab · Week 8 boundary · timing week-end · Session 9 · Identify executed journeys, missed violations, release compliance and supported repairs. · assessment/quizzes/quiz/QUIZ-09.ncl · checks 1–4
- planned · partial · lab · Week 8 boundary · timing week-end · Session 10 · Workflow journey identification recurs. · assessment/quizzes/quiz/QUIZ-10.ncl · check 5
- planned · partial · lab · Week 8 boundary · timing week-end · Exam transfer · Choose a separating input and adapt the check independently.
  Prescribed directions alone cannot demonstrate this. · design/assessment/exam.md#L32-L40
- planned · partial · lab · Week 8 boundary · timing week-end · Defense pilot · Changed-input prediction proposed.
  No fixed vote-counting item established. · assessment/exam.md#L34-L42
- planned · partial · lab · Week 8 boundary · timing week-end · Software Project · Historical quality gates and relevant automated tests.
  No incoming diagnostic or confirmed future requirement. · external/swp_26/Assignment_04.md#L161-L184
- assumptions · CMP:interpret-ci-run · Earlier workflow inspection expected.
  Independent interpretation of a job report remains unverified. · design/plans/plan/PLAN-08/plan.ncl · requires (revision)
- assumptions · CMP:evaluate-check · Prior tally comparison includes a distinguishing example.
  It cannot establish unaided case selection. · labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check

### PLAN-09

[Review source](plans/plan/PLAN-09/coverage.ncl)

- planned · partial · quiz · QUIZ-09 · timing quiz-start · Opening quiz · Four Week 8 decisions and Week 7 vote selection.
  Earlier prescribed repairs leave independent selection uncertain. · assessment/quizzes/quiz/QUIZ-09.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-09 · timing quiz-start · Question evidence · Blueprint only.
  No actual alternatives or stimuli. · assessment/quizzes/quiz/QUIZ-09.md · Draft coverage
- authored · unavailable · lab · Week 9 boundary · timing week-end · Lecture · Focus statement only.
  No dashboard, log extract or trace timeline to inspect. · lectures/lecture-09/session.ncl · focus
- authored · partial · lab · Week 9 boundary · timing week-end · Reading · Linked passages lack a scheduled completion point.
  No earlier teaching credit. · design/plans/observability.md#L3-L4
- authored · partial · lab · Week 9 boundary · timing week-end · Telemetry passage · Explains pre-dispatch IDs, ingestion delay, repeated errors and nested spans.
  Requires matching deployment and time window. · wiki/observability.md#L10-L43
- authored · partial · lab · Week 9 boundary · timing week-end · Worked correlation · Two same-second requests distinguished by response ID.
  Timeout without response requires a different ID source. · wiki/examples/wrong-temperature.md#L9-L25
- authored · partial · lab · Week 9 boundary · timing week-end · Quality reading · Linked examples have no deadline.
  The latency target is illustrative. · design/plans/quality.md#L3-L10
- authored · partial · lab · Week 9 boundary · timing week-end · Workload passage · Compares bursts with spaced starts and includes timeouts.
  Requires checking missing starts and computing fractions. · wiki/quality.md#L25-L48
- authored · partial · lab · Week 9 boundary · timing week-end · Timing passage · Client transfer and handler duration use different endpoints.
  No scheduled reading credit. · wiki/testing.md#L40-L49
- authored · partial · lab · Week 9 boundary · timing week-end · Content check · Timely status alone misses incorrect bodies.
  The download example has a different workload. · wiki/examples/wrong-file.md#L20-L28
- planned · partial · lab · Week 9 boundary · timing week-end · Closed-poll report · Illustration only.
  Ten sessions, 100 ms spacing and 1,000 measured starts.
  Correct complete bodies within 500 ms qualify. 989 falls short of 990.
  Omitting two timeouts reverses the verdict. · design/plans/quality.md#L12-L47
- authored · partial · lab · Week 9 boundary · timing week-end · Draft prompts · No implementation, query, client invocation, dashboard snapshots or dispatch log.
  Within-exercise order unresolved. · design/plans/plan/PLAN-09/brief.md · EX@LAB-09//EX-01–04
- planned · partial · lab · Week 9 boundary · timing week-end · Starter requirements · Shared identifiers, events, filters and dispatch times requested.
  No student instrumentation or load generator required. · labs/lab-09/lab/lab.ncl · software-requirements
- authored · unavailable · lab · Week 9 boundary · timing week-end · Pilot · Executable results endpoint, seeded workload and test missing.
  Cannot verify actual dispatch spacing or outcomes. · design/delivery/full-pilot.md#L68-L70
- planned · partial · lab · Week 9 boundary · timing week-end · Session 10 · Cross-service tracing, distinct failures, dashboard discrepancy and reliability verdict.
  Single-process tracing alone leaves transfer uncertain. · assessment/quizzes/quiz/QUIZ-10.ncl · checks 1–4
- planned · partial · lab · Week 9 boundary · timing week-end · Exam transfer · Match evidence across a boundary for the same input and distinguish explanations.
  No mandated telemetry tool. · design/assessment/exam.md#L23-L31
- planned · partial · lab · Week 9 boundary · timing week-end · Candidate case · Distinct entities and option counts use different units.
  No fixed timeout assessment identified. · assessment/exam.md#L7-L14
- planned · partial · lab · Week 9 boundary · timing week-end · Software Project · Historical customer trial support.
  No specified staging latency target or prior proficiency inferred. · external/swp_26/Assignment_06.md#L181-L206
- assumptions · CMP:trace-behavior · Prior staging and handler work expected.
  Timeout correlation without a response remains unverified. · design/plans/plan/PLAN-09/plan.ncl · requires
- assumptions · TOOL@TOPIC:integration//git · Select a revision check only if evidence suggests stale deployment. · design/plans/observability.md#L111-L115
- assumptions · TOOL@TOPIC:containers/storage//docker · Select a service check if evidence suggests a stopped service.
  No universal Docker requirement. · design/plans/observability.md#L111-L115

### PLAN-10

[Review source](plans/plan/PLAN-10/coverage.ncl)

- authored · partial · quiz · QUIZ-10 · timing quiz-start · Quiz handover · Submit before investigation.
  EX-01 and the opening quiz describe one sitting. · labs/lab-10/lab/exercises/exercise-01/README.md#submission
- planned · partial · quiz · QUIZ-10 · timing quiz-start · Final quiz · Four Week 9 actions and Week 8 CI recall.
  Cross-service tracing extends the single-process example. · assessment/quizzes/quiz/QUIZ-10.ncl · checks 1–5
- authored · unavailable · quiz · QUIZ-10 · timing quiz-start · Question evidence · Coverage table only.
  No actual stimuli or alternatives. · assessment/quizzes/quiz/QUIZ-10.md · Draft coverage
- authored · unavailable · exam · Week 10 boundary · timing week-end · Lecture · No incident walkthrough or supporting slides beyond the focus. · lectures/lecture-10/session.ncl · focus
- planned · partial · exam · Week 10 boundary · timing week-end · References · Requirements read during the investigation.
  References and visible changes allowed.
  No earlier reading deadline.
  Individual work without peers or AI. · design/assessment/exam.md#L13-L26
- authored · partial · exam · Week 10 boundary · timing week-end · Prior preparation · Earlier practice supplies an example input and patch commands.
  Independent selection and separate workspace management remain uncertain. · labs/lab-07/lab/exercises/exercise-04/README.md#design-a-check
- authored · partial · exam · Week 10 boundary · timing week-end · Practice reading · Illustrates alternative explanations and comparison from equal seeds.
  Requires interpreting update order.
  No guaranteed completion or equivalence to the prototype. · design/assessment/grading.md#L81-L109
- authored · partial · exam · Week 10 boundary · timing week-end · Working starter · Dev setup, build and test commands provided.
  A working start precedes fault injection. · labs/lab-10/README.md#run-the-prototype
- authored · partial · exam · Week 10 boundary · timing week-end · Correlation · Response and event share ID and revision.
  Background delivery can fail independently. · labs/lab-10/backend/presentation/http.py#L55-L70
- authored · partial · exam · Week 10 boundary · timing week-end · Results boundary · Distinguish repository inputs from computed output. · labs/lab-10/backend/application/use_cases.py#L51-L53
- authored · partial · exam · Week 10 boundary · timing week-end · Stored choices · Poll-filtered current choices feed the calculation. · labs/lab-10/backend/infrastructure/postgres.py#L78-L84
- authored · partial · exam · Week 10 boundary · timing week-end · Existing check · Changed vote, stored choices and results sampled.
  No explicit designation as the assigned incomplete exam check. · labs/lab-10/backend/tests/test_app.py#L50-L76
- authored · partial · exam · Week 10 boundary · timing week-end · Fault · Prototype change targets the tally function.
  No claim about the final assigned incident. · labs/lab-10/lab/exercises/exercise-04/change.patch#L1-L8
- authored · partial · exam · Week 10 boundary · timing week-end · First candidate · Apply to the faulty copy and compare with requirements. · labs/lab-10/lab/exercises/exercise-04/candidate-a.patch#L1-L8
- authored · partial · exam · Week 10 boundary · timing week-end · Second candidate · Use a separate faulty copy and the same initial data. · labs/lab-10/lab/exercises/exercise-04/candidate-b.patch#L1-L12
- planned · partial · exam · Week 10 boundary · timing week-end · Timing · 15-minute quiz followed by 165 flexible minutes.
  The timing sheet cannot prove exact operation order. · design/assessment/exam.md#L86-L99
- planned · partial · exam · Week 10 boundary · timing week-end · Sitting preparation · Variant isolation, reset and receipt rehearsal proposed.
  Assigned package and live submission service unverified. · assessment/exam.md#L50-L65
- planned · partial · exam · Week 10 boundary · timing week-end · Optional early defense · Only after submission if a slot exists.
  No universal Week 10 changed-case defense assumed. · design/assessment/exam.md#L61-L74
- planned · partial · exam · Week 10 boundary · timing week-end · Software Project · Historical bug report template expectation.
  Exam report prompts do not require creating an issue. · external/swp_26/Assignment_03.md#L81
- assumptions · CMP:trace-behavior · Prior handler investigation expected.
  No diagnostic of independent boundary selection. · design/plans/plan/PLAN-10/plan.ncl · requires, check
- assumptions · CMP:evaluate-repairs · Earlier counting and quality practice precede the workshop.
  Supplied examples do not establish independent case design. · design/plans/plan/PLAN-10/plan.ncl · requires, limit

### PLAN-11

[Review source](plans/plan/PLAN-11/coverage.ncl)

- planned · complete · exam · Scheduled defense completed · timing week-end · Session format · No Week 11 lecture.
  The individual defense is the scheduled session. · design/curriculum/weeks.md#L84
- planned · complete · exam · Scheduled defense completed · timing week-end · Participation and quiz · Session 10 opened with the final quiz.
  Early passes are excused.
  Only remaining students defend in session 11. · design/assessment/assessment.md#L301-L305
- authored · partial · exam · Scheduled defense completed · timing week-end · Reading and tools · Public practice incident and minimums recommended without a completion deadline.
  No prior teaching credit. · design/assessment/exam.md#L74-L78
- authored · partial · exam · Scheduled defense completed · timing week-end · Minimums · Investigation and evaluation use submitted evidence.
  Live independence is a separate provisional judgment. · design/assessment/grading.md#L8-L21
- authored · partial · exam · Scheduled defense completed · timing week-end · Practice questions · Changed input requires following update order.
  Changed observation requires matching a response to the displayed case.
  Worked answers leave independent choice unverified. · design/assessment/grading.md#L129-L140
- authored · partial · exam · Scheduled defense completed · timing week-end · Earlier oral practice · A partner changes an input and students predict both outputs aloud.
  Example inputs and help may supply the decision. · labs/lab-07/lab/exercises/exercise-04/README.md#L73-L80
- authored · partial · exam · Scheduled defense completed · timing week-end · Earlier investigation · Individual comparison and written justification are requested.
  A submission alone cannot demonstrate live adaptation. · labs/lab-10/lab/exercises/exercise-04/README.md#L7-L17
- authored · partial · exam · Scheduled defense completed · timing week-end · Available prototype commands · Compose and psql reset practice data.
  The guide matches request IDs to events and supplies a log fallback.
  No evidence of a frozen student environment. · labs/lab-10/lab/setup.md#L44-L63
- authored · partial · exam · Scheduled defense completed · timing week-end · Repair copies · Patch and rebuild commands use separate copies and fresh data.
  Retention instructions extend to submission only. · labs/lab-10/lab/setup.md#L65-L81
- authored · unavailable · exam · Scheduled defense completed · timing week-end · Defense workspace · No separate exercise or verified Week 11 starter, restore command or frozen fixture.
  Replay capability remains unverified. · design/plans/plan/PLAN-11/brief.md#L12-L28
- planned · partial · exam · Scheduled defense completed · timing week-end · Sampling · One trace and one changed condition per student.
  No guarantee that every fault family or quality scenario is sampled. · design/assessment/assessment.md#L141-L146
- planned · partial · exam · Scheduled defense completed · timing week-end · Hint boundary · A neutral reminder preserves independent credit.
  If a hint supplies the decision, record it and seek fresh evidence.
  No observed student results supplied. · design/assessment/grading.md#L68-L75
- planned · partial · exam · Scheduled defense completed · timing week-end · Candidate follow-ups · Changed inputs and observations are candidates.
  A debugger prompt is optional.
  No assigned variant inferred. · assessment/exam.md#L42-L48
- planned · partial · exam · Scheduled defense completed · timing week-end · Rehearsal · Separate repair trials, preserved submissions and resettable defense instances require rehearsal. · assessment/exam.md#L62-L68
- planned · partial · exam · Scheduled defense completed · timing week-end · Provisional timing · Five minutes for evidence and one for recording and transition.
  Reserve time is shared.
  Capacity has not been demonstrated. · design/assessment/exam.md#L109-L128
- planned · partial · exam · Scheduled defense completed · timing week-end · Technical handover · Customer confirmation and handover scope extend beyond the defense.
  No prior student proficiency inferred. · external/swp_26/Assignment_06.md#L255-L263
- assumptions · CMP:run-known-revision · Have the frozen Week 10 revision and fixture ready before the individual slot.
  No incoming diagnostic. · design/assessment/exam.md#L109-L112
- assumptions · Keep replay edits separate from the frozen submission · Use original inputs and both repairs while preserving submitted work. · design/plans/plan/PLAN-11/plan.ncl · software-requirements
