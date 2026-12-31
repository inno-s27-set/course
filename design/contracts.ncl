let catalog = import "catalog-contracts.ncl" in
let Text = catalog.text in
let Title = catalog.title in
let Choice = catalog.choice in
let Unique = catalog.unique in
let Strings = catalog.strings in
let LocalId = catalog.key in
let CompetencyId = catalog.competency-id in
let Order = catalog.order in
let Segment = catalog.segment in
let TopicPath = catalog.topic-path in
let Reference = catalog.reference in
let Scope = "(PLAN-[0-9]{2}|LAB-[0-9]{2}//EX-[0-9]{2})//" in
let ActivityOperationId = std.string.Matches "^(%{Segment}|OP@%{Scope}ACT:%{Segment}//%{Segment})$" in
let OperationId = std.string.Matches "^(%{Segment}|OP@%{Scope}ACT:%{Segment}//%{Segment}|OP@(LAB-[0-9]{2}//EX-[0-9]{2}|QUIZ-[0-9]{2})//CHECK:%{Segment}//%{Segment})$" in
let Role = Choice ["assume", "introduce", "guided", "independent", "practise"] in
let Sections =
  std.contract.Sequence [
    Array { heading | Title, text | Text },
    std.array.NonEmpty,
    std.contract.from_predicate (fun xs =>
      let names = std.array.map (fun s => s.heading) xs in
      names == std.array.dedup names
    ),
  ]
in
let LevelPattern = "^LVL@CMP:%{Segment}//%{Segment}/(basic|intermediate|advanced)$" in
let LevelRef = Reference LevelPattern in
let Ordered = fun order entries =>
  std.array.map (fun name => entries."%{name}") (order | Order entries)
in
let Named = fun derive =>
  std.contract.Sequence [
    {
      _ : std.contract.from_predicate (fun member =>
        !(std.record.has_field "id" member || std.record.has_field "key" member)
      )
    },
    std.contract.custom (fun _ entries =>
      'Ok (std.record.map (fun key body => body & derive key) entries)
    ),
  ]
in
let Operations = fun scope =>
  Named (fun slug => { key = slug, id = if scope == null then slug else "OP@%{scope}//%{slug}" })
in
let ActionNames = ["recognize", "recall", "explain", "apply"] in
let Actions =
  std.contract.Sequence [
    Array (Choice ActionNames),
    std.array.NonEmpty,
    Unique,
  ]
in
let Guidance = Choice ["guided", "independent", "unknown"] in
let Performance = Choice ["recognize", "explain", "procedure", "apply", "changed-case", "unknown"] in
let Timing = Choice ["before-session", "before-lecture", "quiz-start", "before-lab", "entry", "week-end", "unknown"] in
# Resolve by registry key, then verify the complete ID (including the topic).
# Levels have no global key. Their ID names the competency, indicator and rank.
let registry = import "registry.ncl" in
let Canonical = fun target =>
  (match {
    'Concept => registry.concepts."%{target.key}",
    'Principle => registry.principles."%{target.key}",
    'Tool => registry.tools."%{target.key}",
    'Competency => registry.competencies."%{target.key}",
    'IndicatorLevel =>
      let path = std.string.split "//" (std.string.replace "LVL@CMP:" "" target.id) in
      let name = std.array.at 0 path in
      let parts = std.string.split "/" (std.array.at 1 path) in
      let indicator = std.array.at 0 parts in
      let rank = std.array.at 1 parts in
      registry.competencies."%{name}".indicators."%{indicator}".levels."%{rank}",
  }) target.entity-type
in
let Registered = fun reference =>
  std.contract.Sequence [
    reference,
    std.contract.custom (fun _ target =>
      let canonical = Canonical target in
      if std.array.elem target.id (import "registry-ids.ncl") && canonical.id == target.id then
        'Ok canonical
      else
        'Error { message = "Expected a registered course reference" }
    ),
  ]
in
let Direct = fun reference => std.contract.Sequence [Registered reference, catalog.export-id] in
let Term = Direct (Reference "^(CONCEPT|PRIN)@TOPIC:%{TopicPath}//%{Segment}$") in
let CoverageItem = Direct (std.contract.any_of [catalog.item-id, catalog.tool-id, LevelRef]) in
let EvidenceTarget = std.contract.any_of [CoverageItem, { unresolved | Text }] in
# The enclosing owner supplies the point and file. A locator selects a passage
# within it. An explicit source cites a different file.
let Evidence =
  Array {
    location | optional | Choice ["exam", "quiz"],
    item | EvidenceTarget,
    role | Choice ["mention", "introduce", "demonstrate", "practise", "assume"],
    evidence | Choice ["planned", "authored"],
    performance | optional | Performance,
    guidance | optional | Guidance,
    support | optional | Text,
    reason | optional | Text,
    scope_id | optional | LocalId,
    scope | optional | Text,
    source | optional | Text,
    locator | optional | Text,
    anchor | optional | Text,
    timing | optional | Timing,
    refines | optional | Bool,
  }
