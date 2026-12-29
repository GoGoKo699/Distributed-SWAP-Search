# Distributed SWAP search

**Can two labs find out whether even one shared pair is antisymmetric without spending enough entanglement to teleport every register?**

They can if messages travel both ways. Restrict communication to Alice sending messages to Bob, and even this single yes-or-no answer costs as much entanglement, in order, as sending him the whole input.

Each lab holds half of each of $`n`$ pairs. Each register has dimension $`d`$. The input has a definite SWAP sign on every pair. The labs get one specimen, may consume it, and must succeed with probability at least 90% on every allowed state. Local operations and the allowed classical messages are free.

For $`d\ge n^2`$, the worst-case supply of Bell pairs has the following optimal orders as $`n`$ grows.

| Messages | Bell pairs | Why |
| --- | --- | --- |
| Alice to Bob | $`\Theta(n\log_2 d)`$ | Every possible defect needs a large correlation with Bob's side of the test. |
| Both directions | $`\Theta(\sqrt n\log_2 d)`$ | A round trip turns a SWAP into a phase query, and partial transpose limits the degree of the resulting decision rule. |

Measuring a random subset misses an isolated defect too often. The interactive protocol instead sends a superposition of addresses. Because the input already has definite signs, each completed query leaves the specimen intact.

## Read the argument

- [Model and theorem](science/README.md) specifies what correlations, assistance and errors are allowed.
- [The one-way obstruction](science/one-way.md) accounts for the entropy of the entire output. This is where the success threshold matters.
- [The interactive protocol and converse](science/feedback.md) counts address wires and handles an unknown number of defects.
- [Learning guide](learning/README.md) and [30 questions](learning/milestones.md) lead from a single pair to the separation.
- [Reproduce the checks](verification/README.md) or [compare earlier work](references/README.md).

The lower bounds here do not settle fixed local dimension. The one-way proof also leaves open the cost at two-thirds success.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
