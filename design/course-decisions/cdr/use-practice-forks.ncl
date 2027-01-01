{
  key = "use-practice-forks",
  title = "Give each student a fresh fork for each practice lab",
  status = "Current practice labs",
  introduction = m%"
    Publish each [practice lab](../../labs/lifecycle.md#repository-isolation) in a separate repository with its own Git history.
    Students fork it into their personal GitHub accounts.
    The [exam](../../assessment/exam.md#lab-10) uses an assigned repository.
  "%,
  sections = [
    {
      heading = "Why a fresh fork?",
      text = m%"
        Using branches in a single repository would save setup time each week.
        A fresh fork lets a student start any lab without merging work from earlier weeks or losing previous review history.
        Sharing one fork per pair could leave [one partner doing all the work](../../pain-points/pp/unequal-participation.md).
        Individual forks give both students changes of their own to submit for [review](review-in-pairs.md).
      "%,
    },
    {
      heading = "Access and review",
      text = m%"
        A public fork lets the staging VM [clone over HTTPS](../../delivery/verify-release.md#getting-the-script-onto-a-basic-vm) without GitHub credentials.
        Keep unreleased incidents and solutions out of public forks.
        Reconsider public access before distributing restricted material.
        Time the [fresh fork setup](../../delivery/collaboration.md#set-up-a-fresh-fork-for-each-lab) during rehearsal to check that it fits the lab budget.
      "%,
    },
  ],
} | (import "../decision.ncl")
