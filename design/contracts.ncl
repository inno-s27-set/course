let Text = std.string.Matches "\\S" in
let Title = std.contract.Sequence [Text, std.string.Matches "^[^\\r\\n]+$"] in
let Choice = fun choices => std.contract.from_predicate (fun x => std.array.elem x choices) in
let Unique = std.contract.from_predicate (fun xs => xs == std.array.dedup xs) in
let Strings = std.contract.Sequence [ Array Text, Unique] in
let Segment = "[a-z][a-z0-9]*(-[a-z0-9]+)*" in
let TopicPath = "%{Segment}(/%{Segment})*" in
let ItemPattern = "^(((CONCEPT|PRIN)@TOPIC:%{TopicPath}//%{Segment})|CMP:%{Segment})$" in
# Registry terms carry metadata. Keep references as IDs in exported plans and labs.
let Reference = fun pattern =>
  std.contract.custom (fun label value =>
    let id = if std.is_record value then value.id else value in
    std.contract.check (std.string.Matches pattern) label id
  )
in
let ItemId = Reference ItemPattern in
let CompetencyId = std.string.Matches "^CMP:%{Segment}$" in
let ToolId = Reference "^TOOL@TOPIC:%{TopicPath}//%{Segment}$" in
let LocalId = std.string.Matches "^%{Segment}$" in
let Scope = "(PLAN-[0-9]{2}|LAB-[0-9]{2}//EX-[0-9]{2})//" in
let ActivityOperationId = std.string.Matches "^(%{Segment}|OP@%{Scope}ACT:%{Segment}//%{Segment})$" in
let OperationId = std.string.Matches "^(%{Segment}|OP@%{Scope}ACT:%{Segment}//%{Segment}|OP@(LAB-[0-9]{2}//EX-[0-9]{2}|QUIZ-[0-9]{2})//CHECK:%{Segment}//%{Segment})$" in
let Role = Choice ["assume", "introduce", "guided", "independent", "practise"] in
let Teaching =
  std.contract.Sequence [
    { _ : Role },
    std.record.FieldsMatch ItemPattern,
  ]
in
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
# Compare the sorted order with the unique record fields. This also rejects duplicates.
let Order = fun entries =>
  std.contract.Sequence [
    Array LocalId,
    std.array.NonEmpty,
    std.contract.from_predicate (fun xs => std.array.sort std.string.compare xs == std.record.fields entries),
  ]
in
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
let Actions =
  std.contract.Sequence [
    Array (Choice ["recognize", "recall", "explain", "apply"]),
    std.array.NonEmpty,
    Unique,
  ]
