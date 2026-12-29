# A destructive decision on exchange sectors

[Overview](../README.md) · [One-way bound](one-way.md) · [Bounded feedback](bounded-feedback.md) · [Two-way bounds](feedback.md)

Let $`F_i`$ swap the two isomorphic registers of pair $`i`$, using their agreed identification. Each has dimension $`d\ge2`$. For some unknown string $`s\in\{+1,-1\}^n`$, the joint density matrix obeys

```math
F_i\rho=s_i\rho\quad(1\le i\le n).
```

Entanglement between pairs within a joint sector is allowed. Bob should answer yes exactly if some sign is negative. There is no requirement to return the state, a position or the other signs. Error at most $`1/10`$ is required for every string and every state with that string. All outcomes count.

The two laboratories start with a maximally entangled state of Schmidt rank $`K`$, independent of the input. Charge $`\log_2 K`$ ebits up front. With integer Bell pairs take $`K=2^k`$. Local ancillas, computation, shared randomness and classical messages in the specified directions are free. There is no quantum link or other shared quantum resource. Local instruments may act on all the registers present at their site. The cost refers to the supplied entanglement, without refunds for unused pairs or a separate catalyst.

## Theorem

With $`n`$ growing and integer $`d\ge n^2`$, the infimal cost is $`\Theta(n\log_2 d)`$ with messages only from Alice to Bob or any fixed number of reverse bits, and $`\Theta(\sqrt n\log_2 d)`$ under interactive local operations and classical communication (LOCC). Constants are uniform in that range.

For one-way achievability Alice teleports all her registers using $`n\lceil\log_2 d\rceil`$ Bell pairs. Bob measures the commuting exchange signs locally. For necessity choose, as admissible test states, products of

```math
W_s^{\rm state}=\frac{I+sF}{d(d+s)},\qquad s=\pm1 .
```

These are normalized projectors onto the corresponding sectors. Each marginal is maximally mixed. Even though Alice's record alone says nothing, it selects a correlated input to a family of channels on Bob's side. [Summing the cost of these correlations](one-way.md) gives the extensive bound.

With a fixed budget on all signals from Bob, including timing and termination, the [classical measurement record bound](bounded-feedback.md) keeps the same order. Guessing one bit leaves 70% success. The new entropy estimate can use this weaker signal even on a single specimen.

With unrestricted feedback the labs can [query a sign in superposition](feedback.md). The lower bound applies even to protocols that never simulate a query. Twirling and the positivity of partially transposed LOCC effects give a low-degree approximation to the answer whenever the resource is small. The approximate degree of OR then rules out such a resource.

## A boundary case

Take a product of symmetric states except for one antisymmetric pair. A procedure confined to inspecting a classically selected subset of positions cannot usually save much by stopping early. On the all-positive transcript, the probability of visiting each position must be at least $`0.8`$ to explain the required change in answer probability there. This argument applies to classical sign queries alone. The entropy argument allows an arbitrary collective measurement by Alice, and the interactive argument allows arbitrary local quantum processing in both labs.
