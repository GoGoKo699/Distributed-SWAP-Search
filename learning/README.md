# From a local effect to a distributed decision

Use [John Watrous, *The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018) as the main text. The chapter links refer to the author's online manuscript. The learning goal is to reconstruct the separation with a sheet of paper and the [finite checks](../verification/README.md).

## First pass

1. Read [Chapter 2, §§2.1–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) on registers, channels and measurements. Draw the maximally entangled pair as a normalized vector. Applying a channel to one side now gives its Choi matrix divided by the input dimension. Work out the transpose that appears when the other side is measured. Use this to recover the conditional states in [one-way communication](../science/one-way.md).
2. Read [Chapter 5, especially Theorem 5.35](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf). Apply a binary measurement to two states. Which direction does relative entropy move? Next discard a side register. Verify the direction again with a Bell pair. This is enough to compare a fully processed side register with the partially processed one.
3. Read [Chapter 6, §6.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) for separability. Refine a two-round decision into products of local Kraus operators. Transpose Bob's factors and inspect both possible answers. Try the same with a Bell projector to see why eliminating the resource changes the bound.

## From the square to a classical record

Use [Chapter 7, §7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) to write the two-copy symmetric projector as half of identity plus half of exchange. Divide by its rank to get the moment in the [bounded-feedback proof](../science/bounded-feedback.md). Check that averaging the coordinate and random-phase vectors gives this matrix. The measured label is a way to reconstruct a channel for the proof. Neither laboratory learns it.

Now revisit Chapter 5. After the first site, the side information includes its classical label and the other sites still give quantum outputs. Preparing a conjugate vector loses information, so check which way the relative entropy inequality points. The classroom example in the [finite checks](../verification/README.md#bounded-feedback) shows why conjugating the vector inside the test as well gives the wrong probability.

## Second pass

Use [M01–M12](milestones.md) for background. Then derive the argument in M13–M30, checking each cost in the [model](../science/README.md). The textbook supplies the channel and entropy tools. For the query rotation and degree obstruction use the separate [search references](../references/README.md). The key step specific to the one-way proof is to use the square of the pulled-back difference as a test.

As a diagnostic, try a single Bell input for the channel and the symmetric effect on its output and reference. The sign gap is one. Remove the correlation by replacing the input with an independent uniform register. The squared witness still has positive expectation, but only one third for dimension two. Reproduce both numbers before taking any large-dimension limit.
