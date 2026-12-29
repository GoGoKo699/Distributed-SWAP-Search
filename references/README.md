# Which ingredients come from earlier work?

[Overview](../README.md) · [BibTeX](references.bib)

- John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (2018), Chapters 2, 5 and 6. See the [study guide](../learning/README.md) for the role of Choi matrices, data processing and separability.
- DiVincenzo, Leung and Terhal, [Quantum data hiding](https://arxiv.org/abs/quant-ph/0103098), especially Section V. Independent Werner twirls and partial-transpose constraints on hidden strings are established ingredients. Here the resource transpose introduces a rank factor and subset inversion converts the constraint to a degree bound for one Boolean answer.
- Boyer, Brassard, Høyer and Tapp, [Tight bounds on quantum searching](https://arxiv.org/abs/quant-ph/9605034). Randomizing the number of iterations handles an unknown number of solutions. The [protocol](../science/feedback.md) pays for coherent address transport on every iteration.
- Paturi, [On the degree of polynomials that approximate symmetric Boolean functions](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/Paturi_1992_stoc.pdf) (1992), also stated in Beals, Buhrman, Cleve, Mosca and de Wolf, [Quantum lower bounds by polynomials](https://arxiv.org/abs/quant-ph/9802049). We need only the square-root lower bound on the uniform approximate degree of OR. A quantum query lower bound by itself would not constrain arbitrary LOCC.
- See also [arXiv:2402.18446](https://arxiv.org/abs/2402.18446) for entanglement cost under partial-transpose restrictions and [arXiv:2111.03273](https://arxiv.org/abs/2111.03273) for distributed inner-product estimation. A supply of repeated local input states differs from one specimen in a prescribed joint sector.

## Closely related exchange tests

[Single-pair assistance](https://github.com/GoGoKo699/Entanglement-Assisted-Swap-Test) and [feedback for a SWAP measurement](https://github.com/GoGoKo699/SWAP-Measurement-Feedback) motivate charging for the resource and specifying message direction. [Werner parity](https://github.com/GoGoKo699/Werner-Parity-Readout) studies a temporal two-pair decision. [Exchange measurement cost](https://github.com/GoGoKo699/Quantum-Exchange-Measurement-Cost) treats stronger output demands, including retaining quantum systems. A lower bound for a richer output need not hold after all but one bit are discarded. The [entropy telescope](../science/one-way.md) uses only isolated defects and the all-positive answer. No global priority claim is needed.

## A random channel position and a bounded reply

[Puzzuoli and Watrous, Theorem 3 and Section 3](https://arxiv.org/abs/1604.08197) consider a channel that keeps one randomly selected subsystem, reveals the index and discards the rest. Optimal discrimination for their pair requires a reference as large as the whole input. Here the other positive-channel outputs remain available, the verdict need only have constant advantage and the index is hidden. The [label proof](../science/bounded-feedback.md) controls the information in those outputs and allows a fixed reverse budget.

The reply convention and path normalization come from the [single-pair feedback converse](https://github.com/GoGoKo699/SWAP-Measurement-Feedback/blob/28ad54f126bc6a1ffac96c2b8a425bcf3931bc6f/science/converse.md#the-row-bound-for-interactive-protocols). Search uses unconditional gaps between specified sectors. A dimension-weighted average for one pair alone would give no such simultaneous guarantee.
