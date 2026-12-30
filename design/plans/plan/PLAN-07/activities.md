<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-07/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-07 · Week 7 · Activities

[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Activity schedule

### Lecture activities · 90 minutes

Can the total be right when the choices are wrong?

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes                                                                                                                                                                                                                                                                   |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
|      12 | **Staff demonstration** · keys — Open with the wrong-split problem, state the four objectives, and collect ungraded baseline predictions without revealing answers. Then show how the application and pgAdmin read the same database. Trace a voter ID to its account. Explain how a composite key identifies one row when neither column suffices. <a id="step-keys"></a>[Operations](evidence.md#op-keys)<br>**Student decisions** · None<br>**Expected results** · Objectives stated and baseline predictions collected. A voter ID identifies an account. The pair of poll and voter IDs identifies a current choice.                                                                                                    | Use polls 41 and 42 throughout the lecture. Ask students to explain how the same rule applies to the lab polls. Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.<br>**Supplied choices** · Schema and read-only current choices view |
|       8 | **Student practice** · identify — Mark the row that would change if voter 8 switches in poll 41.<br>After keys <a id="step-identify"></a>[Operations](evidence.md#op-identify)<br>**Student decisions** · Which columns rule out each other row?<br>**Expected results** · Only (41, 8) changes. Neither the name nor either ID alone isolates it.                                                                                                                                                                                                                                                                                                                                                                           | Show two accounts with the same display name. Ask for a reason before revealing the key.<br>**Supplied choices** · Rows (41, 8, B), (41, 9, B) and (42, 8, A)                                                                                                                             |
|      15 | **Student practice** · history — Derive the current choices from the order of accepted replacements. Predict A/B for both history and current choices in poll 41.<br>After identify <a id="step-history"></a>[Operations](evidence.md#op-history)<br>**Student decisions** · Which earlier choice is superseded? Which row belongs to another poll?<br>**Expected results** · History in 41 gives 1/2. Latest choices give 1/1. Without ordering, use the current view.                                                                                                                                                                                                                                                      | Collect predictions before displaying the current view. Ask what information would be missing without the order.<br>**Supplied choices** · Voters 8 and 9 chose B in 41, then 8 chose A in 41. Voter 8 also chose A in 42.                                                                |
|      20 | **Staff demonstration** · lookup — Model SELECT and WHERE for voter 8 in poll 41, then join accounts by voter ID and show the name beside each ID.<br>After history <a id="step-lookup"></a>[Operations](evidence.md#op-lookup)<br>**Student decisions** · None<br>**Expected results** · The filter returns one choice. The join adds a label without changing its identity.                                                                                                                                                                                                                                                                                                                                                | Leave a copy of this lookup available for the lab. Show how to refresh after a committed change.<br>**Supplied choices** · Read-only SQL and the account join                                                                                                                             |
|      15 | **Staff demonstration** · group — Show WHERE before GROUP BY choice and COUNT(*). Compare totals across polls and within 41. Explain why a switch preserves the total. Compare storing current choices with keeping a history.<br>After lookup <a id="step-group"></a>[Operations](evidence.md#op-group)<br>**Student decisions** · None<br>**Expected results** · Both polls together give 2/1. Filtering to 41 removes the unrelated A.                                                                                                                                                                                                                                                                                    | Keep the contributing IDs visible beside the aggregate. Ask which records would settle a dispute about an earlier vote.<br>**Supplied choices** · Grouped query and current rows                                                                                                          |
|      20 | **Student practice** · forecast-counts — Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1. Then judge an unseen switch-back case alone and recap the identify-latest-group-oracle-locate chain.<br>After group <a id="step-forecast-counts"></a>[Operations](evidence.md#op-forecast-counts)<br>**Student decisions** · What counts should the API return? Could checking only the total catch this error?<br>**Expected results** · SQL returns one A group of two, so A/B is 2/0. Compare the service input and output because both totals are two. The same reported 1/1 is correct after voter 9 switches back, so judge the case shown, not the previous verdict. | Ask pairs to name the next values to inspect if the total agrees. Keep the post-assessment individual: no neighbour discussion before answers are committed.<br>**Supplied choices** · Same current view and query restricted to 41                                                       |

### Lab activities · 180 minutes

The 180-minute lab includes 100 minutes for the 4 exercises and 80 minutes for the shared routine.

### 1. Run and verify the application · 10 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      10 | **Student practice** · [EX@LAB-07//EX-01 · 1. Run and verify the application](brief.md#exlab-07ex-01) · ACT@LAB-07//EX-01//start — Run Lecture Polls locally and verify the starting state. <a id="step-actlab-07ex-01start"></a>[Operations](evidence.md#op-actlab-07ex-01start)<br>**Expected observation** · Polls 17 and 18 are in draft and the event identifies the expected revision. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-07//EX-01//baseline-check

Can you show both draft polls and match a page request to a log event for your recorded revision?

[Assessment evidence](evidence.md#checklab-07ex-01baseline-check)

### 2. Change a vote · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                             | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      10 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//inspect — Predict the counts, save the starting rows, capture the switch and try to isolate the affected choice. <a id="step-actlab-07ex-02inspect"></a>[Operations](evidence.md#op-actlab-07ex-02inspect)<br>**Expected observation** · The handler matches the captured request.                                                | Independent practice    |
|      15 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//join — Complete the lookup and explain which accounts and rows contribute. Match the request to the event and locate the write.<br>After ACT@LAB-07//EX-02//inspect <a id="step-actlab-07ex-02join"></a>[Operations](evidence.md#op-actlab-07ex-02join)<br>**Expected observation** · The write uses the matching poll and voter. | Guided practice         |
|      10 | **Student practice** · [EX@LAB-07//EX-02 · 2. Change a vote](brief.md#exlab-07ex-02) · ACT@LAB-07//EX-02//page — Compare the refreshed counts with the results response and the earlier prediction.<br>After ACT@LAB-07//EX-02//join <a id="step-actlab-07ex-02page"></a>[Operations](evidence.md#op-actlab-07ex-02page)<br>**Expected observation** · Both show 1/1 for the two current choices.                                           | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-07//EX-02//filter-demo

How do the request, the changed row and the refreshed counts fit together, and what does your control show?

[Assessment evidence](evidence.md#checklab-07ex-02filter-demo)

### 3. Explain two wrong results · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                         | Support and pilot notes |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|       8 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//predict — Predict the stored choice under two explanations for 2/0. <a id="step-actlab-07ex-03predict"></a>[Operations](evidence.md#op-actlab-07ex-03predict)<br>**Expected observation** · A lost switch predicts A. A counting error allows B.                                                                  | Independent practice    |
|      12 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//compare — Compare grouped SQL with the inputs to both faulty counts.<br>After ACT@LAB-07//EX-03//predict <a id="step-actlab-07ex-03compare"></a>[Operations](evidence.md#op-actlab-07ex-03compare)<br>**Expected observation** · Filtering removes one A but the faulty tally still reports 2/0.                  | Guided practice         |
|      10 | **Student practice** · [EX@LAB-07//EX-03 · 3. Explain two wrong results](brief.md#exlab-07ex-03) · ACT@LAB-07//EX-03//explain — Reconcile the working result and the faulty output on identical choices.<br>After ACT@LAB-07//EX-03//compare <a id="step-actlab-07ex-03explain"></a>[Operations](evidence.md#op-actlab-07ex-03explain)<br>**Expected observation** · The API gives 1/1. The faulty outputs occurred only in the replay. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-07//EX-03//replay-demo

What explains the extra row in the replay, and how does the faulty allocation differ from the working tally?

[Assessment evidence](evidence.md#checklab-07ex-03replay-demo)

### 4. Compare two repairs · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                              | Support and pilot notes |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|       7 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//choose — Choose a pair that separates the candidates. Predict the rule and both outputs. <a id="step-actlab-07ex-04choose"></a>[Operations](evidence.md#op-actlab-07ex-04choose)<br>**Expected observation** · Two A votes require 2/0 and two B votes require 0/2. The split returns 1/1 for either pair.                                                   | Guided practice         |
|      10 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//judge — Compare observed and expected counts for each function and rerun the selected candidate.<br>After ACT@LAB-07//EX-04//choose <a id="step-actlab-07ex-04judge"></a>[Operations](evidence.md#op-actlab-07ex-04judge)<br>**Expected observation** · The working tally passes both cases. The split preserves the total but violates the per-choice rule. | Guided practice         |
|       8 | **Student practice** · [EX@LAB-07//EX-04 · 4. Compare two repairs](brief.md#exlab-07ex-04) · ACT@LAB-07//EX-04//vary — Predict both outputs for a partner’s changed input and justify a check.<br>After ACT@LAB-07//EX-04//judge <a id="step-actlab-07ex-04vary"></a>[Operations](evidence.md#op-actlab-07ex-04vary)<br>**Expected observation** · The observed counts support a verdict limited to the tested case.                                                         | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-07//EX-04//repeat-demo

Can you show an input that distinguishes the candidates even when both totals pass?

[Assessment evidence](evidence.md#checklab-07ex-04repeat-demo)

#### CHECK@LAB-07//EX-04//claim

Which claim about the candidates does your evidence support, and what remains uncertain?

[Assessment evidence](evidence.md#checklab-07ex-04claim)
