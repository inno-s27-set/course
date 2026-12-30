<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-01/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-01 · Week 1 · Activities

[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Activity schedule

### Lecture activities · 90 minutes

Did the tally start, and did it count the latest vote?

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                    | Support and pilot notes                                                                                                        |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
|      15 | **Staff demonstration** · predict-latest-choice — Model the latest-choice rule with two votes by one voter. <a id="step-predict-latest-choice"></a>[Operations](evidence.md#op-predict-latest-choice)<br>**Student decisions** · None<br>**Expected results** · One entry survives with B.                                                                         | Model a trace row before and after the overwrite.<br>**Supplied choices** · A then B for Ana                                   |
|      20 | **Student practice** · dict-prediction — Trace a switch from B to A on paper. <a id="step-dict-prediction"></a>[Operations](evidence.md#op-dict-prediction)<br>**Student decisions** · Which value survives?<br>**Expected results** · A replaces B without adding a voter.                                                                                        | Supply the loop and blank trace rows.<br>**Supplied choices** · One key and two writes                                         |
|      30 | **Staff demonstration** · shell-versus-host — Compare command lookup before and after activation and capture a missing script. <a id="step-shell-versus-host"></a>[Operations](evidence.md#op-shell-versus-host)<br>**Student decisions** · None<br>**Expected results** · The selected Python can change and a missing script produces a diagnostic and status 2. | Project both paths and the status immediately after each command.<br>**Supplied choices** · Host terminal and locked lab shell |
|      25 | **Staff demonstration** · fresh-checkout — Demonstrate the clean switch and contrast the changed result with the missing file. <a id="step-fresh-checkout"></a>[Operations](evidence.md#op-fresh-checkout)<br>**Student decisions** · None<br>**Expected results** · A completed run can return zero with the wrong choice.                                        | Show both streams and reset the change in view.<br>**Supplied choices** · Clean clone, release SHA and supplied patch          |

### Lab activities · 180 minutes

### 1. Check your development environment · 110 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                                          | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
|      65 | **Student practice** · [EX@LAB-01//EX-01 · 1. Check your development environment](brief.md#exlab-01ex-01) · ACT@LAB-01//EX-01//checkout — Fork the release, verify a clean clone, activate the shell and run the first vote. <a id="step-actlab-01ex-01checkout"></a>[Operations](evidence.md#op-actlab-01ex-01checkout)<br>**Expected observation** · Record a shell lookup error separately, or show the client and either the server details or a connection failure. | Guided practice         |
|      45 | **Student practice** · [EX@LAB-01//EX-01 · 1. Check your development environment](brief.md#exlab-01ex-01) · ACT@LAB-01//EX-01//recover — Repeat activation in a fresh terminal and record any recovery steps. <a id="step-actlab-01ex-01recover"></a>[Operations](evidence.md#op-actlab-01ex-01recover)<br>**Expected observation** · Individual retry or open blocker, time and partner-only steps.                                                                     | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-01//EX-01//restart

Can you repeat the first vote locally and show how you know which shell and Python ran?

[Assessment evidence](evidence.md#checklab-01ex-01restart)

### 2. Run the vote counter · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                 | Support and pilot notes |
| ------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      25 | **Student practice** · [EX@LAB-01//EX-02 · 2. Run the vote counter](brief.md#exlab-01ex-02) · ACT@LAB-01//EX-02//trace — Predict both writes to Ana’s key and compare the first and switch runs. <a id="step-actlab-01ex-02trace"></a>[Operations](evidence.md#op-actlab-01ex-02trace)<br>**Expected observation** · Before and after values, key count, predictions and both observed tallies. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-01//EX-02//overwrite

What happens to Ana’s entry and both counts on the second assignment?

[Assessment evidence](evidence.md#checklab-01ex-02overwrite)

### 3. Diagnose a failed run · 45 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                                       | Support and pilot notes |
| ------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      15 | **Student practice** · [EX@LAB-01//EX-03 · 3. Diagnose a failed run](brief.md#exlab-01ex-03) · ACT@LAB-01//EX-03//capture — Capture a working switch and a missing script with separate streams and status. <a id="step-actlab-01ex-03capture"></a>[Operations](evidence.md#op-actlab-01ex-03capture)<br>**Expected observation** · Two labelled transcripts and a successful filename correction.                                                    | Guided practice         |
|      30 | **Student practice** · [EX@LAB-01//EX-03 · 3. Diagnose a failed run](brief.md#exlab-01ex-03) · ACT@LAB-01//EX-03//compare — Review the staged change, compare both cases and reverse the patch.<br>After ACT@LAB-01//EX-03//capture <a id="step-actlab-01ex-03compare"></a>[Operations](evidence.md#op-actlab-01ex-03compare)<br>**Expected observation** · Staged update excluding logs, wrong counts, status, diagnostic comparison and restored B. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-01//EX-03//classify

Which run failed to start the script and which completed with a wrong tally?

[Assessment evidence](evidence.md#checklab-01ex-03classify)
