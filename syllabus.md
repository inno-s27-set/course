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
- The proposed process can be applied whenever the risk of not achieving the desired quality is acceptable.

## Quality, system understanding, and agentic development

On the one hand:

- The better software engineers understand the system they build and the better they communicate with colleagues (humans and agents), the better they can steer the system development towards desired quality.
- The better engineers understand the system code and the desired system design, the better they can assess whether the code aligns with the desired design.
- The better engineers understand the process of building the software system, the better process improvements they can suggest.

On the other hand:

- The more engineers outsource system understanding to agents, the worse they can independently of agents control how the system evolves, what final quality it has, and how the code aligns with the desired design.
