# Distributed SWAP search

**Can two labs find out whether even one shared pair is antisymmetric without spending enough entanglement to teleport every register?**

**One bit back still costs the full order.** Even if Alice can send unlimited messages, any fixed number of bits from Bob leaves the Bell-pair cost at the order of teleporting her entire input. With unrestricted interaction the labs can save a square-root factor.

Each lab holds half of each of $`n`$ pairs. Each register has dimension $`d`$. The input has a definite SWAP sign on every pair. The labs get one specimen, may consume it, and must succeed with probability at least 90% on every allowed state. Local operations and the allowed classical messages are free.

For $`d\ge n^2`$, the worst-case supply of Bell pairs has the following optimal orders as $`n`$ grows.

| Messages | Bell pairs | Why |
| --- | --- | --- |
| Alice to Bob | $`\Theta(n\log_2 d)`$ | Every possible defect needs a large correlation with Bob's side of the test. |
| One bit back, or any fixed reverse budget | $`\Theta(n\log_2 d)`$ | Guessing the entire reply preserves a constant gap at every possible defect. |
| Unrestricted interaction | $`\Theta(\sqrt n\log_2 d)`$ | A round trip turns a SWAP into a phase query, and partial transpose limits the degree of the resulting decision rule. |

Measuring a random subset misses an isolated defect too often. The interactive protocol instead sends a superposition of addresses. Because the input already has definite signs, each completed query leaves the specimen intact.

## Read the argument

- [Model and theorem](science/README.md) specifies what correlations, assistance and errors are allowed.
- [The one-way obstruction](science/one-way.md) accounts for the entropy of the entire output. This is where the success threshold matters.
- [The bounded-feedback proof](science/bounded-feedback.md) turns a gap of 0.4 into an extensive lower bound by tracking classical measurement records.
- [The interactive protocol and converse](science/feedback.md) counts address wires and handles an unknown number of defects.
- [Learning guide](learning/README.md) and [30 questions](learning/milestones.md) lead from a single pair to the separation.
- [Reproduce the checks](verification/README.md) or [compare earlier work](references/README.md).

## How much feedback matters?

[SWAP Measurement Feedback](https://github.com/GoGoKo699/SWAP-Measurement-Feedback) supplies the rule for counting a complete reply, including timing, and explains why the two branches must be counted together. The entropy proof here uses that rule and works for any fixed success probability above half as the dimension grows. This includes two-thirds success with no feedback. The sharp tradeoff for growing reverse budgets and the general fixed-dimension problem remain open.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
