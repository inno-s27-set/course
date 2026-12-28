{
  lab-01 = m%"
    Record setup and recovery time separately per machine.
    Check the platform guide, download delays and concurrent support demand before release.
    These allocations remain estimates.
  "%,
  lab-02 = m%"
    Rehearse with two accounts and a teaching VM before release.
    Check branch rules, runner delays, SSH access, proxy routing and reset time.
    Platform support and timings remain unverified.
  "%,
  lab-03 = m%"
    Model [forced termination](https://docs.docker.com/reference/cli/docker/compose/kill/) only as an emergency fallback.
    The default signal leaves no opportunity for application cleanup.
  "%,
  lab-04 = fun EX-02 =>
    m%"
    Send one direct HTTP request at a time.
    %{EX-02.capabilities.requests} %{EX-02.capabilities.events}
  "%,
  lab-07 = m%"
    Exercise budgets are estimates.
    TASK-116 must time setup, resets, waiting and help.
    Serve due and overdue checks before early requests.
  "%,
}
