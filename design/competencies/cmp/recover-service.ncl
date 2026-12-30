let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "recover-service",
  title = "Recover one service without losing state",
  status = "proposed",
  description = "Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.",
  rationale = m%"
    A demo can come back online after a full reset while the customer’s original data has disappeared.
    See the [containers example](../../plans/plan/PLAN-03/activities.md#activity-schedule).
  "%,
  indicators-order = ["capture-baseline", "isolate-restart", "verify-recovery", "change-container", "inspect-mount", "compare-instances", "map-write", "retry-save"],
  indicators = {
    retry-save = {
      action = "Verify a retried save by key",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Repeat the supplied save and read back the changed and control records.",
          evidence = "Show the retry result and both keys with their resulting values.",
        },
        intermediate = {
          tools = [],
          performance = "Choose distinguishing readbacks after retrying a different timed-out save.",
          evidence = "Justify the changed key and control with their values before and after retry.",
        },
        advanced = {
          tools = [],
          performance = "Investigate ambiguous retry results with concurrent updates.",
          evidence = "Align attempt IDs and readbacks and state which write cannot be attributed to one attempt.",
        },
      },
    },
    map-write = {
      action = "Determine which storage receives a write from recorded paths",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Match a supplied write directory to the recorded mount destinations.",
          evidence = "Name the covering source or identify a write to the container layer when no mount covers the path.",
        },
        intermediate = {
          tools = [],
          performance = "Compare write paths across replacements that use different sources at one destination.",
          evidence = "Trace each write to its source and explain which earlier data would be hidden.",
        },
        advanced = {
          tools = [],
          performance = "Resolve overlapping mount destinations in an incomplete storage history.",
          evidence = "Map writes to the most specific covering paths and identify which source identities still need verification.",
        },
      },
    },
    compare-instances = {
      action = "Distinguish restart from replacement in recorded service data",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Compare the marked container IDs and start times across two observations.",
          evidence = "Identify an unchanged instance, a later start on the same ID or a replacement ID for each service.",
        },
        intermediate = {
          tools = [],
          performance = "Select records that show which service changed during a new intervention.",
          evidence = "Align before and after IDs and start times with the intervention and account for the other service.",
        },
        advanced = {
          tools = [],
          performance = "Reconstruct a sequence of changes from incomplete instance records.",
          evidence = "Show ordered ID transitions and time bounds, identifying possible intervening restarts the samples cannot exclude.",
        },
      },
    },
    capture-baseline = {
      action = "Establish a recovery baseline",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use the supplied probes to explain what must be preserved before intervention.",
          evidence = "The symptom, service status, database uptime and a saved vote’s identity and value.",
        },
        intermediate = {
          tools = [],
          performance = "For a different failure, choose a distinctive vote and justify the baseline observations needed to detect disruption.",
          evidence = "Pre-recovery request result, service status, uptime and a uniquely identified vote with its value.",
        },
        advanced = {
          tools = [],
          performance = "When status probes disagree, align observations in time and explain which continuity claims the baseline can support.",
          evidence = "Timed symptoms, status readings, database uptime, a vote reference and any baseline gaps.",
        },
      },
    },
    isolate-restart = {
      action = "Limit recovery to the affected service",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Use a marked service map to explain and perform the supplied single-service restart.",
          evidence = "The chosen service, restart operation and unaffected dependency.",
        },
        intermediate = {
          tools = [],
          performance = "For a changed symptom, use status evidence to select and restart only the affected service and justify the scope.",
          evidence = "Probe results, the targeted operation and a reason to leave the database running.",
        },
        advanced = {
          tools = [],
          performance = "When multiple services appear unhealthy, separate dependent symptoms and explain when to defer a restart.",
          evidence = "A bounded intervention or deferral supported by dependency evidence and unresolved risks.",
        },
      },
    },
    verify-recovery = {
      action = "Verify recovery and state continuity",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [],
          performance = "Follow the replay checklist and explain how each observation compares with the baseline.",
          evidence = "Request result, database uptime comparison and the same vote by identity and value.",
        },
        intermediate = {
          tools = [],
          performance = "After a different restart, choose and justify checks for restored behavior, uninterrupted database service and retained data.",
          evidence = "A successful or failed replay, elapsed time versus uptime and a matched vote lookup.",
        },
        advanced = {
          tools = [],
          performance = "When the request succeeds despite a reset uptime, reconcile the checks and explain what survived and what cannot be claimed.",
          evidence = "Separate verdicts for availability, database continuity and vote preservation with evidence for each.",
        },
      },
    },
    change-container = {
      action = "Control a single service with Docker Compose",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Run the supplied Docker Compose restart or stop and start sequence for one service.",
          evidence = "Show the targeted command and the service status or readiness result.",
        },
        intermediate = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Choose and execute a Docker Compose restart or recreation for a changed setting.",
          evidence = "Show the selected command and verify the effective setting in the running service.",
        },
        advanced = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Adapt Docker Compose recreation to avoid restarting dependencies.",
          evidence = "Show the dependency selection, revised command and resulting service events.",
        },
      },
    },
    inspect-mount = {
      action = "Collect live Docker mount readings",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Run the supplied inspection helper and locate the live database container and its Docker mount fields.",
          evidence = "Show the current container ID and the source and destination of each reported mount.",
        },
        intermediate = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Select the current Docker container after a replacement and extract its mounts with docker inspect.",
          evidence = "Show the resolved instance, inspection command and mount entries for that instance.",
        },
        advanced = {
          tools = [topics."containers/storage".tools.docker],
          performance = "Investigate inconsistent live Docker inspections during repeated replacements.",
          evidence = "Capture timestamped inspections tied to distinct IDs and rule out stale readings by resolving the active ID again.",
        },
      },
    },
  },
} | (import "../competency.ncl")
