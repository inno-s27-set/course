<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/missing_minutes.ncl or its imports instead.
Regenerate with build.py.
-->

# Three explanations for a shortened journey

A fictional trip planner shows 60 minutes for a direct journey from 09:00 to 10:15 on the same day in UTC.
The published timetable gives 75 minutes.
The browser reports HTTP 200.

## Predict the first disagreement

Hold the trip ID, timetable edition and build fixed.
Consider three possible faults acting separately.

| Explanation                       | Stored arrival | API duration | Page duration |
| --------------------------------- | -------------- | ------------ | ------------- |
| Import lost the last 15 minutes   | 10:00          | 60           | 60            |
| Service discarded part of an hour | 10:15          | 60           | 60            |
| Page rounded down                 | 10:15          | 75           | 60            |

The page alone agrees with all three.
Start with the response because it separates a display fault from both upstream explanations.

## Match the evidence

Request j31 on build 7 returns 60 minutes.
The handler event for j31 identifies trip 81 and edition 4.
A read of the fixed edition returns 09:00 and 10:15 for trip 81.
That weakens the import explanation, but the handler could have read a stale copy.

Replay in isolation with request j32.
Inspect the actual service arguments.
They are 09:00 and 10:15.
The service returns 60 before encoding.
It takes whole hours from the elapsed interval and multiplies by 60.

## Challenge the calculation

If the service drops the remainder, changing only the arrival to 10:45 should still produce 60 instead of 105.
In a disposable fixture, request j33 returns 60.
With arrival at 11:00, j34 returns 120 as required.
The executed calculation explains both the lost minutes and the passing whole-hour case.
The replay establishes the mechanism on build 7 with these inputs.
It leaves journeys across midnight untested.

Topics · [Investigating a failure](../investigation.md) · [Following requests through telemetry](../observability.md) · [Recording and justifying conclusions](../evidence.md)

Terms · [Hypothesis](../investigation.md#hypothesis) · [A shared prediction cannot distinguish two explanations](../investigation.md#shared_prediction) · [Observation](../evidence.md#observation)

[All worked examples](README.md)
