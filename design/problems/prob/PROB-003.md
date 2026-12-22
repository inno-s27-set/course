# PROB-003 · A changed vote leaves the tally unchanged

In this proposed [Lecture Polls](../../course-decisions/cdr/CDR-002.md#teaching-project) case, Ana and Ben both vote for A.
Ana changes her vote to B while voting is open and sees a confirmation.
When the teacher closes the poll, the results page still shows two votes for A and none for B.

Only the latest choice from each voter counts. The teacher should see one vote for each option.
A Software Project team reviewing a customer report needs to establish where the result first differs from the agreed rule.

## Exercises

- [EX-007 · Compare the vote exchange with the results page](../../exercises/ex/EX-007.md) — Does the page match the results response?
- [EX-003 · Correlate a changed vote with a handler event](../../exercises/ex/EX-003.md) — Did the application handle Ana’s request and commit the change?
- [EX-005 · Locate a wrong choice in the voting rule](../../exercises/ex/EX-005.md) — Which choice did the rule produce for Ana?
- [EX-006 · Explain both counts from stored choices](../../exercises/ex/EX-006.md) — What tally do the stored choices support?
- [EX-013 · Explain two wrong results](../../exercises/ex/EX-013.md) — Which error changes the total and which changes only the split?
- [EX-014 · Compare two repairs](../../exercises/ex/EX-014.md) — Which input separates two candidates that pass the same example?
- [EX-009 · Compare two checks for an ignored change](../../exercises/ex/EX-009.md) — Could the total stay right when the switch is ignored?
- [EX-010 · Locate the first wrong result on a request path](../../exercises/ex/EX-010.md) — Did the computed counts survive response encoding?
- [EX-012 · Separate a poll filter fault from a tally fault](../../exercises/ex/EX-012.md) — Why can the total be right while both choice counts are wrong?