in
let ToolList = std.contract.Sequence [ Array (Direct catalog.tool-id), catalog.unique-refs] in
let Teaching =
  std.contract.Sequence [
    Array { item | Registered catalog.item-id, role | Role },
    std.contract.from_predicate (fun links =>
      let ids = std.array.map (fun link => link.item.id) links in
      ids == std.array.dedup ids
    ),
  ]
in
let KnowledgeGroups = fun Items =>
  std.contract.Sequence [
    { _ : Items },
    std.contract.from_predicate (fun groups =>
      std.array.all (fun key => std.array.elem key ActionNames) (std.record.fields groups)
    ),
  ]
in
let LearningTargets = {
  knowledge | optional | KnowledgeGroups (std.contract.Sequence [ Array Term, catalog.unique-refs]),
  tools | optional | ToolList,
  levels | optional | Array (Direct LevelRef) | catalog.unique-refs,
}
in
let OperationItems = fun Knowledge =>
  {
    knowledge | optional | Knowledge,
    levels | optional | Array (Direct LevelRef),
  }
in
let Performances = OperationItems (KnowledgeGroups (Array Term)) in
# An empty action denotes exposure or an exact level.
let Pairs = fun group =>
  # The coverage index also processes exported plans, whose edges are IDs.
  let pairs = fun name =>
    std.array.map (fun ref =>
      { item = if std.is_record ref then ref.id else ref, action = name }
    )
  in
  let knowledge = std.record.get_or "knowledge" {} group in
  let terms =
    if std.is_array knowledge then
      pairs "" knowledge
    else
      std.array.flat_map
        (fun action => pairs action (std.record.get_or action [] knowledge))
        ActionNames
  in
  terms @ pairs "" (std.record.get_or "levels" [] group)
