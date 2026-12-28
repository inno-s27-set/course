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
let OperationItem = Reference "(%{ItemPattern})|(%{LevelPattern})" in
# Compare the sorted order with the unique record fields. This also rejects duplicates.
let Ordered = fun order entries =>
  let keys =
    order
      | Array LocalId
      | std.array.NonEmpty
      | std.contract.from_predicate (fun xs => std.array.sort std.string.compare xs == std.record.fields entries)
  in
  std.array.map (fun name => entries."%{name}") keys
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
let ClassifiedTools =
  std.contract.Sequence [
    {
      supporting | optional | ToolList,
      targeted | optional | ToolList,
      details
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
      let refs = get "supporting" @ get "targeted" in
      let items = std.array.map (fun d => d.item) (get "details") in
      (std.record.has_field "supporting" tools || std.record.has_field "targeted" tools)
      && refs == std.array.dedup refs
      && items == std.array.dedup items
      && std.array.all (fun item => std.array.elem item refs) items
    ),
  ]
in
let OperationTools =
  std.contract.custom (fun label value =>
    std.contract.check (if std.is_record value then ClassifiedTools else ToolList) label value
  )
in
let LearningTargets = {
  knowledge | optional | Objectives,
  tools | optional | OperationTools,
  competencies | optional | Array (Direct LevelRef) | Unique,
}
in
let SolutionStep = {
  key | optional | LocalId,
  id | OperationId | default = key,
  action | Text,
  result | Text,
  requires | optional | Array (Direct OperationItem) | Unique,
}
in
# Compare IDs after Direct has resolved registry records, including aliases.
let Legacy = fun op =>
  let has = fun field => std.record.has_field field op in
  !(has "practises" || has "assesses" || has "observations")
  && (if has "introduces" then
        op.introduces != []
        && (if has "competencies" then
              std.array.all (fun ref => !(std.string.is_match "^LVL@" ref)) op.introduces
            else !(has "requires") && op.role == "introduce")
      else has "competencies" || !(has "requires")
        || (op.requires != [] && (std.record.get_or "role" "" op == "assume"
            || (has "tools" && std.is_array op.tools))))
in
let Relationships = fun allow-legacy =>
  std.contract.from_predicate (fun op =>
    let get = fun field => std.record.get_or field [] op in
    let has = fun field => std.record.has_field field op in
    let refs = get "requires" @ get "introduces" @ get "practises" @ get "assesses" in
    let annotations = std.array.map (fun entry => entry.item) (get "knowledge") in
    if allow-legacy && Legacy op then
      let all = refs @ get "competencies" @ annotations in
      all == std.array.dedup all
    else
      has "requires" && !(has "competencies")
      && (!(has "tools") || std.is_record op.tools)
      && (!(has "introduces") || op.introduces != [])
      && (if has "role" then has "introduces" || has "practises" else get "assesses" != [])
      && refs == std.array.dedup refs
      && std.array.all (fun item => std.array.elem item refs) annotations
  )
in
let ActorMatches = fun staff op =>
  if staff then op.role == "introduce" && !(std.record.has_field "practises" op)
  else !(std.record.has_field "observations" op)
in
let ActivityActor = std.contract.from_predicate (fun step =>
  let staff = std.record.get_or "actor" "student" step == "staff" in
  std.array.all
    (fun op => ActorMatches staff op || (staff && Legacy op && op.role == "assume"))
    (std.record.get_or "operations" [] step)
)
in
let Targets = SolutionStep & LearningTargets in
let AssessmentStep = Targets & { assesses | optional | Array (Direct OperationItem) } in
let ActivityStep = {
  id | ActivityOperationId,
  action | Title,
  result | Title,
  role | Role,
  introduces | optional | Array (Direct OperationItem),
  practises | optional | Array (Direct OperationItem),
  observations | optional | Array Text | std.array.NonEmpty,
  changed-case | optional | Bool,
  support | optional | Text,
}
in
let ActivityOperation = fun allow-legacy =>
  std.contract.Sequence [Targets & ActivityStep, Relationships allow-legacy]
in
let AssessmentOperation = fun allow-legacy =>
  std.contract.Sequence [AssessmentStep, Relationships allow-legacy]
