let r = import "../../design/registry.ncl" in
let contracts = import "../../design/contracts.ncl" in
let Coverage = contracts.slide_coverage in
let activity_sections = {
  keys = {
    title = "Identity",
    slides = ["opening", "objectives", "preassess", "connections", "accounts"],
  },
  identify = {
    title = "Find the row",
    slides = ["mark", "key"],
  },
  lookup = {
    title = "Inspect a change",
    slides = ["filter", "join", "refresh"],
  },
  history = {
    title = "History and state",
    slides = ["events", "latest", "order"],
  },
  group = {
    reminder = "Keep the 2/0 result hidden until slide 18.",
    title = "Count by choice",
    slides = ["aggregate", "scope", "storage"],
  },
  "forecast-counts" = {
    title = "Check the result",
    slides = ["predict", "zero", "investigate", "transfer", "postassess", "summary"],
  },
}
in
let choices = fun a b =>
  {
    headers = ["Poll", "Voter", "Choice"],
    cells = ["41", "8", a, "41", "9", b, "42", "8", "A"],
  }
in
let initial = choices "B" "B" in
let switched = choices "A" "B" in
{
  document_title = "SET · Lecture 7 · Which votes count?",
  focus = "Compare a history of accepted votes with a view of current choices. Predict both counts before grouping by choice within one poll.",
  prompts = {
    "keys" = {
      stage = "Bridge · Objective · Pre-assessment · Participatory",
      software_need = "Project read-only pgAdmin on a separate database. Reset to voters 8 and 9 with the same name and B in 41, plus voter 8 with A in 42.",
      task = "Open with the wrong-split problem, state the four objectives, and collect ungraded baseline predictions without revealing answers. Then show how the application and pgAdmin read the same database. Trace a voter ID to its account. Explain how a composite key identifies one row when neither column suffices.",
      support = "Use polls 41 and 42 throughout the lecture. Ask students to explain how the same rule applies to the lab polls. Keep the pre-assessment individual and ungraded; revisit the same predictions in the post-assessment.",
      supplied = ["Schema and read-only current choices view"],
      decisions = [],
      results = ["Objectives stated and baseline predictions collected. A voter ID identifies an account. The pair of poll and voter IDs identifies a current choice."],
    },
    "identify" = {
      stage = "Explain",
      no_software = "Printed rows only.",
      task = "Mark the row that would change if voter 8 switches in poll 41.",
      support = "Show two accounts with the same display name. Ask for a reason before revealing the key.",
      supplied = ["Rows (41, 8, B), (41, 9, B) and (42, 8, A)"],
      decisions = ["Which columns rule out each other row?"],
      results = ["Only (41, 8) changes. Neither the name nor either ID alone isolates it."],
    },
    "lookup" = {
      stage = "Demonstrate",
      software_need = "Join accounts by voter ID. Change voter 8 to A in 41 and refresh in a separate session.",
      task = "Model SELECT and WHERE for voter 8 in poll 41, then join accounts by voter ID and show the name beside each ID.",
      support = "Leave a copy of this lookup available for the lab. Show how to refresh after a committed change.",
      supplied = ["Read-only SQL and the account join"],
      decisions = [],
      results = ["The filter returns one choice. The join adds a label without changing its identity."],
    },
    "history" = {
      stage = "Derive",
      no_software = "Paper history only.",
      task = "Derive the current choices from the order of accepted replacements. Predict A/B for both history and current choices in poll 41.",
      support = "Collect predictions before displaying the current view. Ask what information would be missing without the order.",
      supplied = ["Voters 8 and 9 chose B in 41, then 8 chose A in 41. Voter 8 also chose A in 42."],
      decisions = ["Which earlier choice is superseded? Which row belongs to another poll?"],
      results = ["History in 41 gives 1/2. Latest choices give 1/1. Without ordering, use the current view."],
    },
    "group" = {
      stage = "Compare",
      software_need = "Group current choices for 41 and across polls. Verify 1/1 versus 2/1, then switch voter 9 to A in 41 and verify 2/0.",
      task = "Show WHERE before GROUP BY choice and COUNT(*). Compare totals across polls and within 41. Explain why a switch preserves the total. Compare storing current choices with keeping a history.",
      support = "Keep the contributing IDs visible beside the aggregate. Ask which records would settle a dispute about an earlier vote.",
      supplied = ["Grouped query and current rows"],
      decisions = [],
      results = ["Both polls together give 2/1. Filtering to 41 removes the unrelated A."],
    },
    "forecast-counts" = {
      stage = "Participatory · Post-assessment · Summary",
      no_software = "Predict from supplied rows on paper.",
      task = "Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1. Then judge an unseen switch-back case alone and recap the identify-latest-group-oracle-locate chain.",
      support = "Ask pairs to name the next values to inspect if the total agrees. Keep the post-assessment individual: no neighbour discussion before answers are committed.",
      supplied = ["Same current view and query restricted to 41"],
      decisions = ["What counts should the API return? Could checking only the total catch this error?"],
      results = ["SQL returns one A group of two, so A/B is 2/0. Compare the service input and output because both totals are two. The same reported 1/1 is correct after voter 9 switches back, so judge the case shown, not the previous verdict."],
    },
  },
  sections = activity_sections,
  slides = {
    opening = {
      coverage | Coverage = {
        subject = "Correct total, wrong allocation",
        method = "Pose problem",
        level = 'Understand,
        teaching = {},
        boppps = "Bridge",
      },
      use_problem = true,
      lead = "Two people voted. The app reports two votes.",
      scores = ["A", "1", "B", "1"],
      cue = "What evidence would convince you that each vote went to the right choice?",
    },
    objectives = {
      coverage | Coverage = {
        subject = "Learning objectives: identify, latest, group, judge",
        method = "State objectives",
        level = 'Understand,
        teaching = {},
        boppps = "Objective",
      },
      title = "By the end, you will be able to …",
      steps = [
        "Identify one current choice by its poll and voter pair, even when display names repeat.",
        "Separate accepted-event history from current choices: the latest accepted choice per pair counts.",
        "Group current choices within one poll, and explain why a switch preserves the total but removing the poll filter does not.",
        "Judge reported counts choice by choice, including zero, and say which stored row or service stage to inspect next.",
      ],
      cue = "These are the moves in Lab 7, Exercises 2–4. We will test them again on an unseen case at the end.",
    },
    preassess = {
      coverage | Coverage = {
        subject = "Baseline predictions: changed row, current count, total-only check",
        method = "Pre-assess individually, ungraded, answers not revealed",
        level = 'Apply,
        teaching = {},
        boppps = "Pre-assessment",
      },
      title = "Before we learn it: your first predictions",
      columns = [
        initial,
        {
          paragraphs = [
            "Rows at left. *No grades* — we revisit these at the end.",
          ],
          steps = [
            "Voter 8 switches B → A in poll 41. Which row changes?",
            "A/B in poll 41 before and after, current choices only?",
            "Both choose A, app says 1/1. Does the total catch it?",
          ],
        }
      ],
      cue = "Vote alone in under a minute; mark anything you are unsure of.",
    },
    connections = {
      coverage | Coverage = {
        subject = "App and read-only database sessions",
        method = "Trace",
        level = 'Understand,
        teaching = {},
        boppps = "Participatory",
        connection = "The app writes a choice. A second connection reads the committed row.",
      },
      title = "Two ways to see the same vote",
      columns = [
        { heading = "Lecture Polls", text = "A voter submits a choice. The service writes it to PostgreSQL." },
        { heading = "pgAdmin", text = "We use a separate, read-only connection to inspect committed rows.", warm = true },
      ],
      footer = "Both connections point to the same demonstration database; a row is visible in the second session only after it commits.",
      cue = "Find the database name in each connection. What would a different database tell us?",
    },
    accounts = {
      coverage | Coverage = {
        subject = "Account IDs, names and composite keys",
        method = "Demonstrate",
        level = 'Understand,
        teaching = { "%{r.concepts.composite_key.id}" = "introduce" },
        boppps = "Participatory",
      },
      title = "Two voters share a name",
      columns = [
        { label = "ACCOUNTS", headers = ["ID", "Name"], cells = ["8", "Sam", "9", "Sam"] },
        initial & { label = "CURRENT VOTES" },
      ],
      footer = "A composite key uses multiple columns together to identify one row.",
      cue = "Follow voter 8 back to the account table. Could “Sam” identify the account?",
    },
    mark = {
      coverage | Coverage = {
        subject = "Identify the changed row",
        method = "Mark rows",
        level = 'Apply,
        teaching = { "%{r.concepts.composite_key.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "Which row will change?",
      columns = [
        initial,
        {
          paragraphs = [
            "Voter *8* switches from B to A in poll *41*.",
            "Circle one row on paper. For each remaining row, underline the value that rules it out.",
          ],
        }
      ],
      cue = "Compare your reasons with a neighbour before we reveal the answer.",
    },
    key = {
      coverage | Coverage = {
        subject = "Why both IDs are necessary",
        method = "Explain exclusions",
        level = 'Analyze,
        teaching = { "%{r.concepts.composite_key.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "The pair identifies one current choice",
      columns = [
        initial,
        {
          paragraphs = [
            "*Poll 41 alone* keeps both voters.",
            "*Voter 8 alone* keeps both polls.",
            "*Together*, they select the first row. Its choice can change while the pair stays fixed.",
          ],
        }
      ],
      cue = "This pair is a composite key for current choices. Could it identify a single event in a history?",
    },
    filter = {
      coverage | Coverage = {
        subject = "Filter by poll and voter",
        method = "Run SQL",
        level = 'Apply,
        teaching = { "%{r.competencies.inspect_stored_state}" = "introduce" },
        boppps = "Participatory",
      },
      title = "Look up the choice before the switch",
      sql = "lookup.sql",
      headers = ["Poll", "Voter", "Choice"],
      cells = ["41", "8", "B"],
      cue = "SELECT picks columns. WHERE keeps rows that meet both conditions.",
    },
    join = {
      coverage | Coverage = {
        subject = "Join accounts by voter ID",
        method = "Run SQL",
        level = 'Apply,
        teaching = { "%{r.competencies.inspect_stored_state}" = "introduce" },
        boppps = "Participatory",
        connection = "The voter ID connects a choice to its account even when names repeat.",
      },
      title = "Attach the account name",
      sql = "join.sql",
      footer = "Each voter ID matches one account. Both rows display Sam.",
      cue = "Why would looking up Sam by name give us two possible accounts?",
    },
    refresh = {
      coverage | Coverage = {
        subject = "Visibility after commit",
        method = "Compare rows",
        level = 'Analyze,
        teaching = { "%{r.competencies.inspect_stored_state}" = "introduce" },
        boppps = "Participatory",
      },
      title = "Has the switch reached storage?",
      columns = [
        initial & { label = "BEFORE" },
        switched & { label = "AFTER COMMIT AND REFRESH" },
      ],
      cue = "Run the lookup again in pgAdmin. Which two unchanged rows help rule out a wider update?",
    },
    events = {
      coverage | Coverage = {
        subject = "Accepted events and current choices",
        method = "Predict counts",
        level = 'Apply,
        teaching = { "%{r.concepts.current_state_and_event_history.id}" = "guided", "%{r.principles.latest_accepted_update.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "Count the same history two ways",
      columns = [
        {
          headers = ["Step", "Poll", "Voter", "Pick"],
          cells = ["1", "41", "8", "B", "2", "41", "9", "B", "3", "41", "8", "A", "4", "42", "8", "A"],
        },
        {
          paragraphs = ["Work on paper for *poll 41*."],
          steps = ["Count every accepted event.", "Count each voter’s latest choice."],
          footer = "Write both answers in A/B order.",
        },
      ],
      cue = "Which event does a later one replace? Which event belongs to a different poll?",
    },
    latest = {
      coverage | Coverage = {
        subject = "Which vote was replaced",
        method = "Compare tallies",
        level = 'Analyze,
        teaching = { "%{r.concepts.current_state_and_event_history.id}" = "guided", "%{r.principles.latest_accepted_update.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "Three events, two current choices",
      columns = [
        {
          label = "ACCEPTED EVENTS · POLL 41",
          highlight = "A 1  /  B 2",
          warm = true,
          text = "Voter 8 chose B and later A. Voter 9 chose B.",
        },
        {
          label = "CURRENT CHOICES · POLL 41",
          highlight = "A 1  /  B 1",
          text = "Voter 8 contributes A. Voter 9 contributes B.",
        },
      ],
      cue = "Counting distinct voters separately inside A and B would still include voter 8 twice.",
    },
    order = {
      coverage | Coverage = {
        subject = "Ambiguous history without order",
        method = "Reverse events",
        level = 'Analyze,
        teaching = { "%{r.principles.latest_accepted_update.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "What if we lose the order?",
      columns = [
        { heading = "History I", text = "Voter 8 chose B → A." },
        { heading = "History II", text = "Voter 8 chose A → B.", warm = true },
      ],
      footer = "Both histories contain the same two events. They end on different choices.",
      cue = "Use a reliable acceptance order or a current view. The order rows appear on screen is no guarantee.",
    },
    aggregate = {
      coverage | Coverage = {
        subject = "Count current choices by group",
        method = "Run SQL",
        level = 'Apply,
        teaching = { "%{r.competencies.reconcile_metric}" = "introduce" },
        boppps = "Participatory",
      },
      title = "Group the current choices for poll 41",
      columns = [
        { sql = "count.sql" },
        {
          label = "INPUT TO EACH GROUP",
          headers = ["Choice", "Voter", "Votes"],
          cells = ["A", "8", "1", "B", "9", "1"],
          footer = "The voter IDs explain each count.",
        },
      ],
      cue = "WHERE selects the poll. GROUP BY forms one group per choice. COUNT(*) counts rows in each group.",
    },
    scope = {
      coverage | Coverage = {
        subject = "Switching votes vs. adding rows",
        method = "Vary filter",
        level = 'Analyze,
        teaching = { "%{r.principles.moving_preserves_total.id}" = "introduce" },
        boppps = "Participatory",
      },
      title = "Where did the extra A come from?",
      columns = [
        switched,
        {
          paragraphs = [
            "*Across both polls*\nA gets two rows from voter 8. B gets one from voter 9.",
            "*Only poll 41*\nThe filter excludes voter 8’s A in poll 42. That leaves A 1 / B 1.",
          ],
        }
      ],
      cue = "A switch moves one vote between groups. Why does removing WHERE change the total?",
    },
    storage = {
      coverage | Coverage = {
        subject = "Current rows or ordered history",
        method = "Weigh tradeoffs",
        level = 'Evaluate,
        teaching = { "%{r.concepts.current_state_and_event_history.id}" = "introduce" },
        boppps = "Participatory",
        tradeoff = {
          question = "What should we keep after a switch?",
          current = "Keep one row per voter and poll. Counting is simple, but the previous choice disappears.",
          history = "Keep every accepted change. We can replay a dispute, but a tally needs the latest event per key.",
        },
      },
      title = coverage.tradeoff.question,
      columns = [
        { heading = "Current choices only", text = coverage.tradeoff.current },
        { heading = "Ordered history", text = coverage.tradeoff.history, warm = true },
      ],
      cue = "Yesterday’s vote is disputed. Which records would let you reconstruct it?",
    },
    predict = {
      coverage | Coverage = {
        subject = "Total and per-choice test oracles",
        method = "Predict and judge",
        level = 'Evaluate,
        teaching = { "%{r.concepts.test_oracle.id}" = "guided", "%{r.principles.moving_preserves_total.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "Now voter 9 switches to A",
      columns = [
        choices "A" "A",
        {
          paragraphs = ["*Predict before running SQL.*"],
          steps = [
            "Sketch the groups for poll 41.",
            "Write the expected API counts.",
            "The API reports A 1 / B 1. Would a total-only test pass?",
          ],
        }
      ],
      cue = "Your test oracle decides what passes. Which values must it compare?",
    },
    zero = {
      coverage | Coverage = {
        subject = "Absent group and zero count",
        method = "Compare outputs",
        level = 'Analyze,
        teaching = { "%{r.concepts.test_oracle.id}" = "guided" },
        boppps = "Participatory",
        connection = "The API must report zero even when SQL returns no group for a choice.",
      },
      title = "One SQL group, two API counts",
      columns = [
        {
          label = "SQL RESULT · POLL 41",
          headers = ["Choice", "Votes"],
          cells = ["A", "2"],
          footer = "Both voters chose A. No row forms a B group.",
        },
        {
          label = "API CONTRACT",
          headers = ["Choice", "Votes"],
          cells = ["A", "2", "B", "0"],
          footer = "Report zero for the absent choice.",
        },
      ],
      cue = "A 1 / B 1 also sums to two. A check that compares only totals accepts the wrong result.",
    },
    investigate = {
      coverage | Coverage = {
        subject = "Service inputs and outputs",
        method = "Trace discrepancy",
        level = 'Analyze,
        teaching = { "%{r.competencies.diagnose_discrepancy}" = "guided" },
        boppps = "Participatory",
        connection = "Trace the stored choices through the tally to the API response.",
      },
      title = "Where did the counts diverge?",
      columns = [
        {
          heading = "Inspect the service input",
          text = "Did the tally receive both A rows for poll 41? If it received A and B, trace the read.",
        },
        {
          heading = "Inspect the service output",
          warm = true,
          text = "If A and A went in but 1/1 came out, inspect how the tally assigns votes.",
        },
      ],
      cue = "If the tally returned 2/0, follow that result to the API response. The database alone cannot locate the fault.",
    },
    transfer = {
      coverage | Coverage = {
        subject = "Lost write or counting error",
        method = "Choose evidence",
        level = 'Analyze,
        teaching = { "%{r.concepts.test_oracle.id}" = "guided" },
        boppps = "Participatory",
      },
      title = "What would you check in the lab?",
      paragraphs = ["A voter changes their choice. The total stays the same."],
      steps = [
        "Identify the poll and voter. Pick an unchanged row as a control.",
        "Predict both counts before and after the switch.",
        "Compare the stored choices with the response for that request.",
      ],
      cue = "Write down one observation that would distinguish a lost write from a counting error.",
    },
    postassess = {
      coverage | Coverage = {
        subject = "Unseen switch-back case judged with a per-choice oracle",
        method = "Post-assess independently, answers committed before discussion",
        level = 'Evaluate,
        teaching = {},
        boppps = "Post-assessment",
      },
      title = "New case, alone: voter 9 switches back",
      columns = [
        switched & { label = "NOW STORED" },
        {
          paragraphs = [
            "Voter 9 switched back to B. Work alone.",
          ],
          steps = [
            "Current rows in poll 41? Name rows excluded, and why.",
            "Predict SQL groups and API A/B for poll 41.",
            "App says 1/1. Judge: total? per choice? Next if wrong?",
          ],
        }
      ],
      cue = "Commit before comparing with a neighbour.",
    },
    summary = {
      coverage | Coverage = {
        subject = "Recap chain: identify, latest, group, judge, locate",
        method = "Summarize and preview lab evidence",
        level = 'Analyze,
        teaching = {},
        boppps = "Summary",
      },
      title = "Which votes count? The chain for the lab",
      steps = [
        "Identify: poll + voter pair. A name or single ID alone isolates nothing.",
        "Latest wins per pair: history counts all events, current choices count once — order decides.",
        "Filter, then group: a switch moves a vote (total preserved); another poll's row follows the filter.",
        "Judge per choice, including zero: a correct total accepts a wrong 1/1 split.",
        "Locate: stored row → tally input → tally output → API response.",
      ],
      cue = "Lab 7, Exercises 2–4: prediction, stored rows, response — separate a lost write from a counting error.",
    },
  },
}
