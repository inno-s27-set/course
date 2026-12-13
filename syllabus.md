# Syllabus

## Software engineering is making tradeoffs

- Projects exist to achieve goals of particular stakeholders in a finite amount of time.
- Stakeholders are all people affected by a project (project goal setters, sponsors, managers, developers, users, etc.).
- Software engineering exists to achieve project goals and address needs of stakeholders by creating software systems.
- Software engineers first learn about project goals, requirements (what can be negotiated), and constraints (what can't be negotiated).
- They check that requirements and constraints are formulated correctly (verification) and represent what stakeholders want (validation).
- Based on prioritized requirements and constraints, they formulate problems, decompose problems into sub-problems, and solve them.
- Not all problems are solvable under given requirements and constraints.
- Every solution requires making decisions and following them later.
- Most of the decisions (and hence solutions) in software engineering have tradeoffs.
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
  - How the configuration is managed for this system

