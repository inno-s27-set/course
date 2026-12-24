# Checking results and measuring time

<a id="test_oracle"></a>

## Test oracle

A test oracle is the rule used to decide whether an observed result is acceptable. The same input can expose different defects depending on what the check compares.

> **Example.** A basket should contain two apples and one pear. A test that checks only the total of three items also accepts three pears. Checking each quantity catches the error.

Worked examples · [A meal change with the right total](examples/meal_counts.md) · [A passing test and an old download](examples/stale_release.md)

<a id="measurement_boundary"></a>

## Measurement boundary

A measurement boundary specifies where observation begins and ends. The same request has different elapsed times at the client and inside the handler.

> **Example.** A handler takes 40 ms to prepare a download. The client measures 200 ms from sending the request to receiving the last byte. The client’s timer includes time spent transferring the file.

## Worked examples

- [A meal change with the right total](examples/meal_counts.md)
- [A passing test and an old download](examples/stale_release.md)

[All concepts](README.md#concepts)
