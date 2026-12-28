let r = import "../../../../../../registry.ncl" in
let Exercise = import "../../../../../../labs/exercise.ncl" in
let concept = r.concepts.composite-key.id in
{
  minutes = 45,
  autochecker-eligible = true,
  checkpoint = {
    checks-order = ["observe"],
    checks.observe = {
      prompt = "Which stored rows explain the result?",
      kind = 'Demonstration,
      guidance = "guided",
      operations-order = ["compare"],
      operations.compare = { requires = {}, assesses = { concepts = [r.concepts.current-state-and-event-history] }, action = "Compare the choices with the events.", result = "Each voter has one final choice." },
      hint = "Compare the two events for Ana.",
      follow-ups = ["What if Ana voted in another poll?", "Which columns distinguish those rows?"],
      limitations = "This example does not test concurrent votes.",
      expected = "Match voter keys to their current choices.",
      ta-instructions = "Use the supplied example.",
    },
  },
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
  requires = [concept],
  activities-order = ["predict", "inspect"],
  activities = {
    predict = {
      operations-order = ["sketch-current-rows"],
      operations = {
        sketch-current-rows = {
          student-section = "Predict",
          guidance.student = "Start with an empty table.",
          troubleshooting.instructor = "If they keep both choices, ask which row changed.",
          action = "Sketch the current rows.",
          result = "Ana has B and Ben has A.",
          role = "guided",
          requires = {},
          practises = {},
          tools.supporting = [],
        },
      },
      minutes = 15,
      task = "Sketch the final rows.",
      support = "Supply the column names.",
      teaching = { "%{concept}" = "assume" },
    },
    inspect = {
      operations-order = ["run-poll-query", "record-evidence"],
      operations = {
        run-poll-query = {
          student-section = "Verify",
          guidance = {
            student = "Check which database you are connected to.",
            instructor = "Ask for the prediction before offering help.",
          },
          troubleshooting.student = "If no rows appear, check the poll number.",
          action = "Run the poll 7 query.",
          result = "The stored votes match the sketch.",
          role = "guided",
          requires = {},
          practises = {},
          tools.supporting = [r.tools.psql],
        },
        record-evidence = {
          student-section = "Evidence",
          guidance.instructor = "Leave the explanation to the student.",
          action = "Record the comparison.",
          result = "The explanation accounts for the overwritten choice.",
          role = "independent",
          requires = {},
          practises = {},
        },
      },
      minutes = 30,
      requires = ["predict"],
      task = "Run the query and explain the rows.",
      support = "Supply a read-only connection and the query.",
    },
  },
  capabilities = { seed = "Replay the three votes for poll 7." },
  instructor = { evidence = ["Ana has only B and Ben has only A. Ask which columns identify a vote."], notes = "Discuss the overwritten row after collection." },
} | Exercise
