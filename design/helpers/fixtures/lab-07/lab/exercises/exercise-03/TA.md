<!--
This file is generated. Do not edit it directly.
Edit design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl or its imports instead.
Regenerate with render_lab_readmes.py.
-->

# Check the stored votes

[Lab guide](../../../TA.md) · [Student instructions](README.md)

## Predict

Start with an empty table.

Ana votes A and then B.
Ben votes A.
Predict the current rows for poll 7.

> [!NOTE]
> **TA · Expected result**
>
> Ana has B and Ben has A.

> [!NOTE]
> **TA · Troubleshooting**
>
> If they keep both choices, ask which row changed.

## Verify

Check which database you are connected to.

> [!NOTE]
> **TA · Guidance**
>
> Ask for the prediction before offering help.

In psql run `SELECT voter, choice FROM votes WHERE poll_id = 7;` and explain any difference from your prediction.

> [!NOTE]
> **TA · Expected result**
>
> The stored votes match the sketch.

If no rows appear, check the poll number.

## Evidence

> [!NOTE]
> **TA · Guidance**
>
> Leave the explanation to the student.

Submit your predicted rows and the query output alongside your explanation.

> [!NOTE]
> **TA · Expected result**
>
> The explanation accounts for the overwritten choice.

## Exercise checkpoint

1. Which stored rows explain the result?

> [!NOTE]
> **TA · Question 1**
>
> Use the supplied example.
>
> **Acceptable answer** Match voter keys to their current choices.
>
> **One possible method**
>
> 1. Compare the choices with the events. Each voter has one final choice.
>
> **Hint** Compare the two events for Ana.
>
> **Optional follow-up questions**
>
> 1. What if Ana voted in another poll?
> 2. Which columns distinguish those rows?
>
> **Evidence limits** This example does not test concurrent votes.

Submit your work for this exercise to the autochecker.
