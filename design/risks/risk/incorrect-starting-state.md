---
status: open
iteration: "S27"
owner: "Release owner unassigned"
likelihood: medium
impact: high
---

<!--
This file is generated. Do not edit it directly.
Edit design/risks/risk/incorrect-starting-state.ncl or its imports instead.
Regenerate with render_risk_records.py.
-->

# RISK:incorrect-starting-state · Published variants contain the wrong starting state

Independent branches can miss a shared fix or export private history, so students may receive a broken fixture or a revealed solution.

## Likelihood

The [release trial](../../labs/lifecycle.md#prepare-and-publish-a-lab) requires selective updates and fresh exports.
Reproduction has yet to be demonstrated.

## Impact

An entire group could lose comparable practice under [CON:consistent-delivery](../../constraints/con/consistent-delivery.md) or see the answer before demonstrating [TOS:cohort-attainment](../../threshold-of-success/tos/cohort-attainment.md).

## Response to test

### Review trigger

Review before publication and after each shared correction.
Stop on a missing intended fault, unexpected history or exposed answer.

### Prevention

Record base and branch revisions, required history and expected failing and passing cases per release.

### If triggered

Withdraw the export, rebuild from verified revisions and replace any exposed assessment case.

### Verification

Apply one fix to two branches, independently reproduce both exports and inspect student-visible history and behavior from clean forks.

### Remaining exposure

Withdrawal cannot erase copies already shared under [ASM:undisclosed-help](../../assumptions/asm/undisclosed-help.md).

## Next review

Next review proposed for 2027-01-11 or at the trigger, whichever comes first.
See [review responsibilities](../README.md#s27-review) and TASK-91.
