# What should students do independently in SET?

This proposal tests what first-year students in different [Software Project roles](swp-evidence.md) could practise within [81 hours](../constraints.md#con-006).
See the [competency records](../competencies/README.md) for the proposed scope and the limits of individual assessment.
The [Lecture Polls](../course-decisions/cdr/CDR-002.md#teaching-project) cases below are exercise designs awaiting novice trials.

## When would a sub-competency help?

Consider a student who can match a vote request to the right stored row but loses track of the value inside the tally function.
We can give that student credit in feedback for tracing a write and assign more practice reading code.
Both abilities contribute to tracing system behavior.
They also help diagnose faults.

Apply the [proposed competency inclusion rules](../competencies/README.md#when-to-add-a-competency).
Keep a narrower ability visible when a student can demonstrate it on a changed case and a different result would change the next practice assignment.
Use these two questions to check the distinction.

- Can the student choose the poll and voter that distinguish a lost write from a stale display?
  Give them a working query for another voter.
  If they choose correctly but need help with quoting, practise editing the filter.
- Can the student predict which value the tally loop replaces on the second vote?
  If they can run the debugger but cannot predict the result, trace the loop by hand with another voter.

[Reading code](../competencies/cmp/CMP-008.md) and [inspecting stored state](../competencies/cmp/CMP-012.md) have separate proposed records so instructors can give different feedback on the same investigation.
Both contribute to tracing and diagnosis.

## Reading the review

**Independent** means the student chooses the operation, target or conclusion on a changed case and explains the evidence.
**Guided** means students perform the steps with prompts.
**Awareness** means they recognize or explain an example without operating the tool.
**Deferred** means no course time is reserved.
The first use of every operation is [guided](../delivery/reference.md#reducing-guidance-within-and-across-labs).

Each row links to the competency that makes the independent action explicit.
A skill such as choosing a shell operation can be a target in its own right and help a student demonstrate another target.
The linked records distinguish current targets from proposals.

Assume [Java and data structures](../constraints.md#con-002) and [little prior tool experience](../assumptions.md#asm-001).
Staff supply a working example, reset procedure, requirements, syntax references and conventional tools.
Apply the [rules for each setting](../delivery/independent-work.md#references-tools-and-human-help), including no AI in labs or exams.
If a partner or TA supplies the decision, record that attempt as guided.
The examples below describe what an instructor could observe during practice.
They create no additional exam or proficiency minimum.

## Independent actions

Week numbers refer to [2026 SWP assignments](swp-evidence.md).
The incidents illustrate possible uses across roles.
Letters connect actions to the shared exercises below.

| Exercise and target | SWP use | Staff supply | Student decision | Observable Lecture Polls evidence |
| --- | --- | --- | --- | --- |
| A · Run a known revision · [CMP-007](../competencies/cmp/CMP-007.md) | W2, start a teammate’s checkout | Command reference and run instructions | Which directory and operation will verify this checkout? | Show the working path, run its tally test and explain the exit result. |
| A · Reproduce a report · [CMP-001](../competencies/cmp/CMP-001.md) | W6–7, hand off a customer failure | Build label, empty poll and latest-vote rule | Which input exposes the discrepancy and which nearby case should work? | Record revision, reset, votes, expected and actual counts. Replay with and without a switch. |
| A · Read code · [CMP-008](../competencies/cmp/CMP-008.md) | W3, review a peer’s change | Short Python function and dictionary example | Which update determines Ana’s final contribution? | Predict the entry before and after her second vote, point to the executed line and reconcile the result. |
| B · Prepare a change · [CMP-010](../competencies/cmp/CMP-010.md) | W3, check a contribution before review | Prepared branch, patch and Git reference | Which changes belong in the proposed fix? | Show the staged diff containing the tally fix and explain why a local settings edit was excluded. |
| B · Verify a release · [CMP-009](../competencies/cmp/CMP-009.md) | W4 and W6–7, check the customer version | Deployment steps, CI run and running revision identifier | Does the reviewed change actually serve this URL? | Compare reviewed, tested and running revisions. Repeat the switch on staging and report any mismatch. |
| C · Trace a request · [CMP-002](../competencies/cmp/CMP-002.md) | W5, use a diagram during maintenance | Component map, browser tools and example event filter | Which request and handler correspond to this action? | Match poll, choice and request ID across the browser and server event. Identify the handler and explain what remains unknown about storage. |
| D · Inspect stored state · [CMP-012](../competencies/cmp/CMP-012.md) | W5, check a storage assumption | Schema and [working lookup](../delivery/independent-work.md#sql-query) | Which row would reveal a lost update? | Adapt the poll and voter filters. Show Ana’s choice before and after the switch and explain why Ben’s row alone cannot settle it. |
| D · Diagnose a fault · [CMP-003](../competencies/cmp/CMP-003.md) | W6–7, locate a customer-reported error | Seeded poll, source and inspection tools | What observation distinguishes a lost write from a tally error? | Predict the stored choice under each cause. If B persisted, compare the tally input and output and identify the update that credits A. |
| E · Localize an outage · [CMP-013](../competencies/cmp/CMP-013.md) | W6–7, investigate an unreachable demo | Host diagram, port mapping and probe examples | Which two locations should see the same service? | Compare a VM request with a laptop request to the published endpoint. Bound the failure to the path still unverified and name the next check. |
| F · Check access · [CMP-014](../competencies/cmp/CMP-014.md) | W4, verify a release against an access rule | Owner and second teacher sessions, close request and reset | What control and state check distinguish a valid denial from a broken close action? | Show that voting remains open after the other teacher is denied and closes for the owner. |
| G · Challenge a test · [CMP-006](../competencies/cmp/CMP-006.md) | W4, review green CI | [Python example](../delivery/independent-work.md#python-test) and total-only assertion | Which incorrect result passes and what assertion would reject it? | Ana votes A, Ben B, then Ana B. Show why 1/1 passes and adapt the check to require 0/2. |
| G · Judge compliance · [CMP-005](../competencies/cmp/CMP-005.md) | W4, report acceptance evidence | [Workload runner and thresholds](../delivery/independent-work.md#workload-configuration) | Which condition must change and what verdict does each run support? | Hold 100 voters fixed, compare concurrency 10 and 20, report timely requests and counted votes separately. Flag missing measurements. |
| H · Compare repairs · [CMP-004](../competencies/cmp/CMP-004.md) | W3–4, recommend a change for release | Two patches, reset, priorities and checks | Which case separates the candidates and which change, if any, is justified? | Replay the report and a working control on each reset build. Reject a fast wrong tally and a correct late one. Verify any selected fix on both cases. |
| H · Communicate evidence · [CMP-011](../competencies/cmp/CMP-011.md) | W6–7, hand over a decision | Short report template and run results | Which facts let a teammate repeat the check and what remains uncertain? | Give the build, fixture, steps, prediction, observation and limited conclusion. Explain why a correct tally with no timing data leaves latency open. |

## Boundaries by topic

Letters refer to the independent actions above.
Guided entries are supporting skills and awareness entries are prerequisite or background knowledge.
Each row selects a practical boundary from the linked guide, including cuts from earlier submission-based labs.

| Topic | Independent focus | Guided | Awareness only | Deferred |
| --- | --- | --- | --- | --- |
| [Architecture](../topics/architecture.md) | C, locate the handler from the diagram | Annotate the path to storage | Explain one cost of separating components | Design or audit an architecture |
| [Backend](../topics/backend.md) | A and D, follow a value to the faulty update | Step from handler into service | Explain why pausing delays requests | Attach to a running container |
| [Browser](../topics/browser.md) | C, match an action to HTTP traffic | Compare a refresh with the response and inspect a console error | Distinguish DOM content from styling | Trace framework state |
| [Containers](../topics/containers.md) | E, select the published endpoint | Inspect Compose health and verify seeded votes after replacing the app service | Distinguish a volume from a writable layer | Write Dockerfiles or tune builds |
| [Database](../topics/database.md) | D, select and interpret a row | Run a supplied SQL script or join and match keys | Predict rollback in a worked example | Author joins or migrations |
| [Integration](../topics/integration.md) | B, compare revisions and behavior | Find a failed CI step, pull and deploy on the VM | Explain workflow triggers and secret handling | Configure runners and branch protection |
| [Networking](../topics/networking.md) | E, compare host and client probes | Connect over SSH and follow a port mapping | Explain localhost, VPN reachability and TLS limits | Provision DNS or certificates |
| [Observability](../topics/observability.md) | C, retrieve the matching event | Filter OpenObserve and read a dashboard | Explain why a request log cannot establish persistence | Instrument the service or configure alerts |
| [Quality](../topics/quality.md) | F–H, judge supplied criteria and tradeoffs | Match clauses to measurements | Recognize ambiguous or contradictory criteria | Elicit requirements or survey every quality characteristic |
| [Security](../topics/security.md) | F, compare owner and non-owner effects | Replay supplied session cases | Distinguish authentication from authorization | Implement identity management or submission isolation |
| [Testing](../topics/testing.md) | G–H, expose a weak assertion and check regressions | Run unit and API examples on the same rule | Explain why branch coverage misses a weak assertion | Build a test harness or perform formal verification |
| [Shell](../delivery/reference.md#commands-in-lab-guides) | A and E, choose operation and host | Substitute a path and read command output | Explain working directory and permissions | Write shell automation |
| [Git](swp-evidence.md) | B, inspect a staged change | Commit, push and review a peer change | Distinguish approval, merge and deployment | Rewrite history or resolve complex conflicts |
| [Debugger](../competencies/README.md#supporting-operations-in-the-exam) | A and D, decide which value matters using any tool | Practise choosing a breakpoint, running to it and showing the value and caller on a changed request | Explain the call stack | Configure remote debugging |

Keep the individual debugger demonstration formative.
Record any help with breakpoint choice or inspection.
A guided demonstration counts for participation only.

## Can the practice fit?

All teaching and practice minutes below are **estimates requiring novice trials**.
The letters group shared exercises and leave the weekly sequence open.
Teach the prerequisites before each exercise.
Lecture minutes include worked examples and background knowledge.
The first lab attempt includes guided operations.
The repeat changes the case and removes decision prompts.
Both include reading, lookup, execution, waits, evidence, verification and reset.
Count each column once per row even when several topics use the same run.

| Exercise | Prerequisites | Lecture | First attempt | Repeat | Changed case |
| --- | --- | ---: | ---: | ---: | --- |
| A · Replay a tally | Loops and maps from Java | 90 | 45 | 35 | Switch twice or change voter order |
| B · Review and release | A, working VM and fork | 90 | 55 | 35 | Green CI with an older running revision |
| C · Follow a vote | A, ordinary voting path | 75 | 50 | 35 | Two nearby requests for different polls |
| D · Explain a wrong count | A and C, seeded database | 100 | 60 | 40 | Correct write with a faulty tally |
| E · Reach staging | B and C, known working URL | 80 | 55 | 35 | Service responds only inside the VM |
| F · Check owner access | C, open poll and seeded sessions | 55 | 40 | 30 | Swap the owner and reset the poll |
| G · Test a quality claim | A and C, working test and runner | 90 | 55 | 40 | Correct total but wrong distribution, then lost votes under load |
| H · Defend a repair | D and G, patch workflow from B | 80 | 55 | 45 | Correct implementation with only a weak check |
| **Total minutes** | | **660** | **415** | **295** | |

The [lab allocation](../course-decisions/cdr/CDR-004.md#lab-time) gives eight 100-minute blocks.
Each pair fits one block on paper.
The 710 minutes of practice leave 90 distributed across the blocks for delays and individual observations.
D and H have no local margin.
If D runs long, move 15 minutes of guided stepping to A using the local Python function.
A TA visit overlaps student work whenever possible.
These estimates do not establish that one TA can observe 25 students on schedule.

| Course allocation | Minutes | Use |
| --- | ---: | --- |
| Ten lectures | 900 | 660 above plus 240 for course introduction, recap, questions and exam rehearsal |
| Lab 1 | 180 | Setup, recovery and entry checks |
| Labs 2–9 | 1,440 | 800 investigation including margin, 120 quizzes and 520 for setup, instructions, review and submission |
| Labs 10–11 | 360 | 15 quiz, 165 supervised exam including startup and submission, 180 defenses subject to timetable confirmation |
| Independent work | 1,980 | 9 × 120 for lab preparation, catch-up and extra practice including lab 0 within week 1, 9 × 60 for quiz study and 360 for exam preparation |
| **Total** | **4,860** | **81 clock hours** |

Keep required investigations inside the lab.
The independent study split is a proposed allowance.
For the [timed trial](../delivery/independent-work.md#timed-exercise), recruit first-years with little Python experience.
Time both attempts separately without AI, record decisions supplied by staff and isolate restart, deployment, debugger, checker and TA waits.
Check that students can explain a changed case after prompts disappear.
A fast guided completion alone cannot validate the repeat estimate.

If a pair exceeds 100 minutes, first remove repeated setup using prepared snapshots.
Then drop the dashboard tour in C, the join in D or the service replacement in E and measure again.
If H overruns, supply prebuilt candidate versions and keep the separate replays.
If prompt-free decisions still fail, reduce the number of required decisions before adding tools or moving work home.
Preserve the comparison case, evidence and verification.
