<!--
This file is generated. Do not edit it directly.
Edit wiki/browser.ncl or its imports instead.
Regenerate with build.py.
-->

# Inspecting a web page

## Check what the browser displays

HTML supplies the initial structure.
JavaScript can change the live document tree (DOM) and CSS controls presentation.
Inspect the element in developer tools.
Compare its text, computed style and visible appearance.
In the console, look for errors from the same action and check the source location.

> **Example.**
> A status message exists in the DOM.
> Disable its `display: none` rule and it appears.
> Reload to discard the temporary edit.
> The experiment explains the invisibility but leaves the reason for applying the rule open.

On a page with a status element, `document.querySelector('#status')?.textContent` reads its current text.
An undefined result can mean the element has yet to be added.

## Match an action to an exchange

Open the Network panel before repeating one action.
Keep accounts in separate browser profiles.
Check the method, URL, request headers and payload against the API contract.
Inspect the response status, headers and body for that same request.
A successful write acknowledgement can still leave the [committed state](database.md) uncertain.

Compare a fresh read with the settled page.
Check for later requests and updates.
If the response is already wrong, follow the [server calculation](backend.md).
If the body is correct, check whether the page actually used it.

> **Example.**
> A search for roses returns three matches.
> The page shows twelve tulips.
> The earlier tulip request finished last.
> Repeat both searches in the same order with a test server that delays the rose response until the tulip response arrives.
> If the page now shows roses, check whether the last response overwrites the latest search.

A recorded Playwright trace lets you compare a DOM snapshot with network traffic from a repeatable journey.
Browser automation tools such as Playwright and Selenium WebDriver repeat specified actions.
Manual inspection lets you follow a new clue immediately.

## Investigate stale content

Inspect cookies and local storage for the relevant origin using a disposable account.
Compare non-sensitive preferences before and after reload.
Keep session values out of screenshots and logs.
Repeat with the browser cache disabled and check the transfer source and response headers.

> **Example.**
> A saved unit preference survives reload.
> The Network panel shows a fresh response in the old unit because the request still asks for it.
> Disabling the HTTP cache leaves the saved preference intact.

A fresh transfer can still carry stale data from a proxy or the application.
Compare the returned record version with the source.

## Browser

A web browser retrieves resources over HTTP, renders pages and runs JavaScript.
It also manages session data such as cookies.

<a id="browser_devtools"></a>

## Browser DevTools

Browser DevTools are built-in panels for inspecting a page’s live structure, styles, JavaScript execution, storage and network traffic.

## Worked examples

- [A greenhouse at 20 °F](examples/wrong_temperature.md)

[All concepts](README.md#concepts)
