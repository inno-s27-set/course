# Syllabus

<!-- TODO TL;DR -->
<!-- Understand the system to be able to control it, communicate about it with colleagues, and develop it in a desired way. -->

<!-- TODO check whether another teacher can teach this subject -->

## Software engineering is making tradeoffs

- Projects exist to achieve goals of particular stakeholders in a finite amount of time.
- Stakeholders are all people affected by a project (project goal setters, sponsors, managers, developers, users, etc.).
- Software engineering exists to achieve project goals and address needs of stakeholders by creating software systems.
- Software engineers first learn about project goals, requirements (what restricts the acceptable system behavior), and constraints (what restricts the ways to implement the system, usually non-negotiable).
- They check that requirements and constraints are formulated correctly (verification) and represent what stakeholders want (validation).
- Based on prioritized requirements and constraints, they formulate problems, decompose problems into sub-problems, and solve them.
- Not all problems are solvable under given requirements and constraints.
- Every solution requires making decisions and following them later.
- Most of the decisions (and hence solutions) in software engineering have tradeoffs (when you win on something and lose on something else).
- Even the decision to decompose a problem in a particular way can bring own tradeffs (e.g., create new requirements and constraints).
- Software engineers should be able to identify and evaluate tradeoffs of potential solutions, compare solutions based on these tradeoffs, and choose solutions that fit the project requirements and constraints.

## Software engineering and software system quality

