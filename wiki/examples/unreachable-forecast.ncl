let r = import "../registry.ncl" in
{
  title = "A forecast only the VM can reach",
  topics = [r.topics.networking, r.topics.integration],
  terms = [
    r.concepts.networking.loopback-address,
    r.concepts.networking.published-port,
    r.principles.networking.loopback-only-publication,
  ],
  body = m%"
    After a staging deployment, the weather station’s smoke test passes on the VM.
    A direct request to `http://192.0.2.8:9020/forecast` returns station W6 and the build ID recorded by CI.
    On the observatory laptop, the same URL gives a connection error.

    ## Find the first connection

    The VM used its assigned address, so a loopback-only publication cannot account for its success.
    The running container publishes port 9020 on that address.
    The smoke test still leaves the laptop’s route untested.

    On the laptop, the HTTP client’s connection trace shows a refusal at `127.0.0.1:8118`.
    That address belongs to the laptop’s own loopback interface.
    The client tried to contact a local proxy left in its settings after a debugging session.
    The proxy has stopped.

    ## Test the proxy setting

    If the stale setting is the only obstacle, a direct request from the laptop should work.
    On this isolated network, direct access is allowed.
    Keep the URL fixed and disable the proxy for one request.
    The trace now shows a connection to `192.0.2.8:9020`.
    The response contains W6 and the expected build ID.
    Repeating the request with the original settings reproduces the refusal on port 8118.

    Remove the obsolete proxy setting and repeat the ordinary laptop check.
    It now returns the same forecast and build ID.
    The deployment and published port stayed unchanged throughout the test.
  "%,
} | (import "../contracts.ncl").Example
