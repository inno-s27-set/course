let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
let key = r.concepts.composite_key in
{
  id = "EX-03",
  minutes = 45,
  student = {
    title = "Check the stored votes",
    sections = [
      {
        heading = "Predict",
        text = m%"
          Ana votes A and then B.
          Ben votes A.
          Predict the current rows for poll 7.
        "%,
      },
      {
        heading = "Verify",
        text = m%"
          In psql run `SELECT voter, choice FROM votes WHERE poll_id = 7;` and explain any difference from your prediction.
        "%,
      },
      {
        heading = "Evidence",
        text = m%"
          Submit your predicted rows and the query output alongside your explanation.
        "%,
      },
    ],
  },
  requires = [key],
  outcomes = [{
    id = "rows",
    level = "Analyze",
    requires = [],
    items = [key],
    targets = [r.competencies.inspect_stored_state],
    action = "Compare predicted and stored choices.",
    criterion = "Identify the row replaced by Ana’s second vote.",
    limit = "The snapshot cannot establish event order.",
    rationale = "A correct count can hide a wrong voter assignment.",
  }],
  activities = [
    {
      id = "predict",
      operations = [
        {
          action = "Sketch the current rows.",
          result = "Ana has B and Ben has A.",
          role = "guided",
          tools = [],
        },
      ],
      minutes = 15,
      task = "Sketch the final rows.",
      support = "Supply the column names.",
      outcomes = ["rows"],
      teaching = { "%{key}" = "assume" },
    },
    {
      id = "inspect",
      operations = [
        {
          action = "Run the poll 7 query.",
          result = "The stored votes match the sketch.",
          role = "guided",
          tools = [r.tools.psql],
        },
      ],
      minutes = 30,
      requires = ["predict"],
      task = "Run the query and explain the rows.",
      support = "Supply a read-only connection and the query.",
      outcomes = ["rows"],
    },
  ],
  capabilities = { seed = "Replay the three votes for poll 7." },
  instructor = { evidence = ["Ana has only B and Ben has only A. Ask which columns identify a vote."], notes = "Discuss the overwritten row after collection." },
} | Exercise
