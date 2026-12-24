# Identifying rows and tracking changes

<a id="composite_key"></a>

## Composite key

A composite key is a minimal set of two or more columns whose values together identify one row.
A combination that happens to be unique in a sample needs a uniqueness guarantee to serve as a key.

In a table of current seat reservations, seat 12 can appear on many flights and one flight has many seats. A primary key on `(flight_id, seat_number)` allows only one reservation for each seat on each flight.

<a id="current_state_and_event_history"></a>

## Current state and event history

Current state describes what holds now. An event history records changes over time.
Several events can contribute to one current value, and different histories can end in the same state.

A seat is available now. It may have been free all day, or someone may have booked it and then cancelled. A log of bookings and cancellations distinguishes those cases.

See also · [Composite key](database.md#composite_key)

[All concepts](README.md#concepts)
