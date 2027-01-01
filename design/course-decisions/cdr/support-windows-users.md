<!--
This file is generated. Do not edit it directly.
Edit design/course-decisions/cdr/support-windows-users.ncl or its imports instead.
Regenerate with render_decision_records.py.
-->

# CDR:support-windows-users · Recommend native Linux and allow WSL on Windows laptops

The [lab instructions](../../../students/setup.md#before-class) target Linux and macOS.
For students starting on Windows, recommend dual boot with native Linux and allow Windows Subsystem for Linux (WSL).

## Why offer both routes?

WSL lets students use the Linux tools without repartitioning their disk for dual boot.
[Earlier reports of slow programs](../../pain-points/pp/wsl-performance.md) justify offering a native route, but do not establish WSL as the cause or show how often students lost practice time.

## Revisit when

On [student laptops](../../constraints/con/personal-laptops.md), time first and repeated runs of the same lab under Linux, macOS and WSL.
Use the [documented checkout location](../../delivery/lab-lifecycle.md#environment-responsibilities) on WSL.
If failures or delays [cut into investigation time](../../risks/risk/laptop-differences.md), review the affected setup and the recommendation.
