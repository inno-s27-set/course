<!--
This file is generated. Do not edit it directly.
Edit wiki/examples/wrong_temperature.ncl or its imports instead.
Regenerate with build.py.
-->

# A greenhouse at 20 °F

A fictional greenhouse dashboard shows 20 °F for sensor 6.
Its fixed sample is 20 °C.
The API promises to return the requested unit.
Selecting Fahrenheit should give `20 × 9 / 5 + 32 = 68` and the label °F.
Is only the label wrong?

## Match the page to the server event

Clear the Network panel, disable browser caching and switch units once.
The fresh request for sensor 6 contains `unit=F`.
Its response carries ID `g42` and body `{"value":20,"unit":"F"}`.
The page agrees and no later response supersedes it.
The wrong value is already in the body.
A display change alone would leave other API clients with bad data.

Two requests arrived in the same second on this deployment.

| Request ID | Sensor | Requested unit | Event           |
| ---------- | ------ | -------------- | --------------- |
| g41        | 6      | C              | handler entered |
| g42        | 6      | F              | handler entered |

Match g42 by ID.
Its entry confirms the decoded unit but leaves the calculation unknown.
Without that ID, a search by time and sensor alone could lead us to the Celsius request.

## Follow the return path

Replay the Fahrenheit request on a private copy of the same build with the sample fixed.
The replay has its own ID.
Stop in the handler and step into the conversion service.
Both run in the same server process.

| Observation                               | Prediction | Replay   |
| ----------------------------------------- | ---------- | -------- |
| Repository returns the sample             | 20 °C      | 20 °C    |
| Service receives sample and target        | 20 °C, F   | 20 °C, F |
| Service returns a number                  | 68         | 20       |
| Handler encodes number and requested unit | 68 °F      | 20 °F    |

The caller passes the intended target.
The service compares it with the word `fahrenheit`, so `F` falls through to the branch that returns the original number.
If the service had returned 68, the next useful stop would have been the handler’s response mapping.

## Change one condition

Replay the same request again.
At service entry, use the debugger to replace `F` with `fahrenheit` for this call only.
The result becomes 68.
This supports a mismatch between the two interfaces.
The public API still promises to accept `F`.
After aligning the service with the documented codes, repeat through the browser with the original sample.
Verify 68 °F and then 20 °C in both the response and the page.
The second check catches a change that converts every request unconditionally.

Topics · [Client-server architecture](../architecture.md) · [Inspecting a web page](../browser.md) · [Debugging a backend request](../backend.md) · [Following requests through telemetry](../observability.md)

Terms · [Server (client-server architecture)](../architecture.md#server)

[All worked examples](README.md)
