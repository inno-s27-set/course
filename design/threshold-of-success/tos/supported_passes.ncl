{
  id = "TOS:supported_passes",
  key = "supported_passes",
  title = "Every course pass has individual evidence",
  status = "proposed",
  iteration = "S27",
  reviewer = "SET course lead",
  failure = m%"
    SET awards a pass despite knowing that the student never demonstrated a required part of the investigation independently.
  "%,
  success = m%"
    Staff can justify each course pass with the frozen submission and the decisions observed in that student’s live defense.
    Even a supervised replay cannot establish authorship or exclude rehearsal.
    Check that the student predicted both repairs and independently chose and interpreted a check on the changed case.
  "%,
  goal = m%"
    By the regular S27 grade submission deadline, 100% of official course passes must have individual evidence for all three [exam minimums](../../assessment/grading.md#proposed-minimums).
  "%,
  rationale = m%"
    Even if the cohort clears [TOS:cohort_attainment](cohort_attainment.md), its aggregate allows unsupported passes.
    One such pass gives a student and their future team an assurance the course cannot defend.
    [PP:unequal_participation](../../pain-points/pp/unequal_participation.md) illustrates how little one partner may contribute.
    A working VM or a completed guided check cannot settle who made the decisions.

    The proposed exam already requires three judgments per student.
    Checking them against each pass requires reconciliation, with no extra student exercise.
    [PP:slow_marking](../../pain-points/pp/slow_marking.md) warns about marking time.
    Confirm [defense capacity](../../assessment/exam.md#defense-capacity) and [TA agreement](../../assessment/grading.md#pilot-before-setting-policy) before relying on universal coverage.
  "%,
  evidence_collection = m%"
    The course lead takes a dated [Moodle gradebook](../../assessment/assessment.md#assessment-systems) export and reconciles it with enrollment and withdrawal records.
    For each pass the examining TA identifies the attempt supporting it and cites the frozen work and live record against the [same competencies, plans, checks and help rules](cohort_attainment.md#evidence-collection).
    For an authorized [targeted reassessment](../../assessment/grading.md#targeted-reassessment), trace each retained judgment and its replacement to the approved decision.
    Keep the original judgments visible.
  "%,
  evaluation = m%"
    Count each distinct student with an official S27 pass at the cutoff once, including any pass awarded by then through an authorized repeat.
    Exclude withdrawals without a pass, non-passes and absences without a pass.
    Report unresolved grades separately.
    Later retakes cannot repair the original audit.
    Count the pass in the numerator only when all three minimums are demonstrated.

    A confirmed skipped defense, a documented unmet minimum or a guided choice with no subsequent independent demonstration makes an awarded pass unsupported.
    One confirmed exception means **missed**.
    A lost record alone cannot establish that the defense was skipped.
    If no exception is established, unresolved grades that could add a pass, missing evidence or an empty pass list leave the audit unverified.
    Record **met** only after reconciling every pass in a nonempty final list.
    Report the dated totals for supported, unsupported and unresolved cases with any limitations.
  "%,
} | (import "../tos.ncl")
