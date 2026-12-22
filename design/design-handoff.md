# SET competency design handoff · 17 December 2026

> This interview predates the [decision to allow prior knowledge of the fault](course-decisions/cdr/CDR-005.md) and the [rules for AI assistance and required code edits](delivery/independent-work.md).
> See the [target competencies](competencies/README.md) and [individual investigation and live defense](assessment/exam.md) for the current direction.

## Where to resume

The instructor chose Python.
Start the next conversation with the first competency, reading and debugging a small program.
Ask one question at a time and wait for the instructor’s decision.

> **Example — Lecture Polls.**
> A Python function counts votes. Ana and Ben choose A, then Ana switches to B.
> The function returns A=2 and B=0 instead of A=1 and B=1.
> Once students have traced the result to the faulty line, what should each student do independently?
> Should they verify a supplied fix, choose between competing fixes, or write the repair themselves?

I recommend starting with choosing and verifying a repair.
A patch that always moves one vote from A to B passes the original case.
Ask students to find an input that exposes the flaw and explain what result they expect.
This isolates the ability to challenge a plausible fix before introducing SQL or a web application.
The instructor has yet to decide how much implementation to require.

This interview concerns the competencies students need for the summer Software Project (SWP).
The [earlier handoff](handoff.md) preserves the separate assessment discussion, including the open outage question.
The existing schedule, assessment rules and project brief remain unchanged while we reconsider the curriculum.

## What the instructor decided

- **Aim for ownership of a change from end to end.**
  Students should be able to take responsibility for the quality of software they may later generate with an AI agent in SWP.
- **Design SET for work without agents.**
  A first-year student working manually must be able to complete every required activity in the time available.
  Give students hands-on experience of as many underlying operations as feasible.
  They can learn agent workflows in SWP.
- **Expect independent diagnosis and verification.**
  With documentation and conventional tools, students should reproduce a problem, collect evidence, locate its cause and check a repair.
  The instructor is concerned that requiring substantial implementation could reward access to agents and leave other students struggling.
- **Teach through focused exercises and unfamiliar investigations, then integrate the skills in a shared project.**
  The [subsequent project decision](course-decisions/cdr/CDR-002.md) selects Lecture Polls for evaluation as the teaching application.
  Decide which competencies need a whole application before specifying its features.
- **Use Python.**
  Budget time to teach the Python students need to read, run and inspect supplied programs.

## Starting point for first-year students

These are instructor estimates.
When sizing required work, consider a student who passed the previous courses but has little independent practice.

| Area | What to plan for |
| --- | --- |
| Programming | Students studied Java, OOP and data structures. Some may have relied heavily on agents. Check whether they can trace unfamiliar code. |
| Tools | Most use Windows. Some have only run Java through an IDE. Assume minimal shell experience and introduce Linux, Git and VS Code from the beginning. |
| Web and networking | Some may recognize HTML. Networking comes next semester. Introduce the concepts needed for each investigation. |
| Databases | Students may know what a database is. They have had no SQL course and most have never used SQLite or PostgreSQL. |
| Testing | Expect manual checks and print statements. Introduce automated tests and assertions explicitly. |
| Computer architecture | Students took the course. Refresh relevant concepts when needed. |

## How to build the inventory

Start with a situation a student could face in SWP.
Use the [2026 assignments](curriculum/swp-evidence.md) as examples of expected work.
They do not tell us how often students struggled or what SWP will require in 2027.

1. Describe an observable action.
   For example, given a green test suite and a customer complaint, find a case the suite missed.
2. Assign a provisional MoSCoW priority.
   Reserve **Must** for essential outcomes, **Should** for important skills students could pick up later, **Could** for enrichment and **Won’t** for deliberate exclusions this edition.
3. Specify mastery separately.
   What must the student decide unaided?
   What can they look up?
   When may they follow a guide?
   Distinguish doing something by hand once from choosing and performing it independently.
4. Identify evidence.
   Record what students practise, what staff can observe individually and whether passing should depend on it.
   A working repair alone says little about who diagnosed the fault.
5. Estimate prerequisite teaching and practice time.
   Then choose the smallest useful exercise and decide where students should apply the skill again in an integrated system.

No individual MoSCoW ratings or mastery scale have been agreed.
After Python comprehension, consider the shell, VS Code, Git, debugger use and testing.
Use the [existing catalogue](curriculum/competencies.html) to check for gaps once the first inventory is drafted.

## Decisions to revisit before building materials

- Which diagnostic commands, queries, assertions and code edits should students construct independently?
- How much transfer should students demonstrate to pass?
  An unfamiliar snippet tests reasoning.
  An unseen incident in a running system also requires students to select tools and gather evidence.
- Which investigations need a shared application?
  Keep some symptoms ambiguous so students practise choosing where to look.
- How should the [then-current final project](https://github.com/inno-s27-set/course/blob/a4737b215210eae62c58049b11966ddf07735115/design/assessment/final.md) change, if at all?
  A student who introduces a defect already knows its cause.
  The proposed six-minute defense includes transitions.

The [current scope](curriculum/scope.md) budgets 100 investigation minutes in each of weeks 2–9, or 800 minutes in total.
Treat that as a planning estimate until measured.
No allocation between focused exercises and project work has been agreed.
