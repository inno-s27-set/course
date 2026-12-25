let r = import "registry.ncl" in
{
  id = "TOPIC:database",

  concepts = {
    composite_key = {
      id = "CONCEPT@TOPIC:database//composite_key",
      key = "composite_key",
      kind = "concept",
      course_term = true,
      title = "Composite key",
      definition = m%"
        A composite key is a minimal set of two or more columns whose values together identify one row.
        A combination that happens to be unique in a sample needs a uniqueness guarantee to serve as a key.
      "%,
      examples = [
        {
          body = m%"
          In a table of current seat reservations, seat 12 can appear on many flights and one flight has many seats.
          A primary key on `(flight_id, seat_number)` allows only one reservation for each seat on each flight.
        "%
        },
        {
          context = "Lecture Polls",
          body = m%"
          In a view with one current choice per poll and voter, the pair identifies a row.
          A voter can appear in several polls.
          The same pair can recur in a history of changes.
        "%
        },
      ],
    },
    current_state_and_event_history = {
      id = "CONCEPT@TOPIC:database//current_state_and_event_history",
      key = "current_state_and_event_history",
      kind = "concept",
      course_term = true,
      title = "Current state and event history",
      definition = m%"
        Current state describes what holds now.
        An event history records changes over time.
        Several events can contribute to one current value, and different histories can end in the same state.
      "%,
      examples = [
        {
          body = m%"
          A seat is available now.
          It may have been free all day, or someone may have booked it and then cancelled.
          A log of bookings and cancellations distinguishes those cases.
        "%
        },
        {
          context = "Lecture Polls",
          body = m%"
          A current choice of B could be the first vote or a switch from A.
          The accepted events distinguish those histories.
        "%
        },
      ],
      related = [r.concepts.database.composite_key.id],
    },
  },

  principles = {
    latest_accepted_update = {
      id = "PRIN@TOPIC:database//latest_accepted_update",
      key = "latest_accepted_update",
      kind = "principle",
      course_term = true,
      title = "The latest accepted update determines a replacement value",
      definition = m%"
        When each accepted update replaces a value, the last accepted update for each key gives its current value.
        Conflicting updates need a reliable order.
        For increments, the last change alone cannot tell you the total.
      "%,
      examples = [
        {
          body = m%"
        A passenger reserves seat 12A and then switches to 14B.
        If both requests succeed in that order, the current seat is 14B.
        Reverse the order and it is 12A.
        Query the current reservation for that passenger and flight to check each prediction.
      "%
        }
      ],
      related = [r.concepts.database.composite_key.id, r.concepts.database.current_state_and_event_history.id],
    },
    moving_preserves_total = {
      id = "PRIN@TOPIC:database//moving_preserves_total",
      key = "moving_preserves_total",
      kind = "principle",
      course_term = true,
      title = "Moving one item between groups preserves the total",
      definition = m%"
        If each item belongs to exactly one group, moving an item subtracts one from one count and adds one to another.
        Checking the total alone cannot detect a move to the wrong group.
      "%,
      examples = [
        {
          body = m%"
        Two passengers sit in different rows.
        Move the second passenger into the first row.
        Group the current reservations by row in a read-only query.
        The counts change from 1 and 1 to 2 and 0, with two passengers in either case.
        Count a missing row as zero.
        Adding a third passenger instead raises the total by one.
      "%
        }
      ],
      related = [r.concepts.testing.test_oracle.id],
    },
  },

  tools = {
    psql = {
      id = "TOOL@TOPIC:database//psql",
      key = "psql",
      kind = "tool",
      course_term = true,
      title = "psql",
      definition = m%"
        psql is a command-line client for PostgreSQL.
        It sends SQL statements to the server and displays results and error messages.
      "%,
    },
    pgadmin = {
      id = "TOOL@TOPIC:database//pgadmin",
      key = "pgadmin",
      kind = "tool",
      course_term = true,
      title = "pgAdmin",
      definition = m%"
        pgAdmin is a graphical administration and query tool for PostgreSQL.
        It displays database objects and query results.
      "%,
    },
    postgresql = {
      id = "TOOL@TOPIC:database//postgresql",
      key = "postgresql",
      kind = "tool",
      course_term = true,
      title = "PostgreSQL",
      definition = m%"
        PostgreSQL is a relational database management system.
        Its server stores data in tables and executes SQL statements sent by clients such as psql and pgAdmin.
      "%,
    },
  },

  article = {
    title = "Identifying rows and tracking changes",
    sections = [
      concepts.composite_key,
      concepts.current_state_and_event_history,
      principles.latest_accepted_update,
      principles.moving_preserves_total,
      {
        title = "Read a stored result",
        introduction = m%"
          PostgreSQL serves SQL queries from clients such as an application, pgAdmin or the psql terminal.
          Check the database and schema in each client.
          A table has named columns and rows.
          A primary key identifies a row.
          A foreign key requires a referenced value to exist when the referencing value is present.

          Use `WHERE` to restrict the rows, `SELECT` to choose the columns and `ORDER BY` for a predictable display.
          A `JOIN` matches rows across tables.
          Join on identifiers because two people can share a name.
          Check how many rows match each key before using `COUNT(*)` to count rows per group.
          A group with no rows can be absent from the result.

          A migration changes the schema or data.
          Seed data supplies known starting records.
          A transaction groups changes so they commit together or roll back together.
          After a commit, start a fresh read in a separate session to check what other clients can see.
          If a stored value is correct but the response is wrong, compare the query result, the calculation inputs and its output for the same request.
        "%,
        examples = [
          {
            body = m%"
          A returned book must have a return date.
          An empty date violates that rule for a returned book, but is expected for a loan still in progress.
          The row reveals the inconsistency.
          To explain it, trace the write that set the status.
        "%
          }
        ],
      },
      tools.psql,
      tools.pgadmin,
      tools.postgresql,
    ],
  },
}