in
let Guidance = Choice ["guided", "independent", "unknown"] in
let Performance = Choice ["recognize", "explain", "procedure", "apply", "changed-case", "unknown"] in
let Timing = Choice ["before-session", "before-lecture", "quiz-start", "before-lab", "entry", "week-end", "unknown"] in
# The enclosing owner supplies the point and file. A locator selects a passage
# within it. An explicit source cites a different file.
let Evidence =
  Array {
    location | optional | Choice ["exam", "quiz"],
    item | std.contract.any_of [Text, { unresolved | Text }],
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
# Resolve direct references before comparing IDs. The registry itself imports
# these contracts when building competency records.
let Registered = fun reference =>
  std.contract.Sequence [
    reference,
    std.contract.from_predicate (fun id => std.array.elem id (import "registry-ids.ncl")),
  ]
in
let Direct = fun reference =>
  std.contract.Sequence [std.contract.from_predicate std.is_record, Registered reference]
in
let Term = Direct (Reference "^(CONCEPT|PRIN)@TOPIC:%{TopicPath}//%{Segment}$") in
let Objectives =
  std.contract.Sequence [
    Array { item | Term, actions | Actions },
    std.contract.from_predicate (fun entries =>
      let items = std.array.map (fun entry => entry.item) entries in
      items == std.array.dedup items
    ),
  ]
in
let ToolList = std.contract.Sequence [ Array (Direct ToolId), Unique] in
let ToolSelection =
  std.contract.Sequence [
    {
      environment | ToolList,
      optional | optional | ToolList,
      bindings | optional | Array { level | Direct LevelRef, choices | ToolList },
      evidence
        | optional
        | Array {
          item | Direct ToolId,
          scope | optional | Text,
          scope_id | optional | LocalId,
          performance | optional | Performance,
          support | optional | Text,
          source | optional | Text,
          locator | optional | Text,
        },
    },
    std.contract.from_predicate (fun tools =>
      let get = fun field => std.record.get_or field [] tools in
      let levels = std.array.map (fun b => b.level) (get "bindings") in
      let items = std.array.map (fun d => d.item) (get "evidence") in
      let inventory = tools.environment @ get "optional" in
      inventory == std.array.dedup inventory
      && levels == std.array.dedup levels
      && items == std.array.dedup items
      && std.array.all (fun item => std.array.elem item inventory) items
      && std.array.all (fun b =>
        std.array.length b.choices < 2
        || std.array.all (fun item => !(std.array.elem item tools.environment)) b.choices
      ) (get "bindings")
    ),
  ]
in
let OperationTools =
  std.contract.custom (fun label value =>
    std.contract.check (if std.is_record value then ToolSelection else ToolList) label value
  )
in
let LearningTargets = {
  knowledge | optional | Objectives,
  tools | optional | OperationTools,
  competencies | optional | Array (Direct LevelRef) | Unique,
}
in
# Keep the evidence collectors' flat ID arrays after checking each group.
let OperationItems =
  std.contract.Sequence [
    {
      concepts | optional | Array (Direct (Reference "^CONCEPT@TOPIC:%{TopicPath}//%{Segment}$")),
      principles | optional | Array (Direct (Reference "^PRIN@TOPIC:%{TopicPath}//%{Segment}$")),
      competencies | optional | Array (Direct (Reference "^CMP:%{Segment}$")),
      levels | optional | Array (Direct LevelRef),
    },
    std.contract.custom (fun _ groups =>
      let get = fun field => std.record.get_or field [] groups in
      'Ok (get "concepts" @ get "principles" @ get "competencies" @ get "levels")
    ),
    Unique,
  ]
in
let SolutionStep = {
  key | optional | LocalId,
  id | OperationId | default = key,
  action | doc "What the learner or demonstrator does." | Text,
  result | doc "Observable outcome of the action." | Text,
  requires | optional | OperationItems,
}
in
# Compare IDs after Direct has resolved registry records, including aliases.
let Relationships =
  std.contract.from_predicate (fun op =>
    let get = fun field => std.record.get_or field [] op in
    let has = fun field => std.record.has_field field op in
    let refs = get "requires" @ get "introduces" @ get "practises" @ get "assesses" in
    let annotations = std.array.map (fun entry => entry.item) (get "knowledge") in
    let bindings = std.record.get_or "bindings" [] (std.record.get_or "tools" {} op) in
    std.array.all (fun b => std.array.elem b.level refs) bindings
    && has "requires"
    && (!(has "introduces") || op.introduces != [])
    && (if has "role" then has "introduces" || has "practises" else get "assesses" != [])
    && refs == std.array.dedup refs
    && std.array.all (fun item => std.array.elem item refs) annotations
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
let Targets = SolutionStep & { knowledge | optional | Objectives, tools | optional | ToolSelection } in
let AssessmentStep = Targets & { assesses | optional | OperationItems } in
let ActivityStep = {
  id | ActivityOperationId,
  action | doc "What the learner or demonstrator does." | Text,
  result | doc "Observable outcome of the action." | Text,
  role | doc "How this operation contributes to learning." | Role,
  introduces | optional | OperationItems,
  practises | optional | OperationItems,
  observations | optional | Array Text | std.array.NonEmpty,
  changed-case | optional | Bool,
}
in
let LectureStep = ActivityStep & {
  support | doc "Guidance or materials available for the task." | optional | Text,
}
in
let ActivityOperation =
  std.contract.Sequence [Targets & LectureStep, Relationships]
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
    | { _ : (Targets & ActivityStep & LabStep) }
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
  teaching | Teaching | default = {},
  boppps | optional | BopppsPhase,
  connection | String | optional,
  tradeoff | optional,
}
in
let Check = {
  kind | [| 'Demonstration, 'OralExplanation, 'WrittenResponse, 'ArtifactInspection, 'Quiz |],
  prompt | doc "Question or instruction presented to the student." | Text,
  expected | doc "What a successful response must show." | Text,
  guidance | Guidance,
  ta-instructions | optional | Text,
  hint | optional | Text,
  limitations | optional | Text,
  operation-scope | not_exported | default = null,
  operations-order | Order operations,
  operations | Operations operation-scope | { _ : AssessmentStep } | { _ : Relationships },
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
    | { _ : (Targets & LectureStep) }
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
  id | LocalId,
  teaching | Teaching | default = {},
  boppps | optional | BopppsPhase,
}
in
{
  text = Text,
  title = Title,
  choice = Choice,
  guidance = Guidance,
  evidence = Evidence,
  performance = Performance,
  timing = Timing,
  unique = Unique,
  strings = Strings,
  key = LocalId,
  key-fields = std.record.FieldsMatch "^%{Segment}$",
  status = Choice ["current", "proposed", "retired"],
  lab-id = std.string.Matches "^LAB-[0-9]{2}$",
  lab-exercise-id = std.string.Matches "^EX-[0-9]{2}$",
  # An exercise `id` is its local EX-NN key or the full EX@ identity.
  lab-exercise-ref = std.string.Matches "^(EX-[0-9]{2}|EX@LAB-[0-9]{2}//EX-[0-9]{2})$",
  local-id = LocalId,
  item-id = ItemId,
  knowledge-actions = Actions,
  learning-targets = LearningTargets,
  operation-id = OperationId,
  operation = ActivityOperation,
  activity-actor = ActivityActor,
  demonstration = std.contract.Sequence [ActivityOperation, std.contract.from_predicate (ActorMatches true)],
  learning-operation = std.contract.Sequence [ActivityOperation, std.contract.from_predicate (ActorMatches false)],
  assessment-operation = AssessmentOperation,
  competency-id = CompetencyId,
  assumption-id = std.string.Matches "^ASM:%{Segment}$",
  constraint-id = std.string.Matches "^CON:%{Segment}$",
  pain-point-id = std.string.Matches "^PP:%{Segment}$",
  tos-id = std.string.Matches "^TOS:%{Segment}$",
  risk-id = std.string.Matches "^RISK:%{Segment}$",
  decision-id = std.string.Matches "^CDR:%{Segment}$",
  tool-id = ToolId,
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
  lecture = {
    plan | not_exported | std.string.Matches "^PLAN-[0-9]{2}$",
    activities-order | Order activities,
    activities | Activities 'Lecture plan | { _ : LectureActivity } | { _ : ActivityActor },
    ..
  },
  quiz-checks = Checks 'Quiz,
  quiz-question = Check & Software,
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
      | { _ : (Check & { key | LocalId, id | String, follow-ups | optional | Array Text | std.array.NonEmpty }) },
  },
}
