let topics = (import "../../../wiki/registry.ncl").topics in
{
  key = "recover-service",
  title = "Recover one service without losing state",
  status = "proposed",
  description = "Given a transient failure on a disposable instance, the student can restore the affected service while preserving an unaffected dependency and its data.",
  rationale = m%"
    A demo can come back online after a full reset while the customer’s original data has disappeared.
    See the [containers example](../../plans/plan/PLAN-03/README.md#activity-schedule).
  "%,
  indicators-order = ["capture-baseline", "isolate-restart", "verify-recovery", "change-container", "inspect-mount"],
  indicators = {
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
      action = "Restart or recreate the selected container and verify its lifecycle",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Run the supplied Docker Compose operation for one service and explain whether it restarted or replaced the container.",
          evidence = "Show the command and compare both services’ IDs and start times before and after. Distinguish a new start time on the same ID from a new ID.",
        },
        intermediate = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Choose and run a Docker Compose restart or recreation for a changed setting.",
          evidence = "Justify it with the effective setting, identity transition and unaffected service’s start time.",
        },
        advanced = {
          tools = [topics."containers/storage".tools.docker-compose],
          performance = "Adapt the Docker Compose command to limit unexpected dependency restarts and verify its effect.",
          evidence = "Show the revised command. Reconstruct affected instances from timestamps, events and IDs and identify gaps in continuity evidence.",
        },
      },
    },
    inspect-mount = {
      action = "Identify the live storage backing a service’s write path",
      expectations = { entry = "pending", minimum = "pending", target = "pending" },
      levels = {
        basic = {
          tools = [topics."containers/storage".tools.docker-compose, topics."containers/storage".tools.docker],
          performance = "Run the supplied inspection, match the service in docker compose ps to the live docker inspect readings and explain whether its mount covers the write path.",
          evidence = "Show the service-to-ID lookup and the live mount source and destination alongside the write directory.",
        },
        intermediate = {
          tools = [topics."containers/storage".tools.docker-compose, topics."containers/storage".tools.docker],
          performance = "After a source change, resolve the current container in Docker Compose and use docker inspect to identify which mount receives writes.",
          evidence = "Justify the active store with resolved paths, the live source and a keyed readback.",
        },
        advanced = {
          tools = [topics."containers/storage".tools.docker-compose, topics."containers/storage".tools.docker],
          performance = "Reconcile the effective Docker Compose configuration with docker inspect readings across replacements.",
          evidence = "Align source history with instance IDs and readbacks and explain which missing data may still exist elsewhere.",
        },
      },
    },
  },
} | (import "../competency.ncl")
