let contracts = import "../../design/contracts.ncl" in
let r = import "../../design/registry.ncl" in
let summarize = import "coverage.ncl" in
let material = import "lecture.ncl" in
{
  mentioned_tools = [],
  demonstrated_tools =
    std.array.dedup (
      std.array.flatten (
        std.array.map
          (fun op => if op.role == "introduce" && std.record.has_field "tools" op then op.tools else [])
          (std.array.flatten (std.array.map (fun a => a.operations) activities))
      )
    ),
  minutes = 90,
  focus = material.focus,
  slides | Array contracts.slide =
    std.array.map
      (fun slide_id =>
        {
          id = slide_id,
          teaching = material.slides."%{slide_id}".coverage.teaching,
          boppps = material.slides."%{slide_id}".coverage.boppps,
        }
      )
      (std.array.flatten (std.array.map (fun a => material.sections."%{a.id}".slides) activities)),
  activities =
    std.array.map
      (fun a => a & material.prompts."%{a.id}" & summarize material a.id)
      [
        {
          id = "keys",
          outcomes = [r.outcomes.plan_07.trace_vote],
          operations = [
            {
              key = "match-voter-account",
              id = "OP@PLAN-07//ACT:keys//match-voter-account",
              action = "Browse the choices and match a voter to an account.",
              result = "The poll and voter together identify a choice.",
              role = "introduce",
              tools = [r.tools.pgadmin.id],
            },
          ],
          actor = "staff",
          minutes = 12,
        },
        {
          id = "identify",
          outcomes = [r.outcomes.plan_07.trace_vote],
          operations = [
            {
              key = "mark-affected-row",
              id = "OP@PLAN-07//ACT:identify//mark-affected-row",
              action = "Mark the row affected by the switch.",
              result = "The marked row belongs to voter 8 in poll 41.",
              role = "guided",
              tools = [],
            },
          ],
          actor = "student",
          minutes = 8,
          requires = ["keys"],
        },
        {
          id = "history",
          outcomes = [r.outcomes.plan_07.trace_vote],
          operations = [
            {
              key = "tally-updates-separately",
              id = "OP@PLAN-07//ACT:history//tally-updates-separately",
              action = "Tally the ordered updates and the current rows separately.",
              result = "Poll 41 has A/B counts of 1/2 for events and 1/1 for current choices.",
              role = "guided",
              tools = [],
            },
          ],
          actor = "student",
          minutes = 15,
          requires = ["identify"],
        },
        {
          id = "lookup",
          outcomes = [r.outcomes.plan_07.trace_vote],
          operations = [
            {
              key = "filter-choices",
              id = "OP@PLAN-07//ACT:lookup//filter-choices",
              action = "Filter the choices by poll and voter.",
              result = "The query returns B for voter 8 in poll 41.",
              role = "introduce",
              tools = [r.tools.pgadmin.id],
              requires = [r.concepts.composite_key.id],
              introduces = [r.competencies.inspect_stored_state],
            },
            {
              key = "join-accounts",
              id = "OP@PLAN-07//ACT:lookup//join-accounts",
              action = "Join accounts by voter ID.",
              result = "Each returned ID has a matching name.",
              role = "introduce",
              tools = [r.tools.pgadmin.id],
              introduces = [r.competencies.inspect_stored_state],
            },
            {
              key = "rerun-after-switch",
              id = "OP@PLAN-07//ACT:lookup//rerun-after-switch",
              action = "After voter 8 switches to A in poll 41, rerun the lookup in a separate session.",
              result = "The committed choice is A. Voter 9’s choice and the row in poll 42 are unchanged.",
              role = "introduce",
              tools = [r.tools.pgadmin.id],
              introduces = [r.competencies.inspect_stored_state],
            },
          ],
          actor = "staff",
          minutes = 20,
          requires = ["history"],
        },
        {
          id = "group",
          outcomes = [r.outcomes.plan_07.explain_count],
          operations = [
            {
              key = "group-before-after",
              id = "OP@PLAN-07//ACT:group//group-before-after",
              action = "Group choices before and after filtering to poll 41.",
              result = "A/B changes from 2/1 across both polls to 1/1 in poll 41.",
              role = "introduce",
              tools = [r.tools.pgadmin.id],
              introduces = [r.competencies.reconcile_metric],
            },
          ],
          actor = "staff",
          minutes = 15,
          requires = ["lookup"],
        },
        {
          id = "forecast-counts",
          problem | contracts.problem = {
            context = "In poll 41, voter 8 chose A and voter 9 chose B. Voter 9 switches to A and receives confirmation.",
            observed = "The results still show one vote for A and one for B.",
            expected = "Only the latest choice counts, so A should have two votes and B none.",
            stakes = "The teacher sees a tie instead of a unanimous result. Checking the total alone would miss the error.",
          },
          outcomes = [r.outcomes.plan_07.distinguish_faults],
          operations = [
            {
              key = "predict-groups",
              id = "OP@PLAN-07//ACT:forecast-counts//predict-groups",
              action = "Predict the groups after voter 9 switches to A.",
              result = "A/B should be 2/0. The reported 1/1 has the right total but the wrong distribution.",
              role = "guided",
              tools = [],
            },
            {
              key = "trace-divergence",
              id = "OP@PLAN-07//ACT:forecast-counts//trace-divergence",
              action = "Trace stored choices through tally input and output to the API response.",
              result = "The stage where the counts diverge is identified.",
              role = "guided",
              tools = [],
              practises = [r.competencies.diagnose_discrepancy],
            },
            {
              key = "judge-unseen-case",
              id = "OP@PLAN-07//ACT:forecast-counts//judge-unseen-case",
              action = "Judge the switch-back case alone against total-only and per-choice oracles.",
              result = "The reported 1/1 is now correct per choice; the verdict follows the shown case, not the previous one.",
              role = "independent",
              tools = [],
              practises = [r.concepts.test_oracle.id],
            },
          ],
          actor = "student",
          minutes = 20,
          requires = ["group"],
        },
      ],
}
