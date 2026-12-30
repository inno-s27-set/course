<!--
This file is generated. Do not edit it directly.
Edit design/plans/plan/PLAN-02/plan.ncl or its imports instead.
Regenerate with render_scope.py.
-->

# PLAN-02 · Week 2 · Activities

[Overview](README.md) · [Activities](activities.md) · [Evidence](evidence.md) · [Instructor brief](brief.md) · [Edit plan](plan.ncl)

## Activity schedule

### Lecture activities · 90 minutes

Did the tested merge answer both results links?

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                | Support and pilot notes                                                                                              |
| ------: | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
|      10 | **Staff demonstration** · opening-incident — Mark the parent, fault and branch tip on the incident timeline. <a id="step-opening-incident"></a>[Operations](evidence.md#op-opening-incident)<br>**Student decisions** · None<br>**Expected results** · The running process retains its start revision.                                                                                         | Label the process start separately.<br>**Supplied choices** · Two vote histories and a moving branch                 |
|      15 | **Staff demonstration** · trace-link — Follow both labels and compare returned IDs with Ana’s latest choice. <a id="step-trace-link"></a>[Operations](evidence.md#op-trace-link)<br>**Student decisions** · None<br>**Expected results** · The tally keeps B while the first link leads to 18.                                                                                                 | Highlight the mapping and tally independently.<br>**Supplied choices** · Browser and switch check                    |
|      25 | **Staff demonstration** · prepare-change — Model a blocked merge, approval and separate branch and main push logs. <a id="step-prepare-change"></a>[Operations](evidence.md#op-prepare-change)<br>**Student decisions** · None<br>**Expected results** · The approved head and merge differ and a skipped step gives no test result.                                                           | Mark event, ref, checkout and executed command.<br>**Supplied choices** · Reviewed reverse patch and a skipped check |
|      25 | **Staff demonstration** · verify-deployment — Compare the merge with each laptop response before and after VM replacement. <a id="step-verify-deployment"></a>[Operations](evidence.md#op-verify-deployment)<br>**Student decisions** · None<br>**Expected results** · Both links initially return 18 and only the merged process restores 17.                                                 | Display the SHA beside each returned poll.<br>**Supplied choices** · Main checkout with a stale server               |
|      15 | **Student practice** · compare-direct-push — Compare the reviewed timeline with a direct push of the same edit. <a id="step-compare-direct-push"></a>[Operations](evidence.md#op-compare-direct-push)<br>**Student decisions** · Which evidence disappears and when can review delay delivery?<br>**Expected results** · A direct push lacks peer approval and neither path proves deployment. | Mark which steps require a second person.<br>**Supplied choices** · Two printed timelines                            |

### Lab activities · 180 minutes

The 180-minute lab includes 100 minutes for the 4 exercises and 80 minutes for the shared routine.

### 1. Start the baseline · 10 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                          | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------- |
|      10 | **Student practice** · [EX@LAB-02//EX-01 · 1. Start the baseline](brief.md#exlab-02ex-01) · ACT@LAB-02//EX-01//baseline — Identify the baseline and follow both links from the list. <a id="step-actlab-02ex-01baseline"></a>[Operations](evidence.md#op-actlab-02ex-01baseline)<br>**Expected observation** · Two matching destinations and counts with the parent SHA. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-02//EX-01//baseline

Which revision answered each link and what makes this a working control?

[Assessment evidence](evidence.md#checklab-02ex-01baseline)

### 2. Trace the regression · 25 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                           | Support and pilot notes |
| ------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      25 | **Student practice** · [EX@LAB-02//EX-02 · 2. Trace the regression](brief.md#exlab-02ex-02) · ACT@LAB-02//EX-02//trace — Trace Ana’s overwrite and compare both responses with the parent and the supplied diff. <a id="step-actlab-02ex-02trace"></a>[Operations](evidence.md#op-actlab-02ex-02trace)<br>**Expected observation** · The second write keeps B but the changed link takes 17 to 18 while 18 stays correct. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-02//EX-02//trace

Which change explains the unexpected response despite a passing switch check?

[Assessment evidence](evidence.md#checklab-02ex-02trace)

### 3. Review the correction · 35 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                                        | Support and pilot notes |
| ------: | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      35 | **Student practice** · [EX@LAB-02//EX-03 · 3. Review the correction](brief.md#exlab-02ex-03) · ACT@LAB-02//EX-03//review — Apply the reverse patch, test both links, review in pairs and match each push log to its commit. <a id="step-actlab-02ex-03review"></a>[Operations](evidence.md#op-actlab-02ex-03review)<br>**Expected observation** · Only the mapping changes, the note stays local and each push checks the tally alone. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-02//EX-03//review

How do the staged diff, approval and two run logs establish what reached main and what was tested?

[Assessment evidence](evidence.md#checklab-02ex-03review)

### 4. Check staging · 30 minutes

| Minutes | Action and expected observation                                                                                                                                                                                                                                                                                                                                                                                       | Support and pilot notes |
| ------: | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------- |
|      30 | **Student practice** · [EX@LAB-02//EX-04 · 4. Check staging](brief.md#exlab-02ex-04) · ACT@LAB-02//EX-04//staging — Compare the laptop responses before and after deploying the merge to the VM. <a id="step-actlab-02ex-04staging"></a>[Operations](evidence.md#op-actlab-02ex-04staging)<br>**Expected observation** · The stale build sends both links to 18 and the tested merge restores 17 without changing 18. | Guided practice         |

**Exercise checkpoint**

#### CHECK@LAB-02//EX-04//staging

Which revision answered each link before and after replacement and what remains unverified?

[Assessment evidence](evidence.md#checklab-02ex-04staging)
