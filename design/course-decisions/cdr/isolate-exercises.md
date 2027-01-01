<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/isolate-exercises.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:isolate-exercises · Let students start each exercise independently

Give every [exercise](../../labs/README.md#exercise-layout) a reproducible starting state.
Keep a short chain of failures inside one exercise when one repair reveals the next symptom.

## Where to break a chain

A continuous investigation lets students see the consequences of their repairs.
If it spans exercises, a missed repair can block practice on a different skill.
Mix independent failures with short chains and provide a reset or snapshot when another exercise needs an intermediate state.
Staff must maintain those starting states as the software changes.

## Revisit when

During [lab rehearsal](../../delivery/rehearsal.md#investigation-structure), start each exercise without doing its predecessors.
If a symptom depends on a change from an earlier exercise, fix the reset or keep the steps in one exercise.
If a chain crowds out verification, [review the workload](fit-practice-in-class.md).
