fun r => {
  title = "Identifying rows and tracking changes",
  sections = [
    {
      key = "composite_key", kind = "concept", course_id = "CONCEPT-009",
      title = "Composite key",
      definition = m%"
        A composite key is a minimal set of two or more columns whose values together identify one row.
        A combination that happens to be unique in a sample needs a uniqueness guarantee to serve as a key.
      "%,
      example = "In a table of current seat reservations, seat 12 can appear on many flights and one flight has many seats. A primary key on `(flight_id, seat_number)` allows only one reservation for each seat on each flight.",
    },
    {
      key = "current_state_and_event_history", kind = "concept", course_id = "CONCEPT-010",
      title = "Current state and event history",
      definition = m%"
        Current state describes what holds now. An event history records changes over time.
        Several events can contribute to one current value, and different histories can end in the same state.
      "%,
      example = "A seat is available now. It may have been free all day, or someone may have booked it and then cancelled. A log of bookings and cancellations distinguishes those cases.",
      related = [r.concepts.database.composite_key],
    },
  ],
}
