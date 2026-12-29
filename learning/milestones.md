# Thirty milestones for distributed SWAP search

Read W as the chapter of [Watrous in the study guide](README.md). Each target explains what the step contributes. The links point to the place to check the answer.

## Background and preliminaries

### M01 · What does exchanging two labels do twice?

Show that the swap is a Hermitian involution, giving two possible signs.

Prerequisites none · W 2 · [Model](../science/README.md)

### M02 · How large is each sector?

Count diagonal vectors and symmetric or antisymmetric combinations to normalize the two test densities.

Prerequisites M01 · W 2 · [Model](../science/README.md)

### M03 · What can one lab learn locally?

Trace out one half of each test state. The identical marginals explain why even collective records hide the string.

Prerequisites M02 · W 2 · [Model](../science/README.md)

### M04 · How can a channel be represented by a bipartite state?

Expand the normalized Bell vector in matrix units to locate the dimension factor in a Choi state.

Prerequisites M02 · W 2 · [One-way proof](../science/one-way.md)

### M05 · Why transpose a measurement effect?

Measure half a Bell pair and identify the remote conditional state. This will become the common input.

Prerequisites M04 · W 2 · [One-way proof](../science/one-way.md)

### M06 · What does a difference of effects bound?

Use the order interval from zero to identity to bound the spectrum and justify the squared test.

Prerequisites M03 · W 2 · [One-way proof](../science/one-way.md)

### M07 · What does a binary test preserve?

Apply data processing and bound binary entropy by one to certify a relative entropy deficit.

Prerequisites M06 · W 5 · [One-way proof](../science/one-way.md)

### M08 · How does a side register affect this deficit?

Apply a channel on the side alone to both arguments, establishing the direction needed for the telescope.

Prerequisites M07 · W 5 · [One-way proof](../science/one-way.md)

### M09 · What survives partial transpose?

Transpose a product effect and sum over branches. This puts a constraint on both LOCC decisions.

Prerequisites M06 · W 6 · [Feedback proof](../science/feedback.md)

### M10 · What happens to a Bell projector under transpose?

Compute its eigenvalue magnitudes and trace norm to price the initial resource.

Prerequisites M04, M09 · W 6 · [Feedback proof](../science/feedback.md)

### M11 · How does a phase become a bit?

Interfere equal reference and signal amplitudes for exact verification.

Prerequisites M01 · W 2 · [Feedback proof](../science/feedback.md)

### M12 · Why does the degree of OR matter?

Convert a sign to a Boolean variable by an affine map, so the degree theorem in the sources applies.

Prerequisites M01 · W 2 · [Degree reference](../references/README.md)

## Narrative and innovation

### M13 · How can many forward messages become one?

Commute operations in different labs and defer Bob's choices. Identify why a reply would spoil the reduction.

Prerequisites M03, M05 · W 2 · [One-way proof](../science/one-way.md)

### M14 · Which channels encode the hidden signs?

Evaluate their normalized Choi matrices and verify trace preservation to recover the product test ensemble.

Prerequisites M04, M13 · W 2 · [One-way proof](../science/one-way.md)

### M15 · What gap does worst-case error enforce?

Subtract the two success inequalities at an isolated defect to obtain the average gap at each site.

Prerequisites M14 · W 2 · [One-way proof](../science/one-way.md)

### M16 · Why use the squared difference?

Pull the acceptance effect back twice and show how a signed gap yields a nonnegative success probability.

Prerequisites M06, M15 · W 2 · [One-way proof](../science/one-way.md)

### M17 · Why can the square be traced after transposition?

Pair the ordered block indices to bound the acceptance probability on the decoupled state.

Prerequisites M16 · W 2 · [One-way proof](../science/one-way.md)

### M18 · Where is the local information counted?

Expand the relative entropy against a uniform register times its side marginal, keeping the local entropy deficit.

Prerequisites M07, M17 · W 5 · [One-way proof](../science/one-way.md)

### M19 · Can later inputs be left untouched?

Convert them on the side only to compare the two conditional entropies in the correct direction.

Prerequisites M08, M18 · W 5 · [One-way proof](../science/one-way.md)

### M20 · How much entropy is left after the positive channel?

Compare Choi matrices to bound the output by twice the independent uniform replacement.

Prerequisites M14, M19 · W 2,5 · [One-way proof](../science/one-way.md)

### M21 · Why does the choice of final register matter?

Sum the entropy increments, subtract all data-register bits and compute the positive coefficient at 90 percent success. Compare this with keeping a classical label for each positive output in [the stronger bound](../science/bounded-feedback.md#why-the-labels-fit).

Prerequisites M15, M20 · W 5 · [One-way proof](../science/one-way.md)

### M22 · How does a round trip implement a nonlocal swap?

Follow the traveling register through each controlled exchange to prove coherent routing and count both wires.

Prerequisites M01, M11 · W 2 · [Feedback proof](../science/feedback.md)

### M23 · Can the specimen be used again?

Apply routing to a purification in a fixed joint sector. Only the address gains a relative phase.

Prerequisites M22 · W 2 · [Feedback proof](../science/feedback.md)

### M24 · How can search tolerate an unknown count?

Average the rotation probabilities and separate the dense case to obtain a uniform success bound.

Prerequisites M11, M23 · W 2 · [Feedback proof](../science/feedback.md)

### M25 · Can the resource be eliminated before transposing?

Pair the transposed effect with the transposed resource to bound the effective norm even with arbitrary feedback.

Prerequisites M09, M10 · W 6 · [Feedback proof](../science/feedback.md)

### M26 · Why twirl independently?

Use each local two-copy decomposition to get one swap variable per site while preserving the test probabilities.

Prerequisites M02, M25 · W 6 · [Feedback proof](../science/feedback.md)

### M27 · Which eigenvalues test the coefficients?

Choose the maximally entangled direction on a subset and its complement elsewhere, giving every subset sum.

Prerequisites M10, M26 · W 6 · [Feedback proof](../science/feedback.md)

### M28 · How does inversion cost a factor of two per site?

Alternate the subset sums to isolate a coefficient and count its contributing terms.

Prerequisites M27 · W 6 · [Feedback proof](../science/feedback.md)

### M29 · When is a low-degree approximation impossible?

Bound the discarded tail and compare with the OR theorem to determine the interactive cost.

Prerequisites M12, M28 · W 6 · [Feedback proof](../science/feedback.md)

### M30 · Where can the conclusion fail?

Guess a complete reply and fill mismatches with a fair coin. Use the two-copy moment to turn M17 into a classical label test. Replace outputs one by one, then bound the final record by the collision estimate and reference entropy. Explain why this handles two-thirds success and why the growing-budget tradeoff remains open.

Prerequisites M21, M24, M29 · W 5,6,7 · [Bounded feedback](../science/bounded-feedback.md)
