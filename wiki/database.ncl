fun r => {
  title = "Identifying rows and tracking changes",
  sections = [
    {
      key = "composite_key", kind = "concept", course_term = true,
      title = "Composite key",
      definition = m%"
        A composite key is a minimal set of two or more columns whose values together identify one row.
        A combination that happens to be unique in a sample needs a uniqueness guarantee to serve as a key.
      "%,
      examples = [{body = "In a table of current seat reservations, seat 12 can appear on many flights and one flight has many seats. A primary key on `(flight_id, seat_number)` allows only one reservation for each seat on each flight."}],
    },
    {
      key = "current_state_and_event_history", kind = "concept", course_term = true,
      title = "Current state and event history",
      definition = m%"
        Current state describes what holds now. An event history records changes over time.
        Several events can contribute to one current value, and different histories can end in the same state.
      "%,
      examples = [{body = "A seat is available now. It may have been free all day, or someone may have booked it and then cancelled. A log of bookings and cancellations distinguishes those cases."}],
      related = [r.concepts.database.composite_key],
    },
    {
      key = "latest_accepted_update", kind = "principle", course_term = true,
      title = "The latest accepted update determines a replacement value",
      definition = "When each accepted update replaces a value, the last accepted update for each key gives its current value. Conflicting updates need a reliable order. For increments, the last change alone cannot tell you the total.",
      examples = [{body = "A passenger reserves seat 12A and then switches to 14B. If both requests succeed in that order, the current seat is 14B. Reverse the order and it is 12A. Query the current reservation for that passenger and flight to check each prediction."}],
      related = [r.concepts.database.composite_key, r.concepts.database.current_state_and_event_history],
    },
    {
      key = "moving_preserves_total", kind = "principle", course_term = true,
      title = "Moving one item between groups preserves the total",
      definition = "If each item belongs to exactly one group, moving an item subtracts one from one count and adds one to another. Checking the total alone cannot detect a move to the wrong group.",
      examples = [{body = "Two passengers sit in different rows. Move the second passenger into the first row. Group the current reservations by row in a read-only query. The counts change from 1 and 1 to 2 and 0, with two passengers in either case. Count a missing row as zero. Adding a third passenger instead raises the total by one."}],
      related = [r.concepts.testing.test_oracle],
    },
  ],
}
