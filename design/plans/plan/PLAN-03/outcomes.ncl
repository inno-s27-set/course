let r = import "../../../registry.ncl" in
{
  service-baseline = {
    targets = [
      r.competencies.recover-service.indicators.capture-baseline.levels.basic,
    ],
    rationale = "The prepared probes show which vote and uptime must survive the restart. Students do not choose the probes.",
    level = "Apply",
    requires = [],
    action = "Establish a healthy service baseline.",
    criterion = "Identify both services and verify the seeded choice and database uptime.",
    limit = "Use the prepared project and probes.",
  },
  restart-service = {
    items = [r.competencies.recover-service.id],
    targets = [
      r.competencies.recover-service.indicators.isolate-restart.levels.basic,
      r.competencies.recover-service.indicators.verify-recovery.levels.basic,
    ],
    rationale = "The prepared fault and probes guide a single-service restart and replay against the baseline. Selecting checks for a different fault remains untested.",
    level = "Apply",
    requires = [],
    action = "Identify and restart only the hung service, then retry the save.",
    criterion = "Show a successful request, uninterrupted database uptime and the original vote.",
    limit = "Use the prepared fault and probes.",
  },
  diagnose-storage = {
    targets = [
      r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic,
      r.competencies.diagnose-discrepancy.indicators.explain-mechanism.levels.basic,
    ],
    rationale = "The supplied lookup tracks one vote. Students use the marked storage paths to explain why replacement loses it while restart preserves it.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.container-writable-layer.id, r.concepts.named-volume.id, r.principles.restart-preserves-writable-layer.id, r.principles.replacement-reuses-mounted-data.id],
    action = "Compare database restart and replacement and explain the loss.",
    criterion = "Use container IDs and mount paths to explain why the vote disappeared.",
    limit = "Use the supplied commands. No repair or volume recovery.",
  },
  repair-mount = {
    targets = [
      r.competencies.inspect-stored-state.indicators.compare-rows.levels.basic,
      r.competencies.diagnose-discrepancy.indicators.explain-mechanism.levels.basic,
    ],
    rationale = "The supplied lookup and patch let students compare the same vote across replacements and explain retention from the volume source. They do not design the repair.",
    level = "Analyze",
    requires = [],
    items = [r.concepts.container-writable-layer.id, r.concepts.named-volume.id, r.principles.restart-preserves-writable-layer.id, r.principles.replacement-reuses-mounted-data.id],
    action = "Correct the mount and test which volume retains a fresh vote.",
    criterion = "Verify the vote across replacement and explain the effect of changing the volume source.",
    limit = "Apply the supplied patch. No volume recovery or Compose authoring.",
  },
} | (import "../../../contracts.ncl").outcome-definitions
