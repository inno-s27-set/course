{
  key = "access",
  status = "draft",
  title = "A teacher cannot close their own poll",
  notes = "../topics/browser",
  swp = "Customer access",
  requires = ["staging"],
  level = "Analyze",
  check = "Use the API contract and a changed request to distinguish a missing session from an authenticated user lacking permission.",
  limit = "Inspect the browser and API with disposable accounts. Defer frontend development and implementing authentication.",
  lecture = {
    minutes = 90,
    focus = "Demonstrate a breakpoint, caller inspection and resume in the session lookup. Server sessions allow central revocation but require a lookup. Compare a self-contained signed token before expiry.",
  },
  software_requirements = [
    "Expose session lookup and the ownership check in a local debugger. Supply owner and non-owner sessions, request IDs, matching events and a resettable open poll. Keep account provisioning outside the investigation.",
  ],
  lab = {
    minutes = 180,
    routine = true,
    tasks = [
      [30, "First practise stepping through the local session check using the guided example before any visit. Is the teacher signed in? Inspect the page, request, session presence and status and match the response ID to an OpenObserve event to check the session"],
      [70, "Why is the owner denied access? Reproduce via the API and inspect the ownership comparison. Apply the supplied fix, then choose a breakpoint in the ownership check. Replay as a different teacher locally, show the caller and both IDs, resume and verify denial leaves voting open. Verify the owner can close it and run the authorization tests"],
    ],
  },
}
