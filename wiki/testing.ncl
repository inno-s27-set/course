let r = import "registry.ncl" in
{
  id = "TOPIC:testing",

  concepts = {
    test_oracle = {
      id = "CONCEPT@TOPIC:testing//test_oracle",
      key = "test_oracle",
      kind = "concept",
      course_term = true,
      title = "Test oracle",
      definition = m%"
        A test oracle is the rule used to decide whether an observed result is acceptable.
        The same input can expose different defects depending on what the check compares.
      "%,
      examples = [
        {
          body = m%"
        A basket should contain two apples and one pear.
        A test that checks only the total of three items also accepts three pears.
        Checking each quantity catches the error.
      "%
        }
      ],
    },
    equivalence_partitioning = {
      id = "CONCEPT@TOPIC:testing//equivalence_partitioning",
      key = "equivalence_partitioning",
      kind = "concept",
      title = "Equivalence partitioning",
      definition = m%"
        Group inputs that the specification treats alike, then pick a representative from each group.
        For a locker accepting whole parcel weights from 1 through 20 kg, try a weight below the range, one inside and one above.
        A single ordinary parcel exercises only acceptance.
        Check the refusal reason too, so an unrelated error cannot pass as the expected rejection.
      "%,
    },
    boundary_value_analysis = {
      id = "CONCEPT@TOPIC:testing//boundary_value_analysis",
      key = "boundary_value_analysis",
      kind = "concept",
      title = "Boundary value analysis",
      definition = m%"
        Test the values at a transition and their nearest neighbors.
        For the locker, try 0, 1, 2, 19, 20 and 21 kg.
        A comparison using less than instead of less than or equal can reject 20 while accepting 19.
        These cases come from the specification (black-box testing).
        Reading a candidate’s branches to find another [distinguishing case](repairs.md) adds white-box testing.
      "%,
    },
    measurement_boundary = {
      id = "CONCEPT@TOPIC:testing//measurement_boundary",
      key = "measurement_boundary",
      kind = "concept",
      course_term = true,
      title = "Measurement boundary",
      definition = m%"
        A measurement boundary specifies where observation begins and ends.
        The same request has different elapsed times at the client and inside the handler.
      "%,
      examples = [
        {
          body = m%"
        A handler takes 40 ms to prepare a download.
        The client measures 200 ms from sending the request to receiving the last byte.
        The client’s timer includes time spent transferring the file.
      "%
        }
      ],
    },
  },

  tools = {
    pytest = {
      id = "TOOL@TOPIC:testing//pytest",
      key = "pytest",
      kind = "tool",
      course_term = true,
      title = "pytest",
      definition = m%"
        pytest is a Python testing framework.
        It discovers and runs tests, provides reusable test data through fixtures and reports how assertions failed.
      "%,
    },
    playwright = {
      id = "TOOL@TOPIC:testing//playwright",
      key = "playwright",
      kind = "tool",
      course_term = true,
      title = "Playwright",
      definition = m%"
        Playwright is a browser automation library for testing web applications.
        It controls browser interactions and can record a trace of page state and network activity.
      "%,
    },
  },

  article = {
    title = "Checking results and measuring time",
    sections = [
      concepts.test_oracle,
      concepts.equivalence_partitioning,
      concepts.boundary_value_analysis,
      concepts.measurement_boundary,
      {
        title = "Choose a check for the claim",
        introduction = m%"
          A unit test isolates a rule.
          An integration test exercises collaborating parts, such as a query and a real database.
          An API test checks the interface a caller uses.
          An end-to-end test follows a complete journey through the interface a person sees.
        "%,
        examples = [
          {
            body = m%"
          An API test reads a seeded database and compares the returned prices with a known list.
          It checks integration and can guard against a past rounding error as a regression test.
          The browser could still display the wrong field.
        "%
          }
        ],
        body = m%"
          A smoke test checks basic operation after deployment.
          A load test checks a [specified workload](quality.md).
          A stress test pushes beyond normal demand to observe failure and recovery.
          Repeat a browser journey across engines to check compatibility.

          Locate the named check and verify its revision and inputs.
          Predict the expected observation, run the check and record the actual value.
          Separate a failed assertion from a setup error or a skip.
          Compare proposed repairs from the same clean fixture.
          Include a case where their predictions differ and a control where both should preserve existing behavior.
          Inspect the [workflow](integration.md) to see which checks actually ran.
        "%,
      },
      {
        title = "Read static and dynamic evidence",
        introduction = m%"
          Static checks inspect an artifact without running the program under test.
          A formatter checks layout.
          A linter can flag an unused variable that hints at a missing operation or harmless leftover code.
          A type checker might catch a missing value where an integer is required.
          A wrong integer can still have the right type.
        "%,
        examples = [
          {
            body = m%"
          A parcel qualifies for free shipping only when it is local and light.
          Code that checks only weight can take both branches with a light local parcel and a heavy local parcel.
          A light international parcel exposes the missing condition.
        "%
          }
        ],
        body = m%"
          Dynamic analysis observes runs.
          Inspect a value at a [breakpoint](backend.md) or measure coverage.
          Line coverage counts executable lines visited.
          Branch coverage counts possible branch outcomes taken.
          Inspect both counts separately.
          A condition absent from the code adds no branch for the tool to count.
          Even a visited line can return the wrong value if the test never checks it.

          Formal verification proves a stated property under assumptions.
          A shipping rule that never grants free shipping satisfies “international parcels never ship free.”
          Granting the benefit to every eligible local parcel needs a separate property.
        "%,
      },
      tools.pytest,
      tools.playwright,
    ],
  },
}
