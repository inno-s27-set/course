<!--
This file is generated. Do not edit it directly.
Edit design/helpers/fixtures/lab-07/lab/exercises/exercise-03/exercise.ncl or its imports instead.
Regenerate with render_lab_readmes.py.
-->

# Check the stored votes

## Predict

Start with an empty table.

Ana votes A and then B.
Ben votes A.
Predict the current rows for poll 7.

## Verify

Check which database you are connected to.

In psql run `SELECT voter, choice FROM votes WHERE poll_id = 7;` and explain any difference from your prediction.

If no rows appear, check the poll number.

## Evidence

Submit your predicted rows and the query output alongside your explanation.

## Exercise checkpoint

**Check your understanding**

A TA may ask any of these questions.

1. Which stored rows explain the result?

Submit your work for this exercise to the autochecker.
