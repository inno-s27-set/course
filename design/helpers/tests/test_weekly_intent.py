"""Weekly decisions survive edits to the schedule and evidence."""
from course_coverage import Event, analyze, scheduled_events
from render.weekly_intent import weekly_review

ITEM = "PRIN@TOPIC:database//latest-accepted-update"
BASIC = "LVL@CMP:inspect-stored-state//compare-rows/basic"
HIGH = BASIC.replace("basic", "intermediate")


def week(number, *ops):
    return dict(id=f"PLAN-{number:02}", week=number,
                lecture=dict(activities=[dict(id="session", operations=list(ops))]))


def operation(name, role="guided", action="apply"):
    targets = dict(introduces=dict(knowledge=[ITEM])) if role == "introduce" else dict(practises=dict(knowledge={action: [ITEM]}))
    return dict(id=name, role=role, requires={}, **targets)


def quiz(op):
    if "role" in op:
        op.pop("role")
        op["assesses"] = op.pop("practises")
    return dict(id="question", kind="Quiz", guidance="independent", operations=[op])


def page(plan, *others, graph=(), source=scheduled_events):
    course = analyze({p["id"]: p for p in (plan, *others)}, graph, event_source=source)
    return "\n".join(weekly_review(plan, course))


def test_removing_practice_leaves_expected_action_and_exposure():
    plan = week(1, operation("model", "introduce", "explain"), operation("try"))
    plan["outcomes"] = dict(expected=dict(knowledge={"apply": [ITEM]}))
    before = page(plan)
    assert f"**[Expected](plan.ncl)** · `{ITEM}` · apply · No mapped check" in before
    assert f"**Exposure** · `{ITEM}`" in before
    assert "explain" not in before
    assert "W1 lecture · model" in before
    plan["lecture"]["activities"][0]["operations"].pop()
    assert f"**[Expected](plan.ncl)** · `{ITEM}` · apply · No mapped practice or check" in page(plan)


def test_harder_quiz_does_not_match_target_or_use_later_preparation():
    plan = week(2, dict(id="later", role="independent", requires={}, practises=dict(levels=[HIGH])))
    plan["outcomes"] = dict(expected=dict(levels=[BASIC]))
    plan["quiz-questions"] = [quiz(dict(id="hard", requires={}, assesses=dict(levels=[HIGH])))]
    result = page(plan)
    assert f"`{BASIC}` · No mapped introduction or practice or check" in result
    assert f"**Additional** · `{HIGH}`" in result
    assert "**Unsupported in mappings**" in result
    assert "W2 quiz · hard](../../../../assessment/quizzes/quiz/QUIZ-02.ncl)" in result
    assert "Earlier this week — Check" in result


def test_required_recall_and_quiz_sampling_earn_no_action_credit():
    plan = week(2, dict(id="predict", role="guided", requires=dict(knowledge=dict(recall=[ITEM])),
                        practises=dict(knowledge=dict(apply=[ITEM]))))
    plan["outcomes"] = dict(expected=dict(knowledge={"recall": [ITEM], "apply": [ITEM]}))
    question = quiz(dict(id="select", requires={}, assesses=dict(knowledge=dict(recognize=[ITEM]))))
    question["sampling"] = dict(performance="apply", guidance="independent")
    plan["quiz-questions"] = [question]
    outcomes, preparation = page(plan).split("### Preparation before use")
    assert f"`{ITEM}` · recall · No mapped introduction or practice or check" in outcomes
    assert f"`{ITEM}` · apply · No mapped introduction or check" in outcomes
    assert f"**Additional** · `{ITEM}` · recognize" in outcomes
    assert f"`{ITEM}` · recall — Requirement" in preparation
    assert f"`{ITEM}` · recognize — Check" in preparation


def test_guidance_and_earlier_checks_are_distinct_from_practice():
    first = week(1, operation("try"))
    first["quiz-questions"] = [quiz(operation("prior"))]
    second = week(2)
    second["quiz-questions"] = [quiz(operation("now"))]
    later = week(3)
    later["quiz-questions"] = [quiz(operation("future"))]
    result = page(second, first, later)
    assert "**Unsupported independent work**" in result
    assert "Earlier weeks — Check · [W1 quiz · prior" in result
    assert "Practice · [W1 lecture · try" in result
    assert "future" not in result
    first["lecture"]["activities"][0]["operations"][0]["role"] = "independent"
    assert "**Prior weeks**" in page(second, first)
    second["inputs"] = dict(assumed=dict(knowledge={"apply": [ITEM]}, scope="Supplied command only"))
    result = page(second, later)
    assert "Supplied command only" in result and "**Assumed · verify scope" in result
    assert "Earlier weeks — Check" not in result


def test_prerequisites_and_within_week_order():
    plan = week(1, operation("first"), dict(id="use", role="guided", requires={}, practises=dict(levels=[BASIC])))
    graph = [dict(item=BASIC, requires=[dict(item=ITEM, performance="apply", source="article",
                                            reason="Interpret rows")])]
    result = page(plan, graph=graph)
    assert f"**Earlier in week** · `{ITEM}` · apply — Practice · [W1 lecture · use" in result
    assert "Earlier this week — Practice · [W1 lecture · first" in result
    assert "Interpret rows" in result


def test_unmapped_check_unknown_action_and_authored_evidence():
    plan = week(2)
    plan["quiz-questions"] = [quiz(dict(id="unmapped", requires={}, assesses={}, **{"review-gap": "Evidence incomplete."}))]
    assert "**Unknown indicator level**" in page(plan)
    plan["quiz-questions"] = [quiz(operation("now"))]
    earlier = week(1)
    earlier["lecture"]["activities"][0]["teaching"] = {ITEM: "guided"}
    assert "action unknown" in page(earlier)
    assert "**Unknown earlier action**" in page(plan, earlier)

    def source(p):
        if p is earlier:
            at = dict(plan=p["id"], location="lecture", anchor="worksheet")
            yield Event(ITEM, "practise", at, "worksheet", actions=("apply",), evidence="authored",
                        guidance="independent", scope="supplied rows")
        else:
            yield from scheduled_events(p)

    assert "authored · independent · supplied rows" in page(earlier, source=source)
    assert "**Unsupported in mappings**" in page(plan, earlier, source=source)


def test_incomparable_evidence_cannot_prepare_itself_or_another_use():
    plan = week(1, operation("try"))
    plan["lecture"]["activities"][0]["teaching"] = {BASIC: "guided"}
    plan["lecture"]["activities"][0]["operations"][0]["practises"]["levels"] = [BASIC]
    result = page(plan).split("### Preparation before use")[1]
    assert result.count("**Unknown order**") == 2
    assert "Earlier this week" not in result
    assert "Order unknown — Practice" in result


def test_decision_scope_and_empty_categories():
    first, second = week(1), week(2)
    second["outcomes"] = dict(expected=dict(levels=[]))

    def source(p):
        at = dict(plan=p["id"], location="lecture", anchor="filter")
        yield Event(BASIC, "practise", at, "worksheet", guidance="guided",
                    scope_id="choose-filter" if p is second else "copy-filter")

    result = page(second, first, source=source)
    assert "Undecided — knowledge, tools" in result
    assert "None selected — competencies" in result
    second["outcomes"]["expected"] = {"knowledge": {}}
    empty = page(second, first, source=source)
    assert "None selected — knowledge" in empty
    assert "Undecided — competencies, tools" in empty
    assert f"**Undecided** · `{BASIC}`" in empty
    assert f"**Additional** · `{BASIC}`" in result
    assert "**Unsupported in mappings**" in result
    assert "choose-filter" in result and "copy-filter" in result
