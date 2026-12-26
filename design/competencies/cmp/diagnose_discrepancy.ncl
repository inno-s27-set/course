{
  id = "CMP:diagnose_discrepancy",
  key = "diagnose_discrepancy",
  title = "Diagnose the cause of a discrepancy",
  status = "current",
  description = "Diagnosis explains how a fault causes an observed symptom and why the evidence favors that explanation.",
  indicators = [
    {
      key = "compare_causes",
      action = "Explain why two causes fit the symptom",
      levels = {
        basic = {
          performance = "Given a lost write and a counting error, explain how either could leave the tally unchanged after a vote changes.",
          evidence = "Two explanations that each connect a different fault to the unchanged tally.",
        },
        intermediate = {
          performance = "For a different failed update, independently choose two plausible causes and explain how each produces the reported result.",
          evidence = "Two causes selected by the student and a sequence of events linking each to the reported result.",
        },
        advanced = {
          performance = "When several faults could interact, separate two causal accounts and identify which assumptions the symptom alone cannot resolve.",
          evidence = "Two causal accounts and the assumptions about interacting faults that the symptom leaves unresolved.",
        },
      },
    },
    {
      key = "choose_observation",
      action = "Choose a distinguishing observation",
      levels = {
        basic = {
          performance = "Given a stored vote lookup, predict what it will show for a lost write and for a counting error. Explain the difference.",
          evidence = "A prediction of the old choice for a lost write and the new choice for a counting error, with a reason for each.",
        },
        intermediate = {
          performance = "For a changed case, independently choose where to inspect the update. Justify the predictions and compare them with the observed value.",
          evidence = "The chosen inspection point, two distinct predictions and the observed value that favors one cause.",
        },
        advanced = {
          performance = "When a read may be stale, choose a comparison that checks freshness and explain which causes the results still leave open.",
          evidence = "A comparison that checks freshness, the results and the causes still consistent with them.",
        },
      },
    },
    {
      key = "explain_mechanism",
      action = "Explain the mechanism",
      levels = {
        basic = {
          performance = "Given matched traces of a vote change, follow the marked operation and explain how it produces the wrong tally.",
          evidence = "A trace from the marked operation to the wrong tally that identifies where the count diverges.",
        },
        intermediate = {
          performance = "On a changed input, independently match observations across a boundary and use them to explain both the failure and a working comparison.",
          evidence = "Matched inputs and outputs on both sides of the boundary for each case and a causal explanation of the difference.",
        },
        advanced = {
          performance = "When the fault appears only for some inputs, choose a boundary case, predict the result and test it. Explain where the mechanism applies and what remains uncertain.",
          evidence = "A predicted boundary result, the observed result and an explanation of which inputs the mechanism accounts for.",
        },
      },
    },
    {
      key = "challenge_explanation",
      action = "Identify evidence against the preferred explanation",
      levels = {
        basic = {
          performance = "Given the lost write explanation and a fresh stored vote lookup, explain why finding the new choice would undermine that explanation.",
          evidence = "An explanation of why a fresh read of the new choice contradicts the claim that the write was lost.",
        },
        intermediate = {
          performance = "On a changed case, independently select a check and justify which result would contradict the proposed mechanism.",
          evidence = "A chosen check, a possible result and the precise step in the proposed mechanism it would contradict.",
        },
        advanced = {
          performance = "When a conflicting result could come from a retry, choose how to isolate one attempt and explain what the check can still miss.",
          evidence = "Observations tied to one attempt, the contradiction they would establish and a remaining limitation of the check.",
        },
      },
    },
  ],
  evidence_notes = m%"
    Students may have seen the repair. Credit their reasoning even when the causes were supplied.
    A supplied lookup shows interpretation. To assess independent selection, leave the inspection point open on a changed case.
    When students use supplied traces, record who matched the observations and who explained the difference.
  "%,
  lab_practice = m%"
    Contrast a lost write with a counting error.
    Predict the stored choice in each case.
  "%,
  exam = {
    coverage = "Required",
    summary = "Competing predictions and causal explanation",
    area = "Investigation",
    individual_evidence = m%"
      Report two causes, their distinct predictions and the observation that favors one.
      Explain the faulty operation and why the comparison works.
    "%,
    minimum = m%"
      The mechanism must account for both cases.
      Students may cite the patch that revealed the cause.
      Assess how the evidence distinguishes the explanations without requiring original hypotheses or a particular order of discovery.
    "%,
  },
  dependencies = "[Reproduction](reproduce_discrepancy.md) and [tracing](trace_behavior.md).",
  permitted_support = "See the [shared conditions for independent work](../README.md#conditions-for-independent-work).",
  rationale = m%"
    During maintenance, the same symptom can originate in different components.
    A diagnosis helps the team decide where a change belongs.
  "%,
} | (import "../competency.ncl")
