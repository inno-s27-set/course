## Repo structure

- syllabus.md
- lectures
- design
- links to lab repos

## TODO

- [x] Software still in the model
- [x] Early leave - oral spot check?
  - Risk - contention
- [x] don't mention debugging gym just for historical reason
- [x] model doc - mark start of example
- [x] Render exercises from toml
  - We render them from nickel + typst
- [x] Decide on the core
  - We had software versions now
  - Now we don't have them because exercises are ok
- [x] Don't publish backlog in labs
  - It's stored outside labs
- [x] Render lecture from nickel
- [x] Make wiki own concepts
- [x] Move topics to wiki
- [x] Use ex-based locators for exercises "LAB-03/investigation-2/compare"
- [x] competencies.toml to nickel
- [x] provide nickel spec for lab
- [x] Which other entities should software be related to
  - dropped SW
- [x] Exercise depends on the version of the software, and it depends on the week.
  - Does exercise define the implementation or implementation decide the exercise?
  - Answer: they define each other
- [x] Introduce lab entity in the model
- [x] nix/modules/md-format.nix - refactor into several files
- [x] Markdown files should link to markdown files, not have to link to nickel files where possible
  - It was just in review
- [x] Use inline quotation in generated files so that it's visible in rendered markdown to readers?
  - No, looks ugly
- [x] Add Nickel to tools
- [x] `introduces` operation may happen not only during lectures
- [x] add repo with feedback
- [x] retire separate tools 
  - introduce competencies about tools
  - associate tools with competencies
- [x] Add competencies for tools?
- [x] What is reading-evidence?
  - removed
- [x] Some tasks about problems with students' submissions using Python's vulnerabilities?
  - We don't use debugging gym
- [x] Or, getting root where you shouldn't using linux vulnerabilities?
  - We don't use debugging gym
- [x] Don't split into investigation and evidence and evaluation and repair.
    - They repair in each lab
    - removed
- [x] Decompose topics
  - Topics moved to wiki
- [x] Acquaintance level with tools
  - We have competency indicator levels for tools
- [x] What are paper-based predictions?
  - Nothing
- [x] Store instructors' readmes in private labs?
  - Yes
- [x] Replace weeks with plans
- [x] Remove references to local notes in PP
- [x] Activities should be inside exercises, not lab plans
- [x] Do we need briefs?
  - Yes, we have no other place to store week overviews
  - And briefs don't spoil too much, I assume
- [x] Keep slug-based ids for CDRs to keep references to them informative like `CDR:private-labs-repository`
- [ ] GitHub Actions - use repository variables to compose a .env for GitHub Actions
- [ ] dev, build, staging - no prod because no users
- [ ] consider dns for VM
- [ ] lab 1 - pretest at the start, check initial knowledge of students (placement test kinda)
- [ ] think about security of our systems so that students don't hack them
- [ ] and if they hack, we should be able to identify who did that
- [ ] What to discuss with TAs weekly?
- [ ] Formalize spot check - it's a checkpoint - TA approaches and asks checkpoint and follow-up questions
- [ ] Should checkpoint aks which patch was selected?
- [ ] As much time as possible in a controlled environment (in the class)
- [ ] Need not to vaste this time -> need to make exercises to the point and a reliable infrastructure
- [ ] TAs are humans - hard to talk 6 hours in a row (2 labs per day) - need to decide how many spot checks to expect
  - TA may withstand more but we shouldn't force
- [ ] Introduce debugger earlier
- [ ] Choose when which competencies will be introduced and which tools
  - We have views for this?
