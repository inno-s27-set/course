{
  key = "verify-access-rule",
  title = "Verify an access rule",
  status = "proposed",
  description = "Given an access rule, the student can establish whether the permitted actor can perform an action and the restricted actor is prevented from changing state.",
  rationale = "A release reviewer needs to check both that unauthorized changes are blocked and that legitimate users can still work.",
  indicators-order = ["choose-sessions", "compare-attempts", "judge-enforcement"],
  indicators = {
    choose-sessions = {
      action = "Choose comparable authorized and restricted sessions",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied ownership labels to explain which teacher may close the poll.",
          evidence = "Two session identities, the same poll and the applicable permission for each.",
        },
        intermediate = {
          tools = [],
          performance = "For a different poll, select a control and restricted session and justify their roles under the rule.",
          evidence = "An ownership lookup and two session choices linked to one resource.",
        },
        advanced = {
          tools = [],
          performance = "When ownership changes during a session, recheck roles at action time and explain any ambiguity in the comparison.",
          evidence = "Timed ownership evidence, revised session choices and unresolved role changes.",
        },
      },
    },
    compare-attempts = {
      action = "Compare responses and resulting state",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the reset instructions and explain the results of both close requests.",
          evidence = "Equivalent open states, responses and final states for each teacher.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed resource, restore equivalent starting conditions, run both attempts and explain how their responses and effects differ.",
          evidence = "Reset evidence, matched requests, responses and before and after state.",
        },
        advanced = {
          tools = [],
          performance = "When another action could change the resource, isolate the trials, compare responses and state changes, and explain which effects remain unattributed.",
          evidence = "For each session, the starting state, request, response, final state and any change that another action could explain.",
        },
      },
    },
    judge-enforcement = {
      action = "Judge whether the rule was enforced",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Given a working control, explain whether a denial and the final state agree.",
          evidence = "A verdict citing the control and the restricted attempt’s actual effect.",
        },
        intermediate = {
          tools = [],
          performance = "For new results, distinguish enforcement from a broken action or misleading response and justify the verdict.",
          evidence = "Control outcome, restricted state comparison and an explanation of any response mismatch.",
        },
        advanced = {
          tools = [],
          performance = "When the control fails or effects are delayed, adapt the comparison and explain when enforcement remains unresolved.",
          evidence = "A repeated control or delayed state check and a bounded conclusion about access.",
        },
      },
    },
  },
} | (import "../competency.ncl")
