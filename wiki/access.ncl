let r = import "registry.ncl" in
{
  id = "TOPIC:access",

  concepts = {
    authorization = {
      id = "CONCEPT@TOPIC:access//authorization",
      key = "authorization",
      kind = "concept",
      course_term = true,
      title = "Authorization",
      definition = m%"
        Authorization determines whether an actor may perform an action on a particular resource.
        Authentication establishes identity.
      "%,
      examples = [
        {
          body = m%"
          Two users sign in and open a shared document.
          The owner can delete it.
          The reader can view it but receives an error when trying to delete it.
        "%
        },
        {
          context = "Lecture Polls",
          body = m%"
          Suppose only a poll’s owner may close it.
          Two teachers have valid sessions and the same role.
          Ownership distinguishes which teacher can close this particular poll.
        "%
        },
      ],
    },
  },

  article = {
    title = "Who can change a resource?",
    sections = [
      concepts.authorization,
      {
        title = "Trace the session",
        introduction = m%"
          A browser can send a cookie with successive requests.
          With an opaque session ID, the server looks up the session and checks whether it is still valid.
          A cookie can also carry a signed token such as a JWT.
          The cookie transports the value.
          The token represents claims that services can validate locally.
        "%,
        examples = [
          {
            body = m%"
          An editor loses editing rights.
          Invalidating a central session can take effect on the next lookup.
          A service relying only on a previously issued token may still accept the old role until expiry.
        "%
          }
        ],
        body = m%"
          Read the API contract.
          A 401 response usually points to missing or invalid credentials.
          A 403 can indicate that the server recognized the account and refused the action.
          A session that expired before the request leaves the ownership check unresolved.
        "%,
      },
      {
        title = "Check what changed",
        body = m%"
          Use disposable accounts in separate browser profiles on an authorized practice instance.
          Confirm each active identity and record the starting state and owner of a test resource.
          Predict the permitted and denied cases.
          Keep the action and resource fixed as you change accounts.
          Reset the fixture between cases if needed.

          Compare the request method, target, status and relevant response fields without sharing credentials.
          A hidden button tells you little about server enforcement.
          After each request, read the resource afresh using an account that can see it.
          A denial followed by a changed record warrants investigation.
          Check for concurrent writes and correlate [request events](observability.md) before assigning a cause.
        "%,
      },
      {
        title = "Protect the credentials",
        introduction = m%"
          Use dummy values in a committed configuration example.
          Limit who can read the local `.env` file.
          A Git ignore rule does nothing to restrict access to the file on a machine.
          Omit cookie values and secrets from screenshots, commits and logs.
        "%,
        examples = [
          {
            body = m%"
          A shared screenshot contains a live session cookie.
          Removing the image leaves any downloaded copies intact.
          Invalidate the session.
          If a password was exposed, replace it and review where it was used.
        "%
          }
        ],
        body = m%"
          A private network alone cannot keep plain HTTP traffic confidential.
          Use synthetic data and unique, disposable credentials on an HTTP sandbox.
          A Secure cookie will be withheld on an HTTP connection to a remote VM.
          For HTTPS, the certificate must cover the address in use and the client must trust its issuer.
          Configuring an HTTP port on a reverse proxy alone provides neither guarantee.
          Keep persistent TLS keys outside disposable storage and avoid giving a temporary VM authority to issue certificates trusted across your machine.
        "%,
      },
    ],
  },
}
