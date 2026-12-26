let r = import "../../registry.ncl" in
let c = std.record.map (fun _ value => value.id) r.competencies in
let t = r.tools in
let plan = "design/plans/plan/PLAN-07/plan.ncl" in
let lecture = "lectures/lecture-07/lecture.ncl" in
let ex = fun n => "labs/lab-07/lab/exercises/exercise-0%{n}/README.md" in
let point = fun loc label => { plan = "PLAN-07", location = loc, anchor = label } in
let step = fun n name slug => point "lab" name & { exercise = "EX-0%{n}", activity = name, operation = slug } in
let start = point "quiz" "QUIZ-07" & { timing = "quiz-start" } in
let end = point "lab" "Week 7 boundary" & { timing = "week-end" } in
let event = fun pos src target role_ level aid task help =>
  {
    at = pos,
    source = src,
    item = target,
    role = role_,
    performance = level,
    guidance = aid,
    scope = task,
    support = help,
    evidence = "planned"
  }
in
let quiz = fun n target level task =>
  event
    start
    "assessment/quizzes/quiz/QUIZ-07.ncl · check %{n}"
    target
    "check"
    level
    "independent"
    task
    "Printed choices under design/assessment/assessment.md#L166-L178. No tool execution."
in
let need = fun src target level why =>
  { source = src, item = target, performance = level, reason = why }
in
let op = fun pos aid help edges =>
  { at = pos, evidence = "authored", guidance = aid, support = help, requires = edges }
in
let review = fun pos src kind extent targets topic note =>
  {
    through = pos,
    source = src,
    evidence = kind,
    status = extent,
    items = targets,
    scope = topic,
    limits = note
  }
in
let talk = fun name slug => point "lecture" name & { activity = name, operation = "OP@PLAN-07//ACT:%{name}//%{slug}" } in
let authored = fun pos src target action level aid task help =>
  event pos src target action level aid task help & { evidence | force = "authored" }
