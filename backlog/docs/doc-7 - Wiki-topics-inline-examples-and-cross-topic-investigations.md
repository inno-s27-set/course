---
id: doc-7
title: Wiki topics, inline examples and cross-topic investigations
created_date: '2026-12-24T16:33:12Z'
labels:
  - wiki
---
## What students should be able to find

Students can start from a subject, look up a term or follow a complete investigation across subjects. Authors maintain each explanation once. This extends doc-2 and keeps the distinction between membership and teaching evidence from doc-6 and TASK-40.

## An ordinary article is a topic

Derive the topic from the registered article path. No separate wiki/topics/ tree, topic record or extra kind declaration is needed. Index pages and standalone worked examples have separate roles.

| Source under wiki/ | Identity | Nickel reference |
| --- | --- | --- |
| devshell.ncl | TOPIC/devshell | r.topics.devshell |
| containers/storage.ncl | TOPIC/containers/storage | r.topics.containers.storage |
| examples/data_loss_after_redeployment.ncl | EXAMPLE/data_loss_after_redeployment | r.examples.data_loss_after_redeployment |

Keep the existing CONCEPT/devshell/devshell identity alongside TOPIC/devshell. Titles can change without changing IDs. Preserve published paths and anchors. Handle a parent article and nested articles without a registry collision.

Include terms defined on the article itself and in its sections. Allow additional members by explicit registry reference. A published port belongs to networking and can also belong to container storage. Deduplicate membership. An ordinary link or a shared example does not import every term from another topic.

## Two ways to show an example

Use a short illustration where the reader encounters the idea. Sections can carry an ordered examples array with a body and optional context per entry. Render the entire illustration as a Markdown blockquote. Keep the definition and subsequent explanation outside it. Inline examples have no independent IDs.

> **Example.** Two containers start from one image. A file written to the writable layer of one is invisible to the other.

> **Example — Lecture Polls.** Ana votes A and switches to B. Two accepted requests leave one current choice for Ana.

Give an investigation its own article when readers should be able to find and reuse it independently. Reference one or more topics and the specific concepts and principles used. Generate an example index and reciprocal links so the same investigation is discoverable from each relevant page.

For EXAMPLE/data_loss_after_redeployment, start with a record that survives restart and disappears after replacement. Predict what a changed mount would explain, compare container identities and mount sources, check committed state, then verify recovery after another replacement. Show what each observation leaves uncertain. A changed condition can test the explanation. Use a safe scenario distinct from assessed solutions.

## Migrating course material

Review all eleven guides and concept-examples.md in design/topics/. Move reusable explanations, procedures and reasoning into the student wiki. Preserve useful examples without publishing instructor prompts, answers, private links or speculative application behavior as fact. Keep the wiki independently buildable.

Keep scope, expected independence and competency mappings in course design. Route teaching notes and proposals to the relevant problems, plans or Backlog records and checks to assessment or plans. Preserve proposal status. Retire obsolete design guides only after their content and incoming links have destinations.

Expose wiki identities through the course registry. Read membership from Nickel and compare generated weekly reports against existing mappings. Record intentional changes separately. Only explicit teaching and check evidence establishes exposure, practice or assessment. A reference to an article or worked example alone establishes none of these.

TASK-165 covers canonical terms. Lab snapshot distribution stays with TASK-164 and TASK-166.
