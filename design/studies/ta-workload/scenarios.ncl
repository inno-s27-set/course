{
  # Hypothetical minutes for one TA. Reserve the briefing after the quiz
  # and the closing block at the end of the lab.
  briefing = 5,
  closing = 10,
  help-minutes = 5,
  check-minutes = 3,
  leave-minutes = 1,

  # Each number is one request, in minutes after the named event.
  common = {
    support.help = [2, 10, 22, 38, 52, 70, 90, 112, 123, 128],
    last.optional = [29, 30],
    peer-review-end.leave = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  },

  scenarios = {
    "Late rush".last.due = [3, 8, 13, 16, 19, 21, 23, 25, 27],
    "Six earlier checks" = {
      first.due = [0, 2, 4, 6, 8, 10],
      last.due = [23, 25, 27],
    },
  },
} | {
  scenarios | { _ | { entity-type | [| 'WorkloadScenario |] | default = 'WorkloadScenario, .. } },
  ..
}
