# Submit a lab

For labs 1–9, check the deadline in SET on Moodle and [find your published lab](README.md#find-my-week).
Follow its README for submission instructions and the report template.
A local pass, a GitHub push or a successful build alone cannot confirm submission.
[Lab 10 has a separate deadline and a frozen submission](#lab-10-and-the-defense).

## Prepare one revision

1. Work in your own fork.
   Include your changes, the released lab’s `REPORT.md` and every file its template asks for.
   Fill in each required section, replace placeholders and check that linked evidence opens at the commit you intend to submit.
   Crop screenshots and remove secrets, account details and private URLs.
   Keep raw logs and environment dumps out of your public fork.
2. Follow the [author and reviewer steps](labs.md#take-both-roles).
   Check that a classmate approved your PR and that you approved a classmate’s PR for this lab.
   If your [partner is absent](labs.md#when-a-partner-is-absent-or-still-working), arrange a replacement.
   Keep both PR links handy if a review is missing from your record.
3. For Week 1, follow the lab’s instructions for [local readiness](setup.md#in-class) and GitHub workflow results.
   For labs 2–9, deploy the intended build to your assigned staging VM.
   Use the lab’s instructions to check the running build revision.
   A working URL or a checkout at the right commit cannot tell you which build is running.

[Report completeness](../design/assessment/assessment.md#required-lab-reports) is checked separately from technical results.
An incomplete report loses the report portion but leaves technical points intact.
You can report a failed check accurately and still have a complete report.

## Confirm your attempt

Request official checks through the course submission site.
Use the controls in the released instructions.
The exact interface and recovery features are still proposals.

- Check the lab, fork and commit.
  Where receipts are available, compare the recorded commit with your intended revision and the server time with the deadline.
  Keep the attempt ID if shown.
- The [time the service receives your request](../design/assessment/assessment.md#deadline-for-official-checks) determines eligibility.
  A request received before the deadline still counts if it finishes later.
  A later push cannot update the files in that attempt.
- Leave staging unchanged while checks are queued or running.
  You can keep working locally.
  The receipt identifies the submitted files, while the checker observes the running service during the check.

## Fix a problem and try again

For a correction, compare your changes with both the approved revision and the deployed build.
These can be different commits.

- **Report only.**
  If you changed only [designated report files](labs.md#changes-after-approval) since approval, the approval stands.
  If only those files differ from the running build, you can also [keep that deployment](../design/assessment/assessment.md#matching-a-deployment-to-a-submission).
- **Code or configuration.**
  Get fresh approval before merging a PR that differs outside those files.
  Redeploy if the running build differs outside them.
  Editing the report after changing a Compose file cannot erase the Compose difference.
- **Failed or blocked check.**
  Compare expected and observed results with the published check.
  Fix a failed prerequisite first, then repeat the affected checks.
  For missing evidence, revisit the template at the submitted commit.

[Submit the corrected commit again](#confirm-your-attempt) before the deadline.
You can retry as often as needed.
The [best total from one completed attempt](../design/assessment/assessment.md#automated-lab-checks) counts.
You cannot combine technical points from one run with report points from another.

## If the site or checker is down

Check Moodle for announcements and any revised deadline.
[Ask a TA for help](README.md#get-unstuck) if submission fails or you cannot confirm the receipt.
Give the lab, approximate time, commit ID and any attempt ID privately.

- **Already received on time.**
  A queue delay alone is fine.
  An interrupted run or checker error cannot replace an earned score.
- **No receipt.**
  If requests still work, submit before the deadline even if the checker is down.
  Otherwise submit through the site as soon as it recovers, before the applicable deadline.
  Follow staff instructions if the deadline has passed.

Staff announce [outage extensions](../design/assessment/assessment.md#submission-outages) in Moodle.
Check for confirmation before assuming extra time.

## Lab 10 and the defense

Submit your [individual investigation report and applied repair](../design/assessment/exam.md#lab-10) together before leaving, by the end of session 10.
The submission stays frozen for your [defense](../design/assessment/exam.md#individual-defense).
The ordinary lab retry rules do not apply.

If a receipt is available, check its revision and time before leaving.
If it is missing or conflicts with your work, tell the supervising staff immediately.
Backup and replacement procedures are still under review.
Do not rely on a later push to replace your exam submission.

[Student handbook](README.md) · [Submission FAQ](faq.md#submission)
