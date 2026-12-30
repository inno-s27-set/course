# What will I investigate in SET?

A vote survives a restart but disappears when you replace the application container.
Should you change the code that saves votes, or how the application is deployed?

In Software Engineering Toolkit (SET), you’ll learn to test explanations like these before choosing a repair.
Lecture Polls, the voting application in this example, is [under evaluation for the course](../design/course-decisions/cdr/evaluate-lecture-polls.md#teaching-project).
Use the application supplied with your published lab.

## Which repair would you choose?

1. Cast a vote and record the poll, voter and choice.
   Check that the application reads back the same choice.
2. Replace the container and repeat the lookup for the same poll and voter.
   Compare [where the two containers store data](../wiki/containers/storage.md).
3. If the replacement started with an empty volume, reconnect the original volume in a test environment and repeat the lookup.
   If the vote reappears, you have evidence that the deployment needs to preserve the volume.
   If the stored vote is present but the application still can’t find it, trace the read before changing how votes are saved.

Keeping a volume lets votes survive replacement, but your team now needs a way to back up and restore that data.
In Software Project, your team will deliver a product to a customer.
You’ll need to agree on what must survive an upgrade, demonstrate that it does and explain how the customer can recover from a failure.

Try [finding a missing vote when the volume stays the same](practice.md#where-did-the-vote-go), work through a [similar investigation with greenhouse data](../wiki/examples/data-loss-after-redeployment.md) or return to the [student handbook](README.md).
