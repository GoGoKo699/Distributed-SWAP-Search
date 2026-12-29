# Reproduce the finite checks

[Overview](../README.md) · [One-way proof](../science/one-way.md) · [Interactive proof](../science/feedback.md)

Run [the tests](check.py) from the repository root. The tested environment is Python 3.12 with [NumPy 2.3.5](requirements.txt). In a fresh Python environment run

```sh
python3 -m pip install -r verification/requirements.txt
python3 -B verification/check.py
```

Expect five tests followed by `OK`. Matrix and probability comparisons use an absolute tolerance of 1e−11. The two examples that generate complex matrices use fixed random seeds.

## One-way communication

1. **Bell input.** With the symmetric projector as the effect, the gap is one in dimensions 2, 3 and 5. The squared witness on an independent uniform input has expectation 1/3, 1/8 and 1/24 respectively for any reference state. As a control, replacing the denominator “dimension squared minus one” by “dimension squared” gives gaps 3/4, 8/9 and 24/25. The test checks that each fails the unit-gap criterion.
2. **Complex effect.** Build each channel separately from its symmetric or antisymmetric Kraus matrices. Compare their action on an effect with the partial-transpose formula and check the matrix identity and bound for the second moment. Real symmetric examples alone can hide an unintended complex conjugation.
3. **Entropy account.** A pure input independent of its side register has zero mutual information. Its conditional entropy deficit is nevertheless the full register size in bits. A second example applies the positive channel to two three-level systems in turn, checking the side marginal, operator bound, entropy increment and sum with a qubit reference.

## Interactive communication

4. **Subset inversion.** Build the exact three-pair OR effect for qubits and transpose Bob's three factors directly. Evaluate every subset eigenvalue on a tensor of Bell and orthogonal vectors. Inversion must return 7/8 for the constant and −1/8 for every nonempty subset. This checks the algebra on a known effect without assuming an LOCC implementation of that effect.
5. **Finite search.** For each size from 1 through 64 and every defect count, evolve individual address amplitudes under phase flips and reflections. Compare the random-iteration average with the rotation formula. Include the independent random check and verify that six trials miss a nonempty set with probability below one tenth. The zero-defect case must never trigger an answer of yes.

These examples test normalizations, inequalities and the search calculation. The dimension-uniform conclusions also require the analytical entropy argument and the approximate-degree theorem for OR.