in
let SolutionStep = {
  entity-type | [| 'Operation |] | default = 'Operation,
  key | optional | LocalId,
  id | OperationId | default = key,
  action | doc "What the learner or demonstrator does." | Text,
  result | doc "Observable outcome of the action." | Text,
  requires | optional | Performances,
}
in
# Compare IDs after Direct has resolved registry records, including aliases.
let Relationships =
  std.contract.from_predicate (fun op =>
    let get = fun field => std.record.get_or field {} op in
    let has = fun field => std.record.has_field field op in
    let groups = std.array.map get ["requires", "introduces", "practises", "assesses"] in
    let pairs = std.array.flat_map Pairs groups in
    has "requires"
    && (!(has "introduces") || Pairs op.introduces != [])
    && (if has "role" then has "introduces" || has "practises" else Pairs (get "assesses") != [] || has "review-gap")
    && pairs == std.array.dedup pairs
  )
in
let ActorMatches = fun staff op =>
  if staff then
    op.role == "introduce" && !(std.record.has_field "practises" op)
  else
    !(std.record.has_field "observations" op)
in
let ActivityActor =
  std.contract.from_predicate (fun step =>
    let staff = std.record.get_or "actor" "student" step == "staff" in
    std.array.all
      (ActorMatches staff)
      (std.record.values step.operations)
  )
in
let AssessmentStep = SolutionStep & { assesses | optional | Performances } in
let ActivityStep = {
  id | ActivityOperationId,
  action | doc "What the learner or demonstrator does." | Text,
  result | doc "Observable outcome of the action." | Text,
  role | doc "How this operation contributes to learning." | Role,
  introduces | optional | OperationItems (Array Term),
  practises | optional | Performances,
  observations | optional | Array Text | std.array.NonEmpty,
  changed-case | optional | Bool,
}
in
let LectureStep =
  ActivityStep
  & {
    support | doc "Guidance or materials available for the task." | optional | Text,
  }
in
let ActivityOperation =
  std.contract.Sequence [SolutionStep & LectureStep, Relationships]
in
let AssessmentOperation =
  std.contract.Sequence [AssessmentStep, Relationships]
in
let Problem = {
  kind | [| 'Problem |] | default = 'Problem,
  context | Text,
  observed | Text,
  expected | Text,
  stakes | Text,
}
in
let AudienceSupport = {
  student | optional | Text,
  instructor | optional | Text,
}
in
let LabStep = {
  student-section | optional | Title,
  guidance | optional | AudienceSupport,
  troubleshooting | optional | AudienceSupport,
}
in
let LabActivity = {
  entity-type | [| 'LabActivity |] | default = 'LabActivity,
  # `key` is the local slug; `id` is that slug or the full ACT@ identity.
  key | optional | LocalId,
  id
    | std.string.Matches "^(%{Segment}|ACT@%{Scope}%{Segment})$"
    | default
    = key,
  actor | optional | Choice ["student", "staff"],
  minutes | doc "Time allocated to this activity in minutes." | std.number.PosNat,
  requires | optional | Strings,
  task | doc "What participants do during this activity." | Text,
  operation-scope | not_exported | default = null,
  operations-order | Order operations,
  operations
    | Operations operation-scope
    | { _ : (SolutionStep & ActivityStep & LabStep) }
    | { _ : Relationships },
}
in
# The links must be a subsequence of the unique public headings. Filtering
# also rejects repeated and unknown links without requiring every step to link.
let StudentSectionOrder =
  std.contract.from_predicate (fun exercise =>
    if !(std.record.has_field "activities" exercise) then
      true
    else
      let steps =
        std.array.flat_map
          (fun activity => Ordered activity.operations-order activity.operations)
          (Ordered exercise.activities-order exercise.activities)
      in
      let links =
        std.array.flat_map
          (fun step =>
            if std.record.has_field "student-section" step then [step.student-section] else []
          )
          steps
      in
      let headings = std.array.map (fun section => section.heading) exercise.student.sections in
      links == std.array.filter (fun heading => std.array.elem heading links) headings
  )
in
let Activities = fun kind scope =>
  Named (fun name =>
    let identity =
      if kind == 'Lecture then
        { id = name }
      else
        { key = name, id = if scope == null then name else "ACT@%{scope}//%{name}" }
    in
    identity & { operation-scope = if scope == null then null else "%{scope}//ACT:%{name}" }
  )
in
let BopppsPhase =
  Choice [
    "Bridge",
    "Objective",
    "Pre-assessment",
    "Participatory",
    "Post-assessment",
    "Summary",
  ]
in
let SlideCoverage = {
  subject | String,
  method | String,
  level | [| 'Remember, 'Understand, 'Apply, 'Analyze, 'Evaluate, 'Create |],
  teaching | Teaching | default = [],
  boppps | optional | BopppsPhase,
  connection | String | optional,
  tradeoff | optional,
}
in
# A paper question may have no defensible catalogue target. Require a private reason.
let QuizStep =
  std.contract.Sequence [
    SolutionStep & { assesses | Performances, review-gap | optional | Text },
    std.contract.from_predicate (fun op =>
      (std.record.has_field "review-gap" op) == (Pairs op.assesses == [])
    ),
  ]
in
let Check = fun step =>
  {
    entity-type | [| 'Check |] | default = 'Check,
    kind | [| 'Demonstration, 'OralExplanation, 'WrittenResponse, 'ArtifactInspection, 'Quiz |],
    prompt | doc "Question or instruction presented to the student." | Text,
    expected | doc "What a successful response must show." | Text,
    guidance | Guidance,
    ta-instructions | optional | Text,
    hint | optional | Text,
    limitations | optional | Text,
    operation-scope | not_exported | default = null,
    operations-order | Order operations,
    operations | Operations operation-scope | { _ : step } | { _ : Relationships },
  }
in
let Checks = fun kind scope =>
  Named (fun slug =>
    let identity = if kind == 'Quiz then {} else { key = slug } in
    identity
    & {
      id = if scope == null then slug else "CHECK@%{scope}//%{slug}",
      operation-scope = if scope == null then null else "%{scope}//CHECK:%{slug}",
    }
  )
in
let Software = {
  software-need | optional | Text,
  no-software | optional | Text,
}
in
let LectureActivityFields = {
  entity-type | [| 'LectureActivity |] | default = 'LectureActivity,
  problem | optional | Problem,
  key | optional | LocalId,
  id
    | std.string.Matches "^(%{Segment}|ACT@%{Scope}%{Segment})$"
    | default
    = key,
  actor | optional | Choice ["student", "staff"],
  minutes | doc "Time allocated to this activity in minutes." | std.number.PosNat,
  requires | optional | Strings,
  task | doc "What participants do during this activity." | Text,
  support | doc "Guidance or materials available for the task." | Text,
  supplied | optional | Strings,
  decisions | optional | Strings,
  results | optional | Strings,
  teaching | optional | Teaching,
  operation-scope | not_exported | default = null,
  operations-order | Order operations,
  operations
    | Operations operation-scope
    | { _ : (SolutionStep & LectureStep) }
    | { _ : Relationships },
}
in
let LectureActivity =
  LectureActivityFields
  & Software
  & {
    actor | Choice ["student", "staff"],
    stage | optional | Text,
    coverage | optional | Array (SlideCoverage & { slide-id | LocalId }),
  }
in
let WithLocalIds =
  std.contract.custom (fun _ definitions =>
    'Ok (std.record.map (fun name body => body & { id = name }) definitions)
  )
in
let Slide = {
  entity-type | [| 'Slide |] | default = 'Slide,
  id | LocalId,
  teaching | Teaching | default = [],
  boppps | optional | BopppsPhase,
}
in
let LectureLinks = {
  entity-type | [| 'Lecture |] | default = 'Lecture,
  introduce | optional | Array (Direct catalog.item-id) | catalog.unique-refs,
  mentioned-tools | optional | ToolList,
  demonstrated-tools | optional | ToolList,
  teaching | optional | Teaching,
  slides | optional | Array Slide,
  ..
}
in
{
  text = Text,
  title = Title,
  choice = Choice,
  guidance = Guidance,
  evidence = Evidence,
  coverage-item = CoverageItem,
  evidence-target = EvidenceTarget,
  term = Term,
  performance = Performance,
  timing = Timing,
  unique = Unique,
  strings = Strings,
  key = LocalId,
  key-fields = catalog.key-fields,
  status = catalog.status,
  lab-id = std.string.Matches "^LAB-[0-9]{2}$",
  lab-exercise-id = std.string.Matches "^EX-[0-9]{2}$",
  # An exercise `id` is its local EX-NN key or the full EX@ identity.
  lab-exercise-ref = std.string.Matches "^(EX-[0-9]{2}|EX@LAB-[0-9]{2}//EX-[0-9]{2})$",
  local-id = LocalId,
  item-id = Registered catalog.item-id,
  level = Registered LevelRef,
  export-id = catalog.export-id,
  unique-refs = catalog.unique-refs,
  knowledge-actions = Actions,
  learning-targets = LearningTargets,
  operation-id = OperationId,
  operation-pairs = Pairs,
  operation = ActivityOperation,
  activity-actor = ActivityActor,
  demonstration = std.contract.Sequence [ActivityOperation, std.contract.from_predicate (ActorMatches true)],
  learning-operation = std.contract.Sequence [ActivityOperation, std.contract.from_predicate (ActorMatches false)],
  assessment-operation = AssessmentOperation,
  competency-id = CompetencyId,
  competency-ref = Direct (Reference "^CMP:%{Segment}$"),
  assumption-id = std.string.Matches "^ASM:%{Segment}$",
  constraint-id = std.string.Matches "^CON:%{Segment}$",
  pain-point-id = std.string.Matches "^PP:%{Segment}$",
  tos-id = std.string.Matches "^TOS:%{Segment}$",
  risk-id = std.string.Matches "^RISK:%{Segment}$",
  decision-id = std.string.Matches "^CDR:%{Segment}$",
  tool-id = Registered catalog.tool-id,
  teaching = Teaching,
  slide = Slide,
  slide-definitions = std.contract.Sequence [WithLocalIds, { _ : Slide }],
  slide-coverage = SlideCoverage,
  boppps-phase = BopppsPhase,
  sections = Sections,
  problem = Problem,
  activity = std.contract.Sequence [LectureActivityFields, ActivityActor],
  lab-activity-fields = LabActivity,
  student-section-order = StudentSectionOrder,
  paired-activities =
    std.contract.from_predicate (fun owner =>
      std.record.has_field "activities" owner == std.record.has_field "activities-order" owner
    ),
  ordered = Ordered,
  order = Order,
  lab-activities = Activities 'Lab,
  lecture-activity = LectureActivity,
  lecture-links = LectureLinks,
  lecture =
    LectureLinks
    & {
      plan | not_exported | std.string.Matches "^PLAN-[0-9]{2}$",
      activities-order | Order activities,
      activities | Activities 'Lecture plan | { _ : LectureActivity } | { _ : ActivityActor },
      ..
    },
  quiz-checks = Checks 'Quiz,
  quiz-question = Check QuizStep & Software,
  check-ref = std.string.Matches "^(%{Segment}|CHECK@(LAB-[0-9]{2}//EX-[0-9]{2}|QUIZ-[0-9]{2})//%{Segment})$",
  checkpoint = {
    scope
      | doc "Lab and exercise prefix supplied by the schedule."
      | not_exported
      | std.contract.from_predicate (fun value => value == null || std.string.is_match "^LAB-[0-9]{2}//EX-[0-9]{2}$" value)
      | default
      = null,
    checks-order | doc "Each question key exactly once in display order." | Order checks,
    checks
      | doc "Questions keyed by local ID for one end-of-exercise checkpoint."
      | Checks 'Checkpoint scope
      | { _ : (Check AssessmentStep & { key | LocalId, id | String, follow-ups | optional | Array Text | std.array.NonEmpty }) },
  },
}