- [ ] Identify things that we need to check
  - We have views for problems (what needs instructors' attention first)
- [ ] Revise which competencies the exam can check
- [ ] Revise proposed vs existing
- [ ] We have repos and technologies in external.
      Maybe we could use this in justification for the choice of technologies for set.
      Then, we'll need to store info inside course repo.

  Maybe we could clone repositories and study them more in-depth to see which are about fullstack and which tools they use

  We have data from swp 26, maybe next year, we'll need to provide data about swp 27 in a similar manner

  What could be layout that supports several years

- [ ] Polls for students during lectures for practice?
- [ ] Decision
  - [ ] reproducible Nix-based env on the VM
  - [ ] Nix devshell not required in dev environment on the developer's machine
    - support both ways
  - [ ] libpq if use psycopg locally - where to get?
- [ ] Decision
  - [ ] Svelte used for readability despite react the most popular choice
- [ ] What should students know about Python and Typescript and Svelte and SQL and clean architecture by lab 7?
- [ ] Diagram that explains the repository
- [ ] Installation instructions (setup)
- [ ] Reconsider lecture approach - theory vs practice ratio
- [ ] What is /predict in LAB-07/EX-03/predict?
- [ ] Which Nickel contracts still have special cases?
- [ ] How did design/helpers/README.md become an authoritative doc?
- [ ] Which type of coverage do we want to see?
- [ ] Make temporary directory for slop (unformalized docs) inside design
- [ ] Add TOS
  - 100% of Must concepts and principles are taught in lectures and labs before being practiced
- [ ] Redistribute handoff
- [ ] Move tools to wiki
- [ ] Provide troubleshooting in wiki
- [ ] Add identity discriminators like for problem to all important entities
- [ ] Remove plan adapters from registry
- [ ] Improve example in LAB-07/EX-03 to avoid connotations

      ```
      ex=lab/exercises/exercise-03
      git apply "$ex/change.patch"
      ```

- [ ] In some places, we access id of something although we could use the typed record itself.
      For example, in lab-07, exercise 03, requires is for composite_key id
- [ ] Simplify catalog.ncl to make records clickable and findable
- [ ] Review assessment, delivery, helpers readme, curriculum, plans articles, checks.md, handoff.md
- [ ] Import competencies in design/registry
- [ ] Decision - why labs are exercises?
      
      To spare time - students know the routine from previous labs.
- [ ] Reuse assessment/exam.md in labs 10, 11
- [ ] Lectures - several BOPPPS
  - B is questions or a well-stated problem
  - postassesmennt is little quiz
  - known-new
- [ ] Labs - progression
- [ ] Frontmatter in generated files - just for important info like status and generated_from
- [ ] Convert pain points, risks, tos
- [ ] in helpers, move render_* to helpers/render
- [ ] don't use the word "tally"
- [ ] don't track revision in plans/review.md?
- [ ] Remove OUT-02 ids
- [ ] competencies - use record for indicators
- [ ] Contract in competencies
- [ ] CDR about using nickel and making all entities clickable
- [ ] registry - map to values, not accessors
- [ ] which concepts we skip
- [ ] CDR about using Nickel 
- [ ] CDR about support go to (Ctrl+click) for all identifiable (having an ID) entities
- [ ] Make lecture-07 slides identifiable and align with other lectures that provide explicit order attribute
- [ ] Get rid of design/curriculum/competencies.ncl?
- [ ] What are items in outcomes.ncl?
- [ ] array of OperationItem - avoid?
- [ ] make checkpoints identifiable
- [ ] we use checkpoints. How to ensure that for all students, the same competency levels are checked?
  - TA may or may not ask questions at a checkpoint. Maybe need to ask students to write answers
  - TA can ask about any checkpoint so you should be ready to explain without your notes
- [ ] State weekly outcomes in plans?
- [ ] Move more logic from Python to Nickel
- [ ] Refactor Nickel to extract rendering logic
- [ ] Support changed scenarios in checks to support knowledge transfer?
- [ ] We agreed that assigned reading may count to provide prerequisite knowledge but how do we express assigned reading?
- [ ] Get rid of registry-ids.ncl assuming lazy evaluation will work
- [ ] Implement labs
      
    | Lab | Task     | Focus                                                      |
    | --- | -------- | ---------------------------------------------------------- |
    | 1   | TASK-117 | Python execution and startup failures                      |
    | 2   | TASK-118 | Git, CI and deployed revisions                             |
    | 3   | TASK-259 | Containers, volumes and persistence                        |
    | 4   | TASK-119 | Networking and reachability                                |
    | 5   | TASK-120 | HTTP, authorization and request correlation                |
    | 6   | TASK-121 | Debugging and structured logs                              |
    | 7   | TASK-260 | Compose, PostgreSQL and query timing                       |
    | 8   | TASK-262 | Full containerization, regression checks and metrics       |
    | 9   | TASK-263 | Guided investigation using logs, metrics and traces        |
    | 10  | TASK-264 | Independent cross-boundary diagnosis and repair evaluation |
- [ ] doc-20
- [ ] need to show students how much time we expect each exercise to take
- [ ] students write reports for checkpoints?
- [ ] We define expectations about knowledge and competencies for each lab?
- [ ] retire tool-indicators and tool-procedures
- [ ] examples in levels like change-container - use accessor
- [ ] retire lab 0
- [ ] exercise report is answers to checkpoint
- [ ] sample using autochecker after everyone has submitted
- [ ] get rid of "legacy" in Python code
- [ ] Review handoff
- [ ] Convert handoff items to CDRs
- [ ] Review CDRs
- [ ] Make CDRs self-contained
- [ ] Align other docs with CDRs
- [ ] Extract course decisions from existing files and move to CDRs
- [ ] Generate typst and pdfs for quizzes
- [ ] Choose a set of competencies for each question in a quiz and generate questions, one question for each time slot
- [ ] Lecture about AI
  - Need to clearly know which parts of context are trustworthy (axioms)
  - Make axioms self-contained (mostly)
  - Need to control the size of this trusted core and not bloat it
  - Need to derive other decisions from the core

## Indicators

- [ ] Check are like competency indicators?
- [ ] Outcomes are what then - what was mastered at which level?
- [ ] Indicators have a closure of prerequisites?

## Important

- [ ] What was taught vs what was checked
- [ ] What is outcome?
      Where could we define it?
      Should lecture and lab have separate outcomes?
- [ ] Track early leaves to see how many finish the lab during the lab
- [ ] Where can we spare time for investigation?
  - [ ] Drop PR reviews

## Ideas

- Different sets of patches - both in lab and in the exam
- Analyzability by first-year students with only C and Java experience
- constraint - students fork to personal accounts
- Tmate to connect to student's machine?
- Check agents' logs - when they appeared?
- [ ] Cap the complexity of codebase proportional to familiarity (for how many labs they work with the codebase)

  - Potential metrics:
    - size
    - number of frs

- Add extra labs that use debugging gym because they're more realistic?
