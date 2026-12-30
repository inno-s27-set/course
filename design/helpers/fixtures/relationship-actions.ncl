# Hypothetical schedule. Keep prerequisite recall separate from prediction.
let c = import "../../contracts.ncl" in
let r = import "../../registry.ncl" in
let rule = r.principles.latest-accepted-update in
let key = r.concepts.composite-key in
let inspect = r.competencies.inspect-stored-state.indicators in
let predict = {
  requires.knowledge.recall = [rule],
  assesses.knowledge.apply = [rule],
  action = "Predict the stored vote after the switch.",
  result = "The row contains B.",
}
in
let quiz =
  {
    id = "QUIZ-07",
    checks-order = ["switch", "unmapped"],
    checks =
      let question = {
        week = 6,
        competency = r.competencies.inspect-stored-state.id,
        level = "Apply",
        sampling = { guidance = "independent", scope = "Private scope.", support = "Private help.", performance = "apply" },
        prompt = "Which vote remains?",
        expected = "B.",
        no-software = "Printed choices.",
        operations-order = ["select"],
      }
      in
      {
        switch = question & { operations.select = predict },
        unmapped =
          question
          & {
            operations.select = {
              requires.knowledge.recognize = [key],
              assesses = {},
              review-gap = "Private mapping rationale.",
              action = "Select a response.",
              result = "One option marked.",
            },
          },
      },
  } | (import "../../assessment/quiz.ncl")
in
{
  quiz-questions = c.ordered quiz.checks-order quiz.checks,
  lecture =
    {
      plan = "PLAN-07",
      activities-order = ["show", "try"],
      activities.show = {
        actor = "staff",
        minutes = 2,
        task = "Model a switch.",
        support = "Diagram.",
        operations-order = ["model"],
        operations.model = {
          role = "introduce",
          action = "Trace a switch.",
          result = "Updated diagram.",
          requires = {},
          introduces.knowledge = [key, rule],
          observations = ["The voter stays the same."],
        },
      },
      activities.try = {
        actor = "student",
        minutes = 3,
        task = "Predict a vote.",
        support = "Marked rows.",
        operations-order = ["predict"],
        operations.predict = {
          role = "guided",
          action = "Predict and justify.",
          result = "B replaces A.",
          requires.knowledge.recall = [rule],
          practises.knowledge.apply = [rule],
          practises.knowledge.explain = [key, rule],
          practises.levels = [inspect.compare-rows.levels.basic],
          changed-case = true,
        },
      },
    } | c.lecture,
  lab =
    (import "../../labs/schedule.ncl")
      "LAB-07"
      {
        intro = "Inspect votes.",
        minutes = 5,
        routine = false,
        exercises.EX-01 = {
          draft = true,
          minutes = 5,
          student = { title = "Votes", sections = [{ heading = "Inspect", text = "Compare votes." }] },
          activities-order = ["inspect"],
          activities.inspect = {
            minutes = 5,
            task = "Inspect the two rows.",
            operations-order = ["query", "compare"],
            operations.query = {
              role = "assume",
              action = "Run the supplied query.",
              result = "Two rows.",
              requires.knowledge.recognize = [key],
              requires.levels = [inspect.query-psql.levels.basic],
              practises = {},
            },
            operations.compare = {
              role = "independent",
              action = "Choose the relevant rows.",
              result = "Matching keys.",
              requires = {},
              practises.knowledge.apply = [key],
              practises.levels = [inspect.compare-rows.levels.intermediate],
            },
          },
          checkpoint = {
            checks-order = ["compare"],
            checks.compare = {
              kind = 'OralExplanation,
              guidance = "guided",
              prompt = "Predict the row, then justify and verify your prediction.",
              expected = "Match the latest choice to the key.",
              operations-order = ["predict", "justify"],
              operations.predict = predict,
              operations.justify = {
                action = "Explain why B replaces A and predict a second switch.",
                result = "The same key now identifies the new vote.",
                requires = {},
                assesses.knowledge.explain = [key, rule],
                assesses.knowledge.apply = [rule],
                assesses.levels = [inspect.compare-rows.levels.basic],
              },
            },
          },
        },
      },
}
