# Historical sources for SET design

The summaries below preserve the evidence used in [curriculum planning](curriculum/swp-evidence.md), [lab guidance](delivery/reference.md) and [assessment](assessment/assessment.md).
The original files under `../external/` are optional for review and generation.
[Nickel citations](external.ncl) point to the Software Project sections on this page.

## Software Project 2026

These were assignment requirements in 2026.
They do not show where students struggled or establish the 2027 rules.
The cited line ranges identify the passages used in the preparation review.

### Runnable foundation

Week 2 required a runnable or deployed foundation with a working smoke check.
Mocks were allowed.
A complete user story was optional.

[Source — Assignment_02.md, L155-L174](../external/swp_26/Assignment_02.md#L155-L174)

### Individual contributions

Each member pushed a commit, opened an issue-linked pull or merge request, reviewed and approved a teammate’s change and left a meaningful review comment.

[Source — Assignment_03.md, L105-L110](../external/swp_26/Assignment_03.md#L105-L110)

### Week 4 quality and release

[Assignment 4, parts 3–10](../external/swp_26/Assignment_04.md#L104-L289) connected quality requirements to automated checks, CI, a specific release and customer acceptance.

### Continuous integration

Teams supplied CI links, branch protection evidence and test report screenshots.
The latest protected default branch run had to pass unless a TA approved an exception or the team documented a temporary external outage.

[Source — Assignment_04.md, L223-L227](../external/swp_26/Assignment_04.md#L223-L227)

### Sprint release

Customers needed access before acceptance testing, with remote access when necessary.
The increment had to remain accessible through grading.
A release used a v-prefixed semantic version tag on a protected default branch commit.

[Source — Assignment_04.md, L233-L244](../external/swp_26/Assignment_04.md#L233-L244)

### Acceptance testing

Teams maintained at least three active end-user scenarios with stable identifiers and execution histories.
The customer ran at least three in a recorded session.
The scenarios remained reusable after the week’s results were submitted.

[Source — Assignment_04.md, L257-L271](../external/swp_26/Assignment_04.md#L257-L271)

### Week 5 documentation

[Assignment 5, parts 3–5](../external/swp_26/Assignment_05.md#L122-L238) required a documented development process, configuration management, architecture views and linked architecture decision records.

### Private evidence

Week 5 separated the public repository report from the private Moodle submission.
Private identities, recordings and access details belonged in the private submission.

[Source — Assignment_05.md, L22](../external/swp_26/Assignment_05.md#L22)

### Sequence diagrams

Architecture documentation included a sequence diagram for a significant workflow involving several components.
Teams explained the scenario, why it mattered and which decisions, integration boundaries or quality requirements it illustrated.

[Source — Assignment_05.md, L189-L199](../external/swp_26/Assignment_05.md#L189-L199)

### Customer access

The customer and TA needed access to the current increment.
Deployment was one way to provide access.

[Source — Assignment_05.md, L279](../external/swp_26/Assignment_05.md#L279)

### Customer trial

Where practical, customers tried the release independently or with minimal guidance.
Teams recorded actual use, deployment and readiness separately and turned reported issues into traceable follow-up work.

[Source — Assignment_06.md, L198-L206](../external/swp_26/Assignment_06.md#L198-L206)

### Maintenance

Week 7 allowed fixes, documentation, deployment and usability work prompted by the trial.
Teams could prioritize reliability and handover over new features while retaining the [merge checks](#merge-checks).

[Source — Assignment_06.md, L212-L220](../external/swp_26/Assignment_06.md#L212-L220)

### Merge checks

Changes required issue-linked, reviewed pull or merge requests and verification of acceptance criteria before merge.
Teams updated affected tests, quality gates, CI checks and documentation.

[Source — Assignment_06.md, L216-L220](../external/swp_26/Assignment_06.md#L216-L220)

### Development setup

Teams documented how to reproduce their development environment using their chosen shell, containers, package manager or equivalent setup.

[Source — Artifact_Requirements.md, L574](../external/swp_26/Artifact_Requirements.md#L574)

### Bug reports

A bug report records the problem, reproduction steps, expected and actual behavior, environment and acceptance criteria for the fix.

[Source — Repository_Requirements.md, L126-L132](../external/swp_26/Repository_Requirements.md#L126-L132)

### Customer handover

The customer handover describes the current product, access, deployment, configuration and safe handling of secrets.
It includes operating instructions, troubleshooting or support, known limitations, risks and outstanding work.

[Source — Artifact_Requirements.md, L584-L595](../external/swp_26/Artifact_Requirements.md#L584-L595)

### Technology inventory

The [Week 6 inventory](../external/swp-2026/technologies.md) covered 47 teams and 49 repository URLs.
The review checked manifests, repository trees and Docker images, cross-checked team reports and inspected local GitLab clones.
Only 36 of 40 GitHub repositories were reachable.
Repository evidence confirmed GitHub Actions for 33 teams, Docker for 32, Compose for 28, PostgreSQL for 26 and FastAPI for 23.
The counts support familiar examples.
They cannot establish how often teams combined these tools or how difficult students found them.

## Software Engineering Toolkit

Earlier labs illustrate how to collect evidence and place help where students need it.
Check commands against the current lab environment before reuse.

### Checkpoint report

The [Lab 8 report](../external/inno-se-toolkit/se-toolkit-lab-8/REPORT.md) groups checkpoint evidence by task and pairs prompts with observed responses.
Screenshots can be stored alongside the report.
For SET, the [week 2 report entry](assessment/assessment.md#example-report-entry-for-week-2) adds a prediction and interpretation.
The five-minute allowance is a SET pilot proposal.

### Recovery guidance

The [Lab 8 writing conventions](../external/inno-se-toolkit/se-toolkit-lab-8/contributing/conventions/writing/tasks.md#419-recovery-guidance) place troubleshooting immediately after an environment-dependent checkpoint.
Name the two or three most likely symptoms in bold, give a short recovery step and link reusable procedures to the wiki.

### Port conflict

> **Example — Lab 8 setup.**
> When Docker reports that a port is already allocated, inspect running containers and their port mappings with `docker ps`.
> Confirm that the conflicting container belongs to an earlier lab before stopping it.
> Retry the [setup checkpoint](../external/inno-se-toolkit/se-toolkit-lab-8/lab/setup/setup-simple.md#L229).

### Service checks

> **Example — Lab 8 service checks.**
> A blank client page prompted a check of the web server’s volume mount.
> A connection error prompted a comparison of the environment variables supplied by Compose with those read by the application.
> A stopped container could be normal if its only job was to copy build output.
> The [task checkpoint](../external/inno-se-toolkit/se-toolkit-lab-8/lab/tasks/required/task-2.md#L119) distinguished these cases by symptom.

### Concept pages

The [Lab 8 devShell page](../external/inno-se-toolkit/se-toolkit-lab-8/wiki/nix-devshell.md) explains how a project defines a development environment and why its tools and environment variables are available only within a shell session.
It links those concepts from the explanation before giving instructions for entering the shell.

### Error index

> **Example — Lab 4 SSH troubleshooting.**
> The [SSH page](../external/inno-se-toolkit/se-toolkit-lab-4/wiki/ssh.md#permission-denied-publickey) uses the literal message `Permission denied (publickey)` as a heading.
> It directs readers to check the configured identity file, whether the remote host has the public key and whether the SSH agent has loaded the key.
