# Browser investigation

## Members

- [OP-006 · Check a page after a browser action](../operations/op/OP-006.md)

## Worked example

In [EX-007](../exercises/ex/EX-007.md), predict what Ana should see after the owner closes poll 17.
Ana and Ben are the only voters. Both chose A, then Ana switched to B while voting was open.
With no further changes, expect A = 1 and B = 1.

Use the Network panel and separate teacher and student sessions. These example response fields are proposed.
Keep the same build and poll throughout.

1. In Ana’s session, capture the vote request for poll 17 with choice B and a response acknowledging B. A successful status alone leaves the choice unknown.
2. Have the owner close voting. Refresh Ana’s results page and isolate the fresh results response for poll 17. Check that the browser fetched it and no later update replaced it.
3. Suppose the response contains A = 1, B = 1 but the settled page shows A = 2, B = 0. The first observed disagreement is between received data and display. Record the response and screen together. Receiving the response does not prove that the page used it. These observations leave the faulty expression and stored choices unknown.

What if the fresh response itself says A = 2, B = 0 and the page agrees?
The discrepancy is already present in the response. Check [stored choices](database.md#worked-example) and the counting path before blaming rendering.

[Week 7](../weeks/WEEK-07/README.md#teaching-links) already guides page checks, including the sampled repeat demonstration.
That walkthrough uses submissions. It does not assess this proposed comparison of vote and results responses.

## Earlier teaching material

[Check a page after a browser action](../operations/op/OP-006.md).

Use the browser to establish what the user saw, what the page requested and what it received.
Leave JavaScript breakpoints, tracing framework state and locating frontend components outside the assessed scope.
A student can identify a likely client-side problem without locating the faulty expression.

## Proposed practice and assessment

| Outcome | Bloom level | Lab practice and check |
| --- | --- | --- |
| Explain the roles of HTML, CSS and JavaScript | Understand | Match page structure, styling and a dynamic update to the relevant responsibility. |
| Inspect the DOM and temporarily change a CSS rule | Apply | Reveal a hidden status label using developer tools and show what happens after reload. |
| Interpret console errors and run supplied snippets | Apply | Inspect a failing interaction and use a supplied expression to read the displayed value. Show the result. |
| Analyze HTTP traffic | Analyze | Match an action to its request, headers, payload and response. In a quiz, distinguish a wrong request from a wrong response using the supplied API contract. |
| Inspect cookies and local storage | Apply | Locate a supplied non-sensitive preference and check whether it persists after reload. Use synthetic examples for authentication cookies. |
| Investigate stale content | Analyze | Compare the same action with browser caching enabled and disabled. Use the Network panel to check whether the browser reused a response. Explain what remains unverified. |

## Browser automation in the existing end-to-end exercise

Introduce Playwright and Selenium WebDriver as examples of tools that automate browser interactions.
Use a supplied test for the submission count.
Compare the repeatability of the automated journey with the flexibility of an exploratory inspection.
Students do not need to write browser tests or learn two tools.

Proposed demonstration if using Playwright — open a recorded trace at a failed count assertion.
Match the DOM snapshot and the corresponding API response for the same exercise.
If the response contains two and the page shows three, investigate whether the page used that response before blaming a backend calculation.
A quiz can supply a snapshot and response and ask which conclusions follow.
Keep cross-browser execution illustrative.

Instructor references include the [Playwright trace viewer](https://playwright.dev/docs/trace-viewer-intro) and [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/).
