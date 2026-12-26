# Browser investigation

Student reading and examples in [Inspecting a web page](../../wiki/browser.md).
Worked investigation in [A greenhouse at 20 °F](../../wiki/examples/wrong_temperature.md).

## Worked example

In [the browser comparison](#proposal--compare-the-vote-exchange-with-the-results-page), predict what Ana should see after the owner closes poll 17.
Ana and Ben are the only voters.
Both chose A, then Ana switched to B while voting was open.
With no further changes, expect A = 1 and B = 1.

Use the Network panel and separate teacher and student sessions.
These example response fields are proposed.
Keep the same build and poll throughout.

1. In Ana’s session, capture the vote request for poll 17 with choice B and a response acknowledging B.
   A successful status alone leaves the choice unknown.
2. Have the owner close voting.
   Refresh Ana’s results page and isolate the fresh results response for poll 17.
   Check that the browser fetched it and no later update replaced it.
3. Suppose the response contains A = 1, B = 1 but the settled page shows A = 2, B = 0.
   The first observed disagreement is between received data and display.
   Record the response and screen together.
   Receiving the response does not prove that the page used it.
   These observations leave the faulty expression and stored choices unknown.

What if the fresh response itself says A = 2, B = 0 and the page agrees?
The discrepancy is already present in the response.
Check [stored choices](database.md#worked-example) and the counting path before blaming rendering.

[Week 7](plan/PLAN-07/README.md#teaching-links) already guides page checks, including the sampled repeat demonstration.
The walkthrough also compares the stored choices with the result returned after closing.

## Teaching notes

Use the browser to establish what the user saw, what the page requested and what it received.
Leave JavaScript breakpoints, tracing framework state and locating frontend components outside the assessed scope.
A student can identify a likely client-side problem without locating the faulty expression.

## Proposed practice and assessment

| Outcome                                            | Bloom level | Lab practice and check                                                                                                                                                    |
| -------------------------------------------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Explain the roles of HTML, CSS and JavaScript      | Understand  | Match page structure, styling and a dynamic update to the relevant responsibility.                                                                                        |
| Inspect the DOM and temporarily change a CSS rule  | Apply       | Reveal a hidden status label using developer tools and show what happens after reload.                                                                                    |
| Interpret console errors and run supplied snippets | Apply       | Inspect a failing interaction and use a supplied expression to read the displayed value. Show the result.                                                                 |
| Analyze HTTP traffic                               | Analyze     | Match an action to its request, headers, payload and response. In a quiz, distinguish a wrong request from a wrong response using the supplied API contract.              |
| Inspect cookies and local storage                  | Apply       | Locate a supplied non-sensitive preference and check whether it persists after reload. Use synthetic examples for authentication cookies.                                 |
| Investigate stale content                          | Analyze     | Compare the same action with browser caching enabled and disabled. Use the Network panel to check whether the browser reused a response. Explain what remains unverified. |

## Browser automation in the existing end-to-end exercise

Introduce Playwright and Selenium WebDriver as examples of tools that automate browser interactions.
Use a supplied test for the final poll tally.
Compare the repeatability of the automated journey with the flexibility of an exploratory inspection.
Students do not need to write browser tests or learn two tools.

Proposed demonstration if using Playwright — open a recorded trace at a failed count assertion.
Match the DOM snapshot and the corresponding API response for the same poll.
If the response contains 1/1 and the page shows 2/0, investigate whether the page used that response before blaming a backend calculation.
A quiz can supply a snapshot and response and ask which conclusions follow.
Keep cross-browser execution illustrative.

Instructor references include the [Playwright trace viewer](https://playwright.dev/docs/trace-viewer-intro) and [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/).

## Proposal — Compare the vote exchange with the results page

The browser comparison is part of the scheduled trace.
Count its minutes only once.

Unscheduled.
[ACT@LAB-07//EX-02//page](plan/PLAN-07/README.md#instructor-guide) now covers this comparison in Lab 07.
The original proposal follows.
Record Ana’s change while voting is open and compare the fresh results response with the page after closure.
Identify the first observed discrepancy.

### Practise

Check the page and match each exchange to its session, action and poll.

### Required capabilities

Supply separate seeded voter and owner sessions and the response contract.
Capture the change acknowledgement, close as owner and reload as voter.
Match the fresh tally payload and settled page to the same poll.
Check the [pilot assessment](../delivery/full-pilot.md) and rehearse on the [student setup](../delivery/full-pilot.md#browser-investigation) before scheduling.

### Constraints

Use the [investigation budget](../constraints/con/investigation_time.md) to limit the case to one poll.
