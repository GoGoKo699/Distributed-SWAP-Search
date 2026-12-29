# Reproduce the finite checks

[Overview](../README.md) · [One-way proof](../science/one-way.md) · [Bounded feedback](../science/bounded-feedback.md) · [Interactive proof](../science/feedback.md)

Run [the tests](check.py) from the repository root. The tested environment is Python 3.12 with [NumPy 2.3.5](requirements.txt). In a fresh Python environment run

```sh
python3 -m pip install -r verification/requirements.txt
python3 -B verification/check.py
```

Expect seven tests followed by `OK`. Matrix and probability comparisons use an absolute tolerance of 1e−11. Random examples use fixed seeds.

## One-way communication

1. **Bell input.** With the symmetric projector as the effect, the gap is one in dimensions 2, 3 and 5. The squared witness on an independent uniform input has expectation 1/3, 1/8 and 1/24 respectively for any reference state. As a control, replacing the denominator “dimension squared minus one” by “dimension squared” gives gaps 3/4, 8/9 and 24/25. The test checks that each fails the unit-gap criterion.
2. **Complex effect.** Build each channel separately from its symmetric or antisymmetric Kraus matrices. Compare their action on an effect with the partial-transpose formula and check the matrix identity and bound for the second moment. Real symmetric examples alone can hide an unintended complex conjugation.
3. **Entropy account.** A pure input independent of its side register has zero mutual information. Its conditional entropy deficit is nevertheless the full register size in bits. A second example applies the positive channel to two three-level systems in turn, checking the side marginal, operator bound, entropy increment and sum with a qubit reference.

## Bounded feedback

4. **Finite measurement and Bell input.** Check the second moment in dimensions 2, 3 and 4. The coordinate vectors share weight 1/(d+1). Equal-amplitude vectors share the remaining weight d/(d+1), with first phase one and all other phases independent uniform fourth roots of unity. For a qubit Bell input and the symmetric effect, the test accepts with probability 5/8 on the actual label and reference, and 3/8 when the label is drawn independently from the design weights. Using the conjugate vector in the test changes 5/8 to 11/24. This catches a misplaced conjugation even when the prepared output is correct.
5. **Two-site entropy sum.** Start from an entangled pure state of two three-level systems and a qubit reference. Replace the two positive-channel outputs by their measurement labels in order. Check the middle state in two ways, first measuring with a later output present and then applying the later channel conditioned on the earlier label. Compare each entropy increment with the change in the full relative entropy. The final check bounds the classical contribution by the logarithm of the collision sum and the reference contribution by one bit.

## Interactive communication

6. **Subset inversion.** Build the exact three-pair OR effect for qubits and transpose Bob's three factors directly. Evaluate every subset eigenvalue on a tensor of Bell and orthogonal vectors. Inversion must return 7/8 for the constant and −1/8 for every nonempty subset. This checks the algebra on a known effect without assuming an LOCC implementation of that effect.
7. **Finite search.** For each size from 1 through 64 and every defect count, evolve individual address amplitudes under phase flips and reflections. Compare the random-iteration average with the rotation formula. Include the independent random check and verify that six trials miss a nonempty set with probability below one tenth. The zero-defect case must never trigger an answer of yes.

These examples test normalizations, inequalities and the search calculation. The dimension-uniform conclusions also require the analytical entropy argument and the approximate-degree theorem for OR.
