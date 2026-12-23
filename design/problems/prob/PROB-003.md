# PROB-003 · A changed vote leaves the tally unchanged

In this proposed [Lecture Polls](../../course-decisions/cdr/CDR-002.md#teaching-project) case, Ana and Ben both vote for A.
Ana changes her vote to B while voting is open and sees a confirmation.
When the teacher closes the poll, the results page still shows two votes for A and none for B.

Only the latest choice from each voter counts. The teacher should see one vote for each option.
A Software Project team reviewing a customer report needs to establish where the result first differs from the agreed rule.

## Exercises

- [Compare the vote exchange with the results page](../../topics/browser.md#proposal--compare-the-vote-exchange-with-the-results-page) — Does the page match the results response?
- [Correlate a changed vote with a handler event](../../topics/observability.md#proposal--correlate-a-changed-vote-with-a-handler-event) — Did the application handle Ana’s request and commit the change?
- [Locate a wrong choice in the voting rule](../../topics/backend.md#proposal--locate-a-wrong-choice-in-the-voting-rule) — Which choice did the rule produce for Ana?
- [Explain both counts from stored choices](../../plans/plan/PLAN-007/brief.md#lab-07ex-02) — What tally do the stored choices support?
- [Explain two wrong results](../../plans/plan/PLAN-007/brief.md#lab-07ex-03) — Which error changes the total and which changes only the split?
- [Compare two repairs](../../plans/plan/PLAN-007/brief.md#lab-07ex-04) — Which input separates two candidates that pass the same example?
- [Compare two checks for an ignored change](../../topics/testing.md#proposal--compare-two-checks-for-an-ignored-change) — Could the total stay right when the switch is ignored?
- [Locate the first wrong result on a request path](../../topics/architecture.md#proposal--locate-the-first-wrong-result-on-a-request-path) — Did the computed counts survive response encoding?
- [Separate a poll filter fault from a tally fault](../../topics/database.md#proposal--separate-a-poll-filter-fault-from-a-tally-fault) — Why can the total be right while both choice counts are wrong?
