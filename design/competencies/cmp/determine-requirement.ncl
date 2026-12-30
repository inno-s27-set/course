{
  key = "determine-requirement",
  title = "Determine which requirement applies",
  status = "proposed",
  description = "Given versioned rules and a concrete case, the student can identify the applicable expectation or explain why the rules cannot yield a unique answer.",
  rationale = m%"
    A reviewer can run a precise test against an obsolete rule or approve a change by silently choosing between incompatible requirements.
    See the [quality example](../../delivery/evaluate-evidence.md#instructor-example--a-requirement-changes).
  "%,
  indicators-order = ["match-scope", "derive-result", "resolve-conflict"],
  indicators = {
    match-scope = {
      action = "Match a case to the scope of a rule",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use marked scope fields to explain which rule covers a given action.",
          evidence = "Release, actor and starting state matched to the clause.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed actor or release, select the relevant clauses and justify exclusions.",
          evidence = "A scope comparison showing why each candidate applies or falls outside the case.",
        },
        advanced = {
          tools = [],
          performance = "When release windows overlap, use status and effective dates to narrow the rules and identify missing scope information.",
          evidence = "A timeline of applicable clauses and any unresolved boundary.",
        },
      },
    },
    derive-result = {
      action = "Derive a result from each applicable clause",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow a supplied clause through a familiar action and explain the expected state.",
          evidence = "The starting state, clause and resulting state.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed action, choose the relevant conditions within each applicable clause and justify each prediction.",
          evidence = "One predicted outcome per clause with the conditions used.",
        },
        advanced = {
          tools = [],
          performance = "When a condition is unspecified, derive conditional outcomes and explain why a single answer would overstate the rule.",
          evidence = "Alternative outcomes tied to explicit assumptions and the missing condition.",
        },
      },
    },
    resolve-conflict = {
      action = "Distinguish replacement from a live conflict",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a marked replacement notice, explain why the older result no longer governs.",
          evidence = "The superseded clause and its effective replacement.",
        },
        intermediate = {
          tools = [],
          performance = "For changed rules, use version history to decide whether competing answers remain valid and explain the decision.",
          evidence = "A status comparison and, for a live conflict, a case yielding incompatible answers and a clarification request.",
        },
        advanced = {
          tools = [],
          performance = "When precedence is unclear, construct a case that isolates the disagreement and explain exactly what the rule owner must decide.",
          evidence = "A shared starting state, incompatible predictions and a focused question about precedence.",
        },
      },
    },
  },
} | (import "../competency.ncl")
