# Quizzes

At the start of sessions 2–10, you have **15 minutes** to answer five questions on paper.
Work individually, closed book and without electronic devices.
The paper includes the commands, diagrams or logs you need.
Choose one of four options for each question.
Each correct answer earns one point.

See [how missed quizzes and the lowest score count](assessment.md#quizzes-and-missed-quizzes).

## What to revise

Open [weekly revision](revision.md) at the week **before** the quiz session.
The first quiz in session 2 covers [Week 1](revision.md#week-1) only.
From session 3 onwards, four questions cover the previous week’s lecture and lab.
One question can come from any earlier week.
The last quiz opens session 10 and focuses on [Week 9](revision.md#week-9).

For session 4, start with [Week 3](revision.md#week-3), then follow its links to Weeks 1 and 2.
Include that earlier material within the 30 minutes set aside for preparation.
Pick an observation from the lab and predict what you would see if one input changed.

## Practice example for session 8

Choose an answer before revealing the explanation.
Only the latest vote per person in each poll counts.
In poll 17, Ana chooses A, Ben chooses B, then Ana switches to B.
Ana also votes A in poll 18.
Both polls close.
Which test would detect a tally that keeps Ana’s first choice for poll 17?

1. Check that the total for poll 17 is two.
2. Check that the results request succeeds.
3. Check that poll 17 shows A=0 and B=2.
4. Check that poll 18 shows A=1 and B=0.

<details>
<summary>Check your reasoning</summary>

Option 3 checks the distribution.
Keeping Ana’s first choice gives 1/1 and still passes the total check.
A successful request and an unchanged control poll can both accompany this error.

</details>

[Student handbook](README.md) · [Assessment FAQ](faq.md#assessment)