in
let check = fun name => point "lab" name & { check = name } in
let inspect = step "2" "inspect" in
let join = step "2" "join" in
let page = step "2" "page" in
let compare = step "3" "compare" in
let key = r.concepts.composite-key.id in
let state = r.concepts.current-state-and-event-history.id in
let latest = r.principles.latest-accepted-update.id in
let move = r.principles.moving-preserves-total.id in
let oracle = r.concepts.test-oracle.id in
let filter = { unresolved = "Combine SQL predicates for poll and voter" } in
let group = { unresolved = "Filter rows before grouping and counting by choice" } in
let correlate = { unresolved = "Match response ID to the request log" } in
let hints = "labs/lab-07/lab/hints.md" in
let grading = "design/assessment/assessment.md" in
let pilot = "design/curriculum/week-7.md" in
let opening = [c.explain-transformation, c.locate-code, c.trace-behavior, c.diagnose-discrepancy, c.verify-access-rule] in
let counts = [key, state, latest, move, oracle, c.inspect-stored-state] in
let repairs = [c.evaluate-check, c.evaluate-repairs, c.judge-compliance] in
{
  readings = [],
  entry = [],
  diagnostics = [],
  assumptions = [
    { item = c.trace-behavior, source = plan ++ " · background", scope = "Prior request correlation and persistence practice expected." },
    { item = c.locate-code, source = pilot ++ "#L18-L36", scope = "First attempt before hints. Week 6 asks for handler location without verifying unaided route matching." },
  ],
  intrinsic = [
    {
      item = c.evaluate-check,
      requires = [
        need
          "design/competencies/cmp/evaluate-check.md#L12-L20"
          oracle
          "apply"
          "To identify a violation that escapes a check, determine which observed values decide whether it passes.",
      ],
    }
  ],
  operations = [
    op
      (talk "lookup" "join-accounts")
      "guided"
      "Supplied join with two matching display names."
      [
        need
          "lectures/lecture-07/join.sql#L1-L5"
          { unresolved = "Join on account identity rather than display name" }
          "recognize"
          "Map voter_id to accounts.id to avoid confusing the two Sams.",
      ],
    op
      (talk "lookup" "rerun-after-switch")
      "guided"
      "Separate writer and reader sessions."
      [
        need
          "lectures/lecture-07/README.md#L40-L48"
          { unresolved = "Committed changes visible to a fresh read" }
          "explain"
          "Refresh after the writer commits to distinguish a stale read from a lost update.",
      ],
    op
      (step "1" "start" "start-and-launch")
      "guided"
      "Supplied shell commands with locked dependencies."
      [
        need
          "labs/lab-07/lab/setup.md#L18-L26"
          t.terminal-and-shell.id
          "procedure"
          "Export the checkout revision before Compose, uv, pnpm and Uvicorn startup.",
      ],
    op
      (step "1" "start" "reload-and-match")
      "guided"
      "Response header and log fields named."
      [
        need (ex "1" ++ "#evidence-check") correlate "procedure" "Verify the event belongs to the reload before comparing revision labels.",
      ],
    op
      (inspect "predict-switch-counts")
      "independent"
      "Two polls, one switch. Record help after the first attempt."
      [
        need (ex "2" ++ "#starting-case") latest "apply" "Replace Ana’s choice only in poll 17.",
      ],
    op
      (inspect "adapt-lookup")
      "independent"
      "Ben’s lookup supplied. Student chooses the changed filter."
      [
        need (ex "2" ++ "#try-the-trace-yourself") filter "apply" "Select Ana in 17 without including her unchanged vote in 18.",
        need "labs/lab-07/backend/infrastructure/postgres.py#L64-L73" key "apply" "The pair identifies the row updated on conflict.",
      ],
    op
      (inspect "capture-switch")
      "unknown"
      "Preservation requested before the switch."
      [
        need (ex "2" ++ "#try-the-trace-yourself") t.browser-devtools.id "procedure" "Retain the vote exchange across navigation.",
      ],
    op
      (inspect "locate-handler")
      "independent"
      "Before help. Record the last step completed alone."
      [
        need
          "labs/lab-07/backend/presentation/http.py#L115-L123"
          c.locate-code
          "apply"
          "Match the POST and concrete poll path to the parameterized vote handler.",
      ],
    op
      (join "match-request-id")
      "guided"
      "Optional header lookup hint."
      [
        need (hints ++ "#match-one-request") correlate "apply" "The request ID identifies the exchange. Poll and voter identify storage.",
      ],
    op
      (page "close-and-switch-user")
      "unknown"
      "Mira closes the poll. Switch back to Ana."
      [
        need (ex "2" ++ "#try-the-trace-yourself") r.concepts.authorization.id "procedure" "Use the owner account to close before viewing totals.",
      ],
    op
      (page "follow-results-handler")
      "guided"
      "Trace the results call with hints available."
      [
        need "labs/lab-07/backend/application/use_cases.py#L51-L53" c.locate-code "apply" "Separate repository selection from tally allocation.",
      ],
    op
      (step "3" "predict" "predict-stored-choice")
      "independent"
      "Ben provides a comparison."
      [
        need (ex "3" ++ "#make-competing-predictions") state "apply" "Predict different stored rows for a lost update and an allocation error.",
      ],
    op
      (compare "group-filtered-choices")
      "guided"
      "Supplied query and filter."
      [
        need (ex "3" ++ "#replay-the-counts") group "apply" "Identify the extra row from poll 18.",
      ],
    op
      (compare "record-replay-inputs")
      "guided"
      "Ordered apply and reverse commands."
      [
        need (ex "3" ++ "#version-and-reset") t.git.id "procedure" "Restore the baseline without mixing candidate changes or reloading the live server.",
      ],
    op
      (step "4" "choose" "choose-pair-predict")
      "guided"
      "Two B votes visible in the example."
      [
        need (ex "4" ++ "#design-a-check") oracle "apply" "Choose a pair where totals agree but allocations differ.",
      ],
    op
      (step "4" "judge" "run-both-functions")
      "guided"
      "Check both candidates separately."
      [
        need
          (ex "4" ++ "#design-a-check")
          { unresolved = "Reset to identical faulty code between candidates" }
          "procedure"
          "Reverse each candidate before trying the other on the same inputs.",
      ],
  ],
  events = [
    quiz "1" c.explain-transformation "apply" "Predict the valid vote branch",
    quiz "2" c.locate-code "apply" "Choose a caller argument inspection point",
    quiz "3" c.trace-behavior "apply" "Trace handler to service",
    quiz "4" c.diagnose-discrepancy "apply" "Identify the incorrect decision in a breakpoint trace",
    quiz "5" c.verify-access-rule "apply" "Apply an ownership rule",
    authored
      (talk "identify" "mark-affected-row")
      (lecture ++ " · mark")
      key
      "practise"
      "apply"
      "guided"
      "Select the changed row"
      "Poll and account IDs distinguish repeated names.",
    authored
      (talk "identify" "mark-affected-row")
      (lecture ++ " · key")
      key
      "introduce"
      "explain"
      "guided"
      "Explain why both IDs matter"
      "Same activity as the initial prediction. No earlier credit within the operation.",
    authored
      (talk "history" "tally-updates-separately")
      (lecture ++ " · latest, order")
      latest
      "introduce"
      "explain"
      "guided"
      "Separate accepted updates from current rows"
      "Compare histories with and without reliable ordering.",
    authored
      (talk "lookup" "filter-choices")
      "lectures/lecture-07/lookup.sql#L1-L3"
      filter
      "demonstrate"
      "procedure"
      "guided"
      "Filter by both IDs"
      "Example uses poll 41 and voter 8. Adapting the predicate is a later decision.",
    authored
      (talk "group" "group-before-after")
      "lectures/lecture-07/count.sql#L1-L6"
      group
      "demonstrate"
      "procedure"
      "guided"
      "Count current choices within a poll"
      "Filtered SQL grouped by choice.",
    authored
      (talk "forecast-counts" "predict-groups")
      (lecture ++ "#L340-L383")
      oracle
      "practise"
      "apply"
      "guided"
      "Compare totals and per-choice counts"
      "A missing SQL group maps to an API zero.",
    authored
      (inspect "adapt-lookup")
      (ex "2" ++ "#try-the-trace-yourself")
      c.inspect-stored-state
      "practise"
      "apply"
      "independent"
      "Adapt the lookup to Ana"
      "Initial attempt only. Record hints and elapsed time.",
    authored
      (join "join-accounts")
      (hints ++ "#compare-rows")
      key
      "practise"
      "apply"
      "guided"
      "Compare both polls and voters"
      "Supplied join available on request.",
    authored
      (join "trace-handler-write")
      (hints ++ "#trace-the-code")
      c.locate-code
      "practise"
      "apply"
      "guided"
      "Find the vote write"
      "Optional route through Polls.vote to save_vote.",
    authored
      (step "3" "explain" "compare-live-with-replay")
      (ex "3" ++ "#evidence-check")
      c.diagnose-discrepancy
      "check"
      "explain"
      "guided"
      "Explain 3/0, 2/0 and 1/1"
      "Only the final result is the working API response.",
    authored
      (step "4" "judge" "verdict-and-rerun")
      (ex "4" ++ "#evidence-check")
      c.evaluate-repairs
      "check"
      "apply"
      "guided"
      "Defend both verdicts"
      "The provided example can supply the separating input.",
    authored
      (step "4" "vary" "predict-partner-output")
      (ex "4" ++ "#evidence-check")
      c.evaluate-check
      "practise"
      "changed-case"
      "guided"
      "Predict both outputs on a changed input"
      "Partner changes the case. Record help.",
    event
      (check "CHECK@LAB-07//EX-01//baseline-check")
      (ex "1" ++ "#evidence-check")
      correlate
      "check"
      "procedure"
      "guided"
      "Match the reload and revision"
      "Startup label and draft polls only.",
    event
      (check "CHECK@LAB-07//EX-02//filter-demo")
      "labs/lab-07/lab/exercises/exercise-02/exercise.ncl · filter-demo"
      c.inspect-stored-state
      "check"
      "apply"
      "guided"
      "Relate changed row to refreshed counts"
      "Explain unchanged controls.",
    event
      (check "CHECK@LAB-07//EX-03//replay-demo")
      "labs/lab-07/lab/exercises/exercise-03/exercise.ncl · replay-demo"
      c.diagnose-discrepancy
      "check"
      "explain"
      "guided"
      "Separate extra input from wrong allocation"
      "Replay does not sample debugger use.",
    event
      (check "CHECK@LAB-07//EX-04//repeat-demo")
      "labs/lab-07/lab/exercises/exercise-04/exercise.ncl · repeat-demo"
      c.evaluate-check
      "check"
      "apply"
      "guided"
      "Show a wrong split passing the total"
      "Example visible.",
    event
      (check "CHECK@LAB-07//EX-04//claim")
      "labs/lab-07/lab/exercises/exercise-04/exercise.ncl · claim"
      c.evaluate-repairs
      "check"
      "explain"
      "unknown"
      "Explain limits of candidate evidence"
      "Saved inputs and explanation.",
    event
      (point "quiz" "Proposed paper claim" & { check = "quiz", timing = "unknown" })
      (plan ++ " · checks.quiz")
      c.evaluate-check
      "check"
      "changed-case"
      "independent"
      "Judge a different claim"
      "Paper inputs supplied. Separate from QUIZ-07.",
    event
      (check "api-filter")
      (grading ++ "#L602-L624")
      c.judge-compliance
      "check"
      "apply"
      "unknown"
      "Restrict results to the requested poll"
      "Submitted API behavior only. No switch.",
    event
      (check "api-count")
      (grading ++ "#L602-L624")
      latest
      "check"
      "apply"
      "unknown"
      "Count both switch directions and combined case"
      "Independent fixture resets. Cannot identify the changed row.",
    event
      (check "report")
      (grading ++ "#L702-L713")
      c.communicate-evidence
      "check"
      "procedure"
      "unknown"
      "Record first-repair observations and competing predictions"
      "Completeness only.",
    event
      (point "software-project" "2026 verification" & { timing = "unknown" })
      "external/swp_26/Assignment_06.md#L216-L220"
      c.judge-compliance
      "practise"
      "apply"
      "unknown"
      "Verify acceptance criteria before merge"
      "Maintain affected tests. The local exercise compares functions only.",
  ],
  reviews = [
    review
      start
      "assessment/quizzes/quiz/QUIZ-07.ncl · checks 1–5"
      "planned"
      "partial"
      opening
      "Opening quiz"
      "Four Week 6 demands and Week 5 ownership. Reading a trace does not establish live stepping.",
    review
      start
      "assessment/quizzes/quiz/QUIZ-07.md · Draft coverage"
      "authored"
      "unavailable"
      opening
      "Quiz items"
      "Blueprint only. Actual stimuli and alternatives unavailable.",
    review
      end
      "design/plans/database.md#L3-L14"
      "authored"
      "partial"
      counts
      "Reading"
      "Prediction before exercise 2 proposed. No completion deadline for the linked passages.",
    review
      end
      "wiki/database.md#L5-L66"
      "authored"
      "partial"
      counts
      "Database passage"
      "Keys, state and replacement require distinguishing identity and accepted order. No scheduled reading credit.",
    review
      end
      "wiki/examples/meal-counts.md#L3-L15"
      "authored"
      "partial"
      counts
      "Meal example"
      "Correct total and wrong allocation require checking the passenger within the flight.",
    review
      end
      "lectures/lecture-07/fixture.sql#L1-L10"
      "authored"
      "partial"
      counts
      "Lecture fixture"
      "Two Sams and two polls. Standalone current_votes table differs from the app’s current_choices.",
    review
      end
      "labs/lab-07/backend/presentation/http.py#L35-L46"
      "authored"
      "partial"
      [c.trace-behavior]
      "Correlation"
      "Header and JSON event identify an exchange. No guarantee of unaided route discovery.",
    review
      end
      "labs/lab-07/backend/infrastructure/postgres.py#L82-L87"
      "authored"
      "partial"
      counts
      "Working selection"
      "Repository filters by poll before passing choices to the tally.",
    review
      end
      "labs/lab-07/backend/domain/rules.py#L57-L61"
      "authored"
      "partial"
      counts
      "Working allocation"
      "Both buckets start at zero. Increment by actual choice.",
    review
      end
      "labs/lab-07/docs/functional-requirements/fr/FR-005.md#behavior"
      "authored"
      "partial"
      repairs
      "Acceptance rule"
      "After closure include zero counts and only current votes from this poll.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-03/change.patch#L1-L17"
      "authored"
      "partial"
      repairs
      "Replay fault"
      "Unfiltered choices and assignment to A are separate defects.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-03/candidate-a.patch#L1-L9"
      "authored"
      "partial"
      repairs
      "First repair"
      "Restores selection only. Total can pass while the split fails.",
    review
      end
      "labs/lab-07/lab/exercises/exercise-04/candidate-b.patch#L1-L12"
      "authored"
      "partial"
      repairs
      "Candidate comparison"
      "An even split for every pair agrees with the visible mixed case. Function tests exclude storage and routing.",
    review
      end
      "assessment/exam.md#L34-L45"
      "planned"
      "partial"
      repairs
      "Defense pilot"
      "Predict both repairs on changed evidence. Candidate cases do not establish the assigned exam task.",
    review
      end
      (pilot ++ "#L38-L49")
      "planned"
      "partial"
      repairs
      "Grading boundary"
      "Local replay and function checks cannot establish deployed behavior. Submitted checker and report workflow remain separate.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-08.ncl · checks 1–4"
      "planned"
      "partial"
      counts
      "Session 8"
      "Select latest votes, count choices, explain a misleading total and choose a distinguishing input.",
    review
      end
      "assessment/quizzes/quiz/QUIZ-09.ncl · check 5"
      "planned"
      "partial"
      [c.inspect-stored-state]
      "Session 9"
      "Latest vote selection recurs.",
    review
      end
      "design/assessment/exam.md#L32-L40"
      "planned"
      "partial"
      repairs
      "Exam transfer"
      "Independent patch comparison and adapted check required. Visible examples leave independent case design uncertain.",
    review
      end
      "external/swp_26/Process_Requirements.md#L62-L70"
      "planned"
      "partial"
      repairs
      "Software Project"
      "Historical criteria must be observable and testable. No incoming proficiency established.",
  ],
}
