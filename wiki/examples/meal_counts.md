<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/meal_counts.ncl or its imports instead.
Regenerate with build.py.
-->

# A meal change with the right total

On flight 42, two passengers ordered soup and one ordered rice.
Passenger 8 changes from soup to rice.
The kitchen still sees two soups and one rice.
A check for three meals passes.
Did the change persist?

## Predict the rows

With one current meal per flight and passenger, expect one soup and two rice meals after the switch.
Passenger 8 also ordered soup on flight 51.
That order should stay unchanged.

In this fictional reservation system, pause other writes.
Run the same read-only lookup before the switch and in a fresh session after commit.

```sql
SELECT flight_id, passenger_id, meal
FROM current_meals
WHERE flight_id IN (42, 51)
ORDER BY flight_id, passenger_id;
```

| Flight | Passenger | Before | After |
| ------ | --------- | ------ | ----- |
| 42     | 6         | soup   | soup  |
| 42     | 8         | soup   | rice  |
| 42     | 9         | rice   | rice  |
| 51     | 8         | soup   | soup  |

The change is visible to a second reader.
Group only flight 42 and compare each quantity with the prediction.

```sql
SELECT meal, COUNT(*) FROM current_meals
WHERE flight_id = 42 GROUP BY meal ORDER BY meal;
```

The query returns rice 2 and soup 1.
Including flight 51 would add an extra soup.
Counting distinct passengers within each meal in an event log would also count passenger 8 under both meals.
For a history, first select the latest accepted change for each pair using the documented order.
If the order is unknown, obtain a current-state view.

## Check the next boundary

The stored rows weigh against a lost write but leave the kitchen’s data source open.
Inspect the report timestamp.
It predates the change.
Request a fresh report without changing any orders.
It now shows one soup and two rice meals.
This explains the old printout.
If a fresh report still disagreed, compare the rows the reporting query actually returned with the quantities it calculated.

Topics · [Identifying rows and tracking changes](../database.md) · [Checking results and measuring time](../testing.md)

Terms · [Composite key](../database.md#composite_key) · [Current state and event history](../database.md#current_state_and_event_history) · [The latest accepted update determines a replacement value](../database.md#latest_accepted_update) · [Moving one item between groups preserves the total](../database.md#moving_preserves_total) · [Test oracle](../testing.md#test_oracle)

[All worked examples](README.md)
