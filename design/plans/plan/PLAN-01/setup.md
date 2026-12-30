# Week 1 preparation

Use these proposals alongside the [scheduled activities](activities.md).

## Lab 0 and the first meeting

Publish setup instructions before the first lecture.
Ask students to start before class and bring the first unresolved error.
Reserve the first lab primarily for installation, troubleshooting and verification.
The same checklist continues in class so students who finish early can proceed without repeating setup.

### Proposed preparation checklist

1. Identify the development platform and consult the matching Linux, macOS or WSL instructions.
   Provide a separate installation guide for students choosing dual boot.
2. Check GitHub access, Git, an editor, Nix and Docker using the supplied platform guide.
3. Run a read-only prerequisite check from a terminal.
   It should distinguish missing commands, inaccessible services and missing project dependencies.
   Provide equivalent manual checks in the wiki so the script can be diagnosed too.
4. Bring the check results and a short description of any failure, excluding credentials.

### Lecture 1 opening demonstration (proposed 15 minutes)

Run a supplied Python function that replaces the previous choice for each voter in a dictionary.
Ana and Ben choose A.
Ask students to predict the dictionary and both counts after Ana switches to B.
Step through the update.
Ben still contributes A and Ana now contributes B.
Compare 1/1 with a faulty 2/0.
Ask which assertion distinguishes them and why a total of two cannot.
Return to the same switch once students have practised HTTP and SQL.

### Week 1 instructor procedure

| Lab minutes | Activity                                                                                                        |
| ----------- | --------------------------------------------------------------------------------------------------------------- |
| 0–15        | Group students by the first failing check. Demonstrate how to report the host, command and observed result.     |
| 15–110      | Resolve installation and access problems. Students ready early can start the next steps in pairs.               |
| 110–135     | Follow the guided fork and checkout, enter the project shell and run the Python vote counter locally.           |
| 135–165     | Apply the supplied setup patch and follow the illustrated PR and approval steps. Teach the Git model in week 2. |
| 165–180     | Repeat the smoke check in a fresh terminal and record unresolved blockers for follow-up.                        |

The proposed minimum readiness check is a local checkout with a working development shell and a passing local smoke check.
Require passing local readiness results and GitHub workflow checks for full technical credit.
Allow students to complete the guided PR by the start of session 2.
If a machine remains blocked, let the student follow the demonstration with a partner and record which individual check remains outstanding.
The partner's machine cannot establish individual readiness.
Skip a staging deployment in week 1.

For the week 2 quiz, use examples demonstrated to everyone.
For example, a tool works inside the project shell and is missing in a fresh terminal.
Ask which observation would distinguish a missing host installation from a project-specific tool.
Exclude troubleshooting details only some students encountered.