in
let Problem = {
  kind | [| 'Problem |] | default = 'Problem,
  context | Text,
  observed | Text,
  expected | Text,
  stakes | Text,
}
in
let Activity = {
  problem | optional | Problem,
  # `key` is the local slug; `id` is that slug or the full ACT@ identity.
  key | optional | LocalId,
  id
    | std.string.Matches "^(%{Segment}|ACT@%{Scope}%{Segment})$"
    | default
    = key,
  actor | optional | Choice ["student", "staff"],
  minutes | std.number.PosNat,
  requires | optional | Strings,
  task | Text,
  support | Text,
  supplied | optional | Strings,
  decisions | optional | Strings,
  results | optional | Strings,
  teaching | optional | Teaching,
  operation | optional | not_exported,
  operations | Array (ActivityOperation true) | std.array.NonEmpty,
}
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
  prompt | Text,
  expected | Text,
  guidance | Guidance,
  ta-instructions | optional | Text,
  hint | optional | Text,
  limitations | optional | Text,
  operation-order | not_exported | Array LocalId,
  operation | not_exported,
  operations | Array (AssessmentOperation true) =
    Ordered
      operation-order
      (
        std.record.map
          (fun slug step =>
            step
            & {
              key = slug,
              id = if operation-scope == null then slug else "OP@%{operation-scope}//%{slug}",
            }
          )
          operation
      ),
  operation-scope | not_exported | default = null,
}
in
let Software = {
  software-need | optional | Text,
  no-software | optional | Text,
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
  operation = ActivityOperation true,
  activity-actor = ActivityActor,
  demonstration = std.contract.Sequence [ActivityOperation false, std.contract.from_predicate (ActorMatches true)],
  learning-operation = std.contract.Sequence [ActivityOperation false, std.contract.from_predicate (ActorMatches false)],
  assessment-operation = AssessmentOperation false,
  competency-id = CompetencyId,
  assumption-id = std.string.Matches "^ASM:%{Segment}$",
  constraint-id = std.string.Matches "^CON:%{Segment}$",
  pain-point-id = std.string.Matches "^PP:%{Segment}$",
  tos-id = std.string.Matches "^TOS:%{Segment}$",
  risk-id = std.string.Matches "^RISK:%{Segment}$",
  decision-id = std.string.Matches "^CDR:%{Segment}$",
  tool-id = ToolId,
  capabilities =
    std.contract.Sequence [
      key-fields,
      { _ : Text },
    ],
  teaching = Teaching,
  slide = Slide,
  slide-definitions = std.contract.Sequence [WithLocalIds, { _ : Slide }],
  slide-coverage = SlideCoverage,
  boppps-phase = BopppsPhase,
  sections = Sections,
  problem = Problem,
  activity = std.contract.Sequence [Activity, ActivityActor],
  ordered = Ordered,
  # Named records stay available to Nickel callers. Only the scheduled arrays
  # cross the export boundary used by the renderers.
  named-activities = fun kind scope =>
    std.record.map (fun name step =>
      let named =
        std.record.map
          (fun slug op =>
            op
            & { key = slug }
            & (if scope == null then { id = slug } else { id = "OP@%{scope}//ACT:%{name}//%{slug}" })
          )
          step.operation
      in
      let body = std.record.remove "operation" (std.record.remove "operation-order" step) in
      body
      & (
        if kind == 'Lecture then
          { id = name }
        else
          { key = name, id = if scope == null then name else "ACT@%{scope}//%{name}" }
      )
      & {
        operation | not_exported = named,
        operations = Ordered step.operation-order named,
      }
    ),
  # Keep the literal record visible to NLS while deriving identities at evaluation.
  activity-definitions = fun kind scope =>
    std.contract.custom (fun _ steps => 'Ok (named-activities kind scope steps)),
  # Keyed steps get their full identity from the enclosing schedule.
  # Local-only IDs are also used in standalone material.
  scoped-activities = fun scope =>
    std.array.map (fun step =>
      let slug = std.record.get_or "key" step.id step in
      let activity =
        if std.record.has_field "key" step then
          step & { id = "ACT@%{scope}//%{slug}" }
        else
          step
      in
      let operations =
        std.array.map
          (fun op =>
            if std.record.has_field "key" op then
              op & { id = "OP@%{scope}//ACT:%{slug}//%{op.key}" }
            else
              op
          )
          step.operations
      in
      std.record.update "operations" operations activity
    ),
  quiz-question = Check & Software,
  check-ref = std.string.Matches "^(%{Segment}|CHECK@(LAB-[0-9]{2}//EX-[0-9]{2}|QUIZ-[0-9]{2})//%{Segment})$",
  checkpoint = {
    scope
      | doc "Lab and exercise prefix supplied by the schedule."
      | not_exported
      | std.contract.from_predicate (fun value => value == null || std.string.is_match "^LAB-[0-9]{2}//EX-[0-9]{2}$" value)
      | default
      = null,
    check-order | doc "Each question key exactly once in display order." | not_exported | Array LocalId,
    check-by-id
      | doc "Questions keyed by local ID for one end-of-exercise checkpoint."
      | not_exported
      | { _ : Check },
    checks | doc "Ordered questions with IDs derived from the schedule and local keys." =
      let definitions =
        std.record.map
          (fun slug question =>
            question
            & (
              if scope == null then
                {}
              else
                { operation-scope = "%{scope}//CHECK:%{slug}" }
            )
            & {
              key = slug,
              id = if scope == null then slug else "CHECK@%{scope}//%{slug}",
            }
          )
          check-by-id
      in
      Ordered check-order definitions,
  },
}
