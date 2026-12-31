---
id: doc-30
title: Preserve Nickel records through validation and project references for export
created_date: '2026-12-31T14:17:08Z'
labels:
  - nickel
---
## Authoring rule

When a Nickel field expresses a relationship to a catalogued entity, pass the canonical registry record. Keep it available through validation so a consumer can read its kind, title or other metadata. Use IDs for identity comparisons, indexes, stable paths, joins and serialized graph edges. A local key still selects a child within its parent.

This is the migration target. Until each contract changes, follow the examples in design/helpers/README.md, design/model.md and wiki/CONTRIBUTING.md. Existing IDs and the ownership of definitions stay unchanged.

## Where information is lost

In design/catalog-contracts.ncl, Reference accepts a record and returns its ID. In design/competencies/competency.ncl, CourseTool checks the kind, runs that conversion and then searches the wiki by ID to check course membership. Keep the record so validation can inspect its metadata. Verify canonical membership independently so a forged flag or a plausible ID cannot grant membership. Check uniqueness by ID to avoid comparing entire records.

> **Example.**
> Author a quiz question with `competency = r.competencies.prepare-change` once the quiz contract supports records. A consumer that only needs identity receives `"CMP:prepare-change"`. A renderer that needs a label can receive the ID and title together.

Lecture teaching maps use IDs as field names. A record cannot be a field name. Author an explicit relationship such as `{ item = r.concepts.composite-key, role = "guided" }` and derive the existing ID-keyed map for consumers. Reject conflicting or repeated targets before building the map. Preserve explicit unresolved prerequisites as a separate case.

## Export boundaries

Choose the smallest representation each consumer uses before Nickel recursively exports JSON. Keep the shared registry independent of generated indexes needed later in the build. Project known relationship fields explicitly. A generic walk that replaces every record with an ID would also erase entities being defined.

- Plans, labs, coverage checks and explorer graphs can keep their existing ID-based interfaces. Resolving a graph edge against an index is intentional.
- Wiki links need the title, page and anchor. Combine the record with catalogue page information and stop at the link target. The architecture and infrastructure definitions of server link to each other. Expanding both records recursively would never finish.
- Keep student and instructor exports separate. Select public fields explicitly so a richer internal record cannot expose private material.

## How to verify the migration

Compare representative evaluated exports and generated pages before and after each change. Exercise invalid kinds, unknown identities, duplicates, unresolved prerequisites and reciprocal links. Check registry regeneration from a stale index, lecture and lab coverage, quiz alignment and both explorer datasets where affected. Update the corresponding authoring examples as each contract changes.
