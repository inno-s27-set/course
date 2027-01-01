<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/design-investigations.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:design-investigations · Reduce guidance as students practise each operation

Base the amount of help on how much practice students have had with the operation.
Guide them through a new operation even late in the course.

## What to teach first

Teach each required operation before assessing it.
Start with a supplied Python function so students can practise choosing evidence within the [time available to learn tools](../../constraints/con/tool-learning-time.md).

> **Example — Lecture Polls.**
> Ana votes twice and Ben once.
> A function that counts every accepted vote event reports three voters.
> A patch that subtracts one appears to work.
> Ask the student for a counterexample and a prediction before running it.

Move to a [familiar application](evaluate-lecture-polls.md) when the question needs evidence from several components.

## When to give help

[Reduce diagnostic prompts](../../delivery/reference.md#reducing-guidance-within-and-across-labs) within and across labs.
On a changed case, leave the operation and target for the student to choose.
Keep setup instructions and optional help available alongside the [supplied checks and syntax references](supply-lab-checks.md).

Removing all guidance on a fixed date would leave students learning new tools while diagnosing a failure.
Prescribing every command would let them [finish without choosing evidence](../../risks/risk/command-following.md).

## Revisit when

In a [timed attempt](../../delivery/independent-work.md#timed-exercise), observe which decision the student makes unaided.
If a prompt gives away the choice, remove it and retry with a changed case.
If students still spend the investigation learning the tool, give them more guided practice first.
