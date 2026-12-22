let activity_sections = {
  keys = {
    title = "Identity",
    concepts = ["Account ID", "Display name"],
    slides = ["opening", "connections", "accounts"],
  },
  identify = {
    title = "Find the row",
    concepts = ["Composite key"],
    slides = ["mark", "key"],
  },
  lookup = {
    title = "Inspect a change",
    concepts = ["Predicate", "Join", "Committed change"],
    slides = ["filter", "join", "refresh"],
  },
  history = {
    title = "History and state",
    concepts = ["Accepted event", "Current choice"],
    principle = "Only the latest accepted choice per poll and voter contributes to the current tally.",
    slides = ["events", "latest", "order"],
  },
  group = {
    reminder = "Keep the 2/0 result hidden until slide 15.",
    title = "Count by choice",
    concepts = ["Group", "Count"],
    principle = "Filtering before grouping excludes rows from other polls.",
    slides = ["aggregate", "scope"],
  },
  "forecast-counts" = {
    title = "Check the result",
    concept_ids = ["CONCEPT-007"],
    principle = "Moving one vote between choices preserves the total.",
    slides = ["predict", "zero", "investigate", "transfer"],
  },
} in
let choices = fun a b => {
  headers = ["Poll", "Voter", "Choice"],
  cells = ["41", "8", a, "41", "9", b, "42", "8", "A"],
} in
let initial = choices "B" "B" in
let switched = choices "A" "B" in
{
  document_title = "SET · Lecture 7 · Which votes count?",
  focus = "Compare a history of accepted votes with a view of current choices. Predict both counts before grouping by choice within one poll.",
  prompts = {
    "keys" = {
      software_need = "Project read-only pgAdmin on a separate database. Reset to voters 8 and 9 with the same name and B in 41, plus voter 8 with A in 42.",
      task = "Show how the application and pgAdmin read the same database. Trace a voter ID from a current choice to the account table.",
      support = "Use polls 41 and 42 throughout the lecture. Ask students to explain how the same rule applies to the lab polls.",
      supplied = ["Schema and read-only current choices view"],
      decisions = [],
      results = ["A voter ID identifies an account. The pair of poll and voter IDs identifies a current choice."],
    },
    "identify" = {
      no_software = "Printed rows only.",
      task = "Mark the row that would change if voter 8 switches in poll 41.",
      support = "Show two accounts with the same display name. Ask for a reason before revealing the key.",
      supplied = ["Rows (41, 8, B), (41, 9, B) and (42, 8, A)"],
      decisions = ["Which columns rule out each other row?"],
      results = ["Only (41, 8) changes. Neither the name nor either ID alone isolates it."],
    },
    "lookup" = {
      software_need = "Join accounts by voter ID. Change voter 8 to A in 41 and refresh in a separate session.",
      task = "Model SELECT and WHERE for voter 8 in poll 41, then join accounts by voter ID and show the name beside each ID.",
      support = "Leave a copy of this lookup available for the lab. Show how to refresh after a committed change.",
      supplied = ["Read-only SQL and the account join"],
      decisions = [],
      results = ["The filter returns one choice. The join adds a label without changing its identity."],
    },
    "history" = {
      no_software = "Paper history only.",
      task = "Predict A/B for the accepted history and for current choices in poll 41.",
      support = "Collect predictions before displaying the current view. Ask what information would be missing without the order.",
      supplied = ["Voters 8 and 9 chose B in 41, then 8 chose A in 41. Voter 8 also chose A in 42."],
      decisions = ["Which earlier choice is superseded? Which row belongs to another poll?"],
      results = ["History in 41 gives 1/2. Latest choices give 1/1. Without ordering, use the current view."],
    },
    "group" = {
      software_need = "Group current choices for 41 and across polls. Verify 1/1 versus 2/1, then switch voter 9 to A in 41 and verify 2/0.",
      task = "Show WHERE before GROUP BY choice and COUNT(*). Contrast the current rows across both polls with those for 41.",
      support = "Keep the contributing IDs visible beside the aggregate. Explain that a missing group contributes zero.",
      supplied = ["Grouped query and current rows"],
      decisions = [],
      results = ["Both polls together give 2/1. Filtering to 41 removes the unrelated A."],
    },
    "forecast-counts" = {
      no_software = "Predict from supplied rows on paper.",
      task = "Now voter 9 also switches to A in 41. Predict the groups before the reveal and judge a response of 1/1.",
      support = "Ask pairs to name the next values to inspect if the total agrees.",
      supplied = ["Same current view and query restricted to 41"],
      decisions = ["What counts should the API return? Could checking only the total catch this error?"],
      results = ["SQL returns one A group of two, so A/B is 2/0. Compare the service input and output because both totals are two."],
    },
  },
  sections = activity_sections,
  slides = {
    opening = {
      use_problem = true,
      lead = "Two people voted. The app reports two votes.",
      scores = ["A", "1", "B", "1"],
      cue = "What evidence would convince you that each vote went to the right choice?",
    },
    connections = {
      title = "Two ways to see the same vote",
      columns = [
        { heading = "Lecture Polls", text = "A voter submits a choice. The service writes it to PostgreSQL." },
        { heading = "pgAdmin", text = "We use a separate, read-only connection to inspect committed rows.", warm = true },
      ],
      footer = "Both connections point to the same demonstration database.",
      cue = "Find the database name in each connection. What would a different database tell us?",
    },
    accounts = {
      title = "Two voters share a name",
      columns = [
        { label = "ACCOUNTS", headers = ["ID", "Name"], cells = ["8", "Sam", "9", "Sam"] },
        initial & { label = "CURRENT VOTES" },
      ],
      cue = "Follow voter 8 back to the account table. Could “Sam” identify the account?",
    },
    mark = {
      title = "Which row will change?",
      columns = [initial, {
        paragraphs = [
          "Voter *8* switches from B to A in poll *41*.",
          "Circle one row on paper. For each remaining row, underline the value that rules it out.",
        ],
      }],
      cue = "Compare your reasons with a neighbour before we reveal the answer.",
    },
    key = {
      title = "The pair identifies one current choice",
      columns = [initial, {
        paragraphs = [
          "*Poll 41 alone* keeps both voters.",
          "*Voter 8 alone* keeps both polls.",
          "*Together*, they select the first row. Its choice can change while the pair stays fixed.",
        ],
      }],
      cue = "This pair is a composite key for current choices. Could it identify a single event in a history?",
    },
    filter = {
      title = "Look up the choice before the switch",
      sql = "lookup.sql",
      headers = ["Poll", "Voter", "Choice"],
      cells = ["41", "8", "B"],
      cue = "SELECT picks columns. WHERE keeps rows that meet both conditions.",
    },
    join = {
      title = "Attach the account name",
      sql = "join.sql",
      footer = "Each voter ID matches one account. Both rows display Sam.",
      cue = "Why would looking up Sam by name give us two possible accounts?",
    },
    refresh = {
      title = "Has the switch reached storage?",
      columns = [
        initial & { label = "BEFORE" },
        switched & { label = "AFTER COMMIT AND REFRESH" },
      ],
      cue = "Run the lookup again in pgAdmin. Which two unchanged rows help rule out a wider update?",
    },
    events = {
      title = "Count the same history two ways",
      columns = [
        {
          headers = ["Step", "Poll", "Voter", "Pick"],
          cells = ["1","41","8","B", "2","41","9","B", "3","41","8","A", "4","42","8","A"],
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
      title = "Three events, two current choices",
      columns = [
        {
          label = "ACCEPTED EVENTS · POLL 41", highlight = "A 1  /  B 2", warm = true,
          text = "Voter 8 chose B and later A. Voter 9 chose B.",
        },
        {
          label = "CURRENT CHOICES · POLL 41", highlight = "A 1  /  B 1",
          text = "Voter 8 contributes A. Voter 9 contributes B.",
        },
      ],
      cue = "Counting distinct voters separately inside A and B would still include voter 8 twice.",
    },
    order = {
      title = "What if we lose the order?",
      columns = [
        { heading = "History I", text = "Voter 8 chose B → A." },
        { heading = "History II", text = "Voter 8 chose A → B.", warm = true },
      ],
      footer = "Both histories contain the same two events. They end on different choices.",
      cue = "Use a reliable acceptance order or a current view. The order rows appear on screen is no guarantee.",
    },
    aggregate = {
      title = "Group the current choices for poll 41",
      columns = [
        { sql = "count.sql" },
        {
          label = "INPUT TO EACH GROUP", headers = ["Choice", "Voter", "Votes"],
          cells = ["A","8","1", "B","9","1"],
          footer = "The voter IDs explain each count.",
        },
      ],
      cue = "WHERE selects the poll. GROUP BY forms one group per choice. COUNT(*) counts rows in each group.",
    },
    scope = {
      title = "Where did the extra A come from?",
      columns = [switched, {
        paragraphs = [
          "*Across both polls*\nA gets two rows from voter 8. B gets one from voter 9.",
          "*Only poll 41*\nThe filter excludes voter 8’s A in poll 42. That leaves A 1 / B 1.",
        ],
      }],
      cue = "Remove the WHERE line, run the query, then restore it. Which count changed?",
    },
    predict = {
      title = "Now voter 9 switches to A",
      columns = [choices "A" "A", {
        paragraphs = ["*Predict before running SQL.*"],
        steps = [
          "Sketch the groups for poll 41.",
          "Write the expected API counts.",
          "The API reports A 1 / B 1. Would a total-only test pass?",
        ],
      }],
      cue = "In pairs, name the next values you would inspect.",
    },
    zero = {
      title = "One SQL group, two API counts",
      columns = [
        {
          label = "SQL RESULT · POLL 41", headers = ["Choice", "Votes"], cells = ["A","2"],
          footer = "Both voters chose A. No row forms a B group.",
        },
        {
          label = "API CONTRACT", headers = ["Choice", "Votes"], cells = ["A","2", "B","0"],
          footer = "Report zero for the absent choice.",
        },
      ],
      cue = "A 1 / B 1 also sums to two. A check that compares only totals accepts the wrong result.",
    },
    investigate = {
      title = "Where did the counts diverge?",
      columns = [
        {
          heading = "Inspect the service input",
          text = "Did the tally receive both A rows for poll 41? If it received A and B, trace the read.",
        },
        {
          heading = "Inspect the service output", warm = true,
          text = "If A and A went in but 1/1 came out, inspect how the tally assigns votes.",
        },
      ],
      cue = "If the tally returned 2/0, follow that result to the API response. The database alone cannot locate the fault.",
    },
    transfer = {
      title = "What would you check in the lab?",
      paragraphs = ["A voter changes their choice. The total stays the same."],
      steps = [
        "Identify the poll and voter. Pick an unchanged row as a control.",
        "Predict both counts before and after the switch.",
        "Compare the stored choices with the response for that request.",
      ],
      cue = "Write down one observation that would distinguish a lost write from a counting error.",
    },
  },
}
