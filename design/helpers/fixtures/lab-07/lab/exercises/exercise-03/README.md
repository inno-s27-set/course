# Check the stored votes

## Predict

Ana votes A and then B.
Ben votes A.
Predict the current rows for poll 7.

## Verify

In psql run `SELECT voter, choice FROM votes WHERE poll_id = 7;` and explain any difference from your prediction.

## Evidence

Submit your predicted rows and the query output alongside your explanation.