- Stakeholders of the project expect that the software system has a particular quality.
- A software system can have multiple quality characteristics described by a quality model (e.g. [ISO/IEC 25010](https://iso25000.com/en/iso-25000-standards/iso-25010)).
- Stakeholders' expectations should be mapped onto an existing quality model and be recorded as quality requirements.
- Software engineers should agree with stakeholders that they will target these requirements when designing the system so that stakeholders have the right expectations about the quality.
- Quality requirements should be written in the form of unambiguous testable (pass/fail) scenarios that specify how the system responds to an interaction.
- Example of a scenario about the system's time behavior: 100000 users (90% registered, 10% not registered) try to log in every second over a window of 1 hour when the system is operating normally, and at least 99% of login attempts of registered users succeed in under 0.5 seconds and other attempts are handled in under 1 second and 100% of attempts of not registered users fail.
- Software engineers can demonstrate quality of the system to stakeholders by running tests that implement these scenarios.

## Software quality, responsibility, and processes

- Software engineers are responsible for the quality of the software system they build and deliver to users.
- If they want to meet stakeholders' expectations, they should design the software system to satisfy the quality requirements.
- They should ensure that the actual software system satisfies the quality requirements, not only that the design allows to satisfy these requirements.
- Engineers should make the process of building the system enable them to reach the desired quality.
- When there is pressure from the management to use a process that may jeopardize reaching the desired quality (e.g. agentic coding), engineers should evaluate the tradeoffs of the process, communicate them to the management, and negotiate risks.
- Software engineers can apply the proposed process whenever the risk of not achieving the desired quality is acceptable.

## Quality, system understanding, and agentic development

On the one hand:

- The better software engineers understand the system they build and the better they communicate with colleagues (humans and agents), the better they can steer the system development towards desired quality.
- The better engineers understand the system code and the desired system design, the better they can assess whether the code aligns with the desired design.
- The better engineers understand the process of building the software system, the better process improvements they can suggest.

On the other hand:

- The more engineers outsource system understanding to agents, the worse they can independently of agents control how the system evolves, what final quality it has, and how the code aligns with the desired design.

## Configuration management

_Configuration management_ ensures that project assets (software system, docs, etc.) always remain in the desired state even when they change (see [What is configuration management](https://www.ibm.com/think/topics/configuration-management)).

- The better software engineers understand what should be controlled in the project, the more suitable project configuration they can design.
- For example, if functional correctness is important, engineers will think of how to document all functional requirements, which identifiers they should have, how to store these documents, how to make them accessible to others, who can access them, how to mark outdated requirements, etc.
- The better engineers understand what the desired state of assets is according to the configuration, the more effectively and efficiently they can bring assets to that state.

## Decisions, knowledge, and configuration management

To make right decisions, software engineers need true knowledge (up-to-date understanding) of the system.

On the one hand:

- Software engineers have several sources of knowledge about the system and the project:
  - Stored in humans:
    - Own knowledge
    - Colleagues' knowledge
  - Stored in files and databases:
    - Code, specifications, docs
  - Stored in the agent:
    - Knowledge of the model used in the agent
  - Obtained from the interaction with the system:
    - Inspection results
    - Demonstration results
    - Static analysis results
    - Test results
    - Logs, metrics, traces
- A source of truth is a reliable source of knowledge that everyone on the project can trust.
- Ideal configuration management would ensure that:
  - All project assets are collectively a source of truth
  - All assets are aligned with project goals and don't contradict each other
  - All project decisions are documented
  - Specifications are up to date
  - The code conforms to specifications
  - The docs explain what the actual code does
  - It's possible to understand why each line of code exists by tracing it to other project assets.
- Ideal configuration management would ensure that humans and agents can trust any project asset they see.

On the other hand:

- In real projects, usually:
  - Assets aren't a complete source of truth.
  - The code is buggy and deviates from the specification.
  - Docs are incomplete and partially outdated.
  - Human colleagues forget details and hallucinate things, especially when they outsource their work to agents.
  - Agents mix assumptions and knowledge from the training data with the current project context and make wrong decisions.

Therefore:

- To keep making right decisions, software engineers should manage the project configuration:
  - Identify and maintain sources of truth
  - Keep own understanding of truth up-to-date
  - Align other assets with sources of truth
  - Communicate the truth to colleagues (humans and agents)

## The Software Engineering Toolkit (SET) course

- Developing a software system requires making decisions.
- Understanding the requirements, constraints, design, and implementation enables you to see tradeoffs of decisions.
- In the SET course, we'll use an existing software system to help you understand:
  - How this system works
  - Which decisions had to be made when building such a system, with their tradeoffs
  - How to operate and use this system
  - How to make it available to others
  - How to modify this system with a colleague
  - How to measure the quality of the system
  - How to manage the configuration of this system
  - Which tools can help with all of the above

## Decisions

- P - Problem, formulated as a question
- S - Solution
  - CS - Chosen solution
  - AS - Alternative solution
- W - win
- L - lose

Tradeoff is when you win on something and lose on something else

### App delivery

- P: How to let university students and instructors use the system?
  - CS: Deploy the app on a VM in the university network
    - W1: Anyone on the university network can access it
    - L1: Students and instructors outside of the university won't be able to access it without a university VPN
  - AS1: Deploy the app on a public VM with a public IP address
    - W1: Anyone on the Internet can access it, including students and staff outside the university
    - W2: You can have continuous deployment or delivery from a CI like GitHub Actions
    - L1: Anyone on the Internet can attack the system and try to cause DOS
  - AS2: Deploy the app on your laptop and use the university VM only to expose the app to users
    - W1: App performance may increase if your computer is more powerful than the VM (4GB, 2CPU)
    - L1: The availability may decrease because you turn off your computer sometimes
    - L2: Someone with access to your computer can steal sensitive data from the app
    - L3: We may not be able to check the setup on your laptop during the labs

Why CS:

- During the labs, we target only students and instructors inside the university
- We want to avoid AS1-L1.
- AS2-L3 won't let us check your work

### Development

P: Where to develop the system (change code, test changes, run and inspect the development version)?

- CS: On your laptop
  - W1: Can run the development version without affecting the production version
  - W2: Can use a more powerful machine (laptop) for testing
  - L1: Need to set up development environment on the laptop (Linux, development tooling)
- AS1: On the VM
  - W1: Can use the modified code to immediately deploy a new app version or restore a previous version
  - W2: Don't need to set up development environment on the laptop
  - L1: May not be able to run a development version in parallel with the production version without degrading the performance of the production version because the VM has limited RAM and CPU
  - L2: Can't retrieve the latest changes from the VM if it gets inaccessible

Why CS:

- AS1-L1 doesn't let us choose AS1 because we want the production version be highly available and performant.

### OS for the app development

- P: Which OS should the course recommend for the app development?
  - CS: Linux (in dual boot) or MacOS
    - W1: Course materials use shell commands and tools that work in these OS
    - W2: The production environment will mostly be reproducible locally
    - W3: Problems in the production environment will mostly be reproducible locally
    - L1: Most students use Windows so they'll have to install Linux
  - AS1: Windows
    - W1: Most students already use Windows so they won't need to install anything
    - L1: The course materials will have to be adapted for Windows, Powershell, etc.
  - AS2: Linux in WSL
    - W1: Windows users can continue using Windows and switch to Linux just for this course
    - L1: Linux in WSL is slower than native Linux
    - L2: Students get confused when they need to work with two file systems simultaneously, e.g. when creating and accessing SSH keys

Why CS:

- AS1-L1 is too tedious and makes materials less maintainable
- AS2-L2 consumes too much of student's time

### The app

- P: Which system to use in the course?
  - CS: [Lecture Polls](design/course-decisions/cdr/evaluate_lecture_polls.md) for the pilot
    - W1: Students can predict a tally in Python and trace a changed vote through HTTP and SQL.
    - L1: The application still needs implementation and a first-year trial.

### Labs

<!-- TODO students compose reports with screenshots -->

- P: Not all students have access to agents.
  How to make labs doable without relying on agents?
  - CS: Explain theory and make all exercises deterministic and doable by hand.
    - W1:

## Skills

Assumptions:

- Students use Ubuntu when they need to use Linux on their laptops
- Students use macOS if they have it
- Students use bash or zsh
- Codebase follows the clean architecture

Skills:

- Interfaces
  - Understands the difference between GUI (Graphical UI) and TUI (Text-based UI)
  - Can tell whether a program is GUI or TUI for each program mentioned in the course
- Shell
  - Understands what a command is
  - Understands what are command arguments
  - Understands what environment variables are
  - Understands how they affect commands
  - Understands how to check the current shell
- Filesystem
  - Understands the structure of filesystem paths
  - Understands what parent directory is
  - Understands where the file name is
  - Can use basic commands (ls, cd, mkdir, cat) to navigate and modify the filesystem
- Search
  - Can search files using rg
  - Can use regex to search files by name
  - Can search text in VS Code using regex
- Terminal
  - Understands what a terminal is
  - Can open a terminal
  - Can run shell commands in a terminal
- VS Code
  - Can install
  - Can edit files
  - Can change settings
  - Understands what extensions are
  - Can install/uninstall/update extensions
  - Understands the purpose of each extension
- Debugging in VS Code
  - Can set breakpoints
  - Can run the Python debugger
  - Can inspect the state at breakpoints
- Git
  - Can clone repositories to the local machine
  - Can make a new branch
  - Can rename a branch
  - Can commit changes locally
  - Can push changes
  - Can rebase
  - Can merge
- GitHub
  - Can fork repositories
  - Can add collaborators
  - Can configure issue templates
  - Can create issues from templates
  - Can configure PR template
  - Can make PRs
  - Can approve PRs
- VM
  - Can connect by SSH
  - Can run a command by SSH
  - Can discover the VM's IP address
- OS installation
  - Can install Linux using WSL
  - Can install Linux in dual boot
- Linux administration basics
  - Can create a user
  - Can disable login by password
  - Can set up login by SSH
  - Can update the system
  - Can install packages
  - Can remove packages
- Package managers
  - Can install Python dependencies using uv
  - Can install NodeJS dependencies using pnpm
  - Can install/remove/upgrade packages using Nix
- GitHub Actions
  - Can enable GH Actions in the repository
  - Can manually dispatch and set inputs
- Networking
  - Understands the difference between the local laptop and the VM
  - Can split a URL into main parts - the protocol name, the domain name or IP address, the path
  - Can ping localhost on the VM and on the laptop
  - Can run given curl commands
- Docker
  - Understands conceptually what a container is
  - Understands what a volume is
  - Can run and stop containers
  - Can list running containers
  - Can remove all containers, images, and volumes
  - Can find files used by Docker (docker-compose.yml)
  - Understands how URLs in a Docker network are composed
  - Can name services used in the project
- Database
  - Understands that Postgres has a client-server architecture
  - Can log in to pgAdmin
  - Can run predefined SQL queries
  - Can visualize the schema
- Environments
  - Understands the difference between the development, test, production environments
  - Understands how environments map to their laptop, CI, VM
- Browser dev tools
  - Can inspect an http request
  - Can search for an html element
  - Can search inside CSS files
  - Can inspect cookies
  - Can run JS scripts in the console
- Observability
  - Can log in to OpenObserve
  - Can create a dashboard using a provided config
  - Can trigger events in the system that display in the dashboard
  - Can view logs from a particular service
  - Can run queries on logs
  - Set up alerts
- Testing
  - Understands the purpose of testing
  - Understands the limitations of testing
  - Understands alternatives to testing
  - Understands the purpose of unit tests
  - Understands the purpose of API tests
  - Understands the purpose of load tests
  - Can discover tests of a given type in the project
  - Can trace a test to a requirement
  - Can use unkernel to log in to a site using different browsers
- Codebase
  - Can find the code having the given responsibilities:
    - repository
    - handlers
    - services
    - domain logic
- Data flow
  - Can trace a request from frontend through the system
