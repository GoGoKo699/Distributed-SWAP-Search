# Why one reply bit cannot reduce the order of the cost

[Model](README.md) · [Squared witness](one-way.md) · [Unrestricted interaction](feedback.md) · [Checks](../verification/README.md)

Bob can send one bit and Alice can send as many messages as she likes. At 90% worst-case success the Bell-pair cost is still $`\Theta(n\log d)`$ for $`d\ge n^2`$. The lower bound needs only the all-positive product Werner state and the $`n`$ products with one negative site. Nobody announces a position.

Guessing the reply leaves a smaller signal. The [first entropy proof](one-way.md) subtracts a full $`n\log d`$ for the output registers, enough to erase the bound at this signal strength. Instead we count information in the classical labels that can generate those outputs. Even on correlated inputs, their distribution costs less than one bit per site relative to a fixed reference law. The remaining information must fit in the supplied resource.

## Bound and communication model

All logs are base two. Use the [single-specimen model](README.md), with Bob deciding and worst-case success at least $`p\gt1/2`$. At most $`b`$ bits travel from Bob to Alice on any path. The public history determines when a reverse choice occurs. Charge preprocessing, silence, stopping and any distinguishable timing choice. Pad short paths so the complete reply has at most $`L=2^b`$ possible strings. Local operations and forward messages are free. The proof permits finite interactive protocols and limits of their effects at the same budget.

Write $`K`$ for the supplied maximally entangled rank and $`g=2p-1`$. Set

```math
c=\frac{d^4}{(d^2-1)^2},\qquad
\alpha=\frac{d}{(d+1)c},\qquad
h=\log\frac{2d}{d+1}.
```

For every $`d\ge2`$ we have

```math
\boxed{\log K\ \ge
 n\left[\alpha(g/L)^2\log d-1-2h\right].}
```

Thus at $`p=0.9`$ and $`b=1`$ the lower bound is $`(4/25-o(1))n\log d`$ as $`d`$ grows. Teleporting Alice's inputs costs at most $`n\lceil\log d\rceil`$ Bell pairs, with no replies. This proves the order for **every fixed** $`b`$ and fixed $`p\gt1/2`$ when $`d`$ grows, including one-way success of two thirds. The coefficient is a lower bound. The estimate can be vacuous for small fixed dimensions or a growing reply budget.

## Keep both branches

Let acceptance mean Bob reports all positive. Let $`a_t(s)`$ be the **joint** probability of reply string $`t`$ and acceptance on sign string $`s`$. Use the [fixed-reply construction of SWAP Measurement Feedback](https://github.com/GoGoKo699/SWAP-Measurement-Feedback/blob/28ad54f126bc6a1ffac96c2b8a425bcf3931bc6f/science/converse.md#the-row-bound-for-interactive-protocols). Alice draws a uniform string, reports it forward and runs her instruments with these replies supplied locally. Bob runs his original operations, checking his replies against the guess. He checks zero padding too. On disagreement he outputs a fair coin.

Each matching path has exactly its original weight divided by $`L`$. This follows by multiplying the same local instruments along that path, including Bob's subnormalized reply instrument. The probability of a match sums to $`1/L`$ on every input. The resulting one-way acceptance probability is

```math
a'(s)=\frac{1-1/L}{2}+\frac1L\sum_t a_t(s).
```

For one bit the sum is $`a_0(s)+a_1(s)`$. Comparing all positive with a defect at any $`i`$ gives a gap at least $`g/L`$, which is 0.4 in our example. No individual branch needs to work at every site. No run is discarded.

## A witness for one classical label

Apply the [one-way Choi reduction](one-way.md#one-message-one-common-input) to this simulator. For each forward record $`m`$, its input $`\sigma_m`$ on $`A_1\cdots A_nR`$, with $`\dim R=K`$, and its weight are common to all sign strings. Fix the record. To compare site $`i`$, apply $`W_+`$ everywhere else. Let $`A=A_i`$ be the untouched input, $`Z=B_{-i}R`$ the other outputs and reference, and $`\rho`$ their joint state on $`AZ`$.

Let $`E`$ be Bob's accepting effect and $`D`$ its pullback through $`W_+-W_-`$ at this site. Put $`b_{mi}=\mathrm{Tr}(\rho D)`$ and $`H=D^2`$. The [block variance calculation](one-way.md#what-a-gap-costs-at-one-site) gives

```math
0\le H\le I,\quad
\mathrm{Tr}(\rho H)\ge b_{mi}^2,\quad
\mathrm{Tr}_A H\le(c/d) I_Z .
```

The last inequality holds in operator order because the block variance is bounded by $`I_Z/4`$. The gap can have either sign on a record.

Choose a finite law $`q_x`$ on unit vectors with $`P_x=|x\rangle\langle x|`$ and

```math
\sum_x q_x P_x^{\otimes 2}=\frac{I+F}{d(d+1)}.
```

For an explicit choice, with probability $`1/(d+1)`$ draw a uniform coordinate vector. Otherwise take equal magnitudes $`1/\sqrt d`$ and independent uniform fourth roots of unity as phases. In the second moment the phases cancel only when the two index multisets agree. Distinct indices give weight $`1/[d(d+1)]`$ per pairing. The coordinate draw doubles the weight for four equal indices, as required.

Tracing one copy gives $`\sum_x q_x P_x=I/d`$. Measure with effects $`d q_x P_x`$ and keep the classical label $`X`$. Preparing $`P_x^{\mathsf T}`$ from it gives exactly $`W_+`$, by contracting one copy in the second moment and transposing the other. This identity holds with a reference. The labels are used only to bound the protocol.

Given the label, test $`Z`$ with the effect

```math
T_x=(d/c)\langle x|H|x\rangle .
```

It lies between zero and identity by the partial-trace bound. With an independent draw from $`q`$ and the same side marginal, the pass probability is $`v=\mathrm{Tr}(\rho_Z\mathrm{Tr}_A H)/c\le1/d`$. On the measured state $`\rho_{XZ}`$, write $`\rho_x=\langle x|\rho|x\rangle`$ and $`H_x=\langle x|H|x\rangle`$. The pass probability is

```math
\begin{aligned}
u&=\frac{d^2}{c}\sum_x q_x\mathrm{Tr}(\rho_x H_x)\\
 &=\alpha\left[\mathrm{Tr}(\rho H)
    +\mathrm{Tr}(\rho_Z\mathrm{Tr}_A H)\right]\\
 &\ge\alpha b_{mi}^2 .
\end{aligned}
```

The swap in the second moment contracts opposite block indices, giving the first trace. Both contractions use the **same** vector. Only the preparation step takes its conjugate. Binary data processing and the one-bit bound on binary entropy now yield

```math
D_{\rm rel}(\rho_{XZ}\Vert q\otimes\rho_Z)
 \ge \alpha b_{mi}^2\log d-1 .
```

## Exchange one output at a time

For this same $`\sigma_m`$, let $`\omega_i`$ keep the first $`i`$ measured labels, prepare the remaining positive outputs and retain $`R`$. Put $`\pi=I/d`$ and

```math
J_i=D_{\rm rel}\left(\omega_i\ \Vert
 q^{\otimes i}\otimes\pi^{\otimes(n-i)}\otimes\sigma_R\right),
```

where $`\sigma_R`$ is the marginal of the fixed input. At step $`i`$, the common side $`Y=X_{\lt i} B_{\gt i}R`$ has the same marginal before and after the exchange. Subtracting cancels its relative entropy exactly, giving

```math
\begin{aligned}
J_i-J_{i-1}
 &=D_{\rm rel}(\omega_{X_iY}\Vert q\otimes\omega_Y)\\
 &\quad-D_{\rm rel}(\omega_{B_iY}\Vert\pi\otimes\omega_Y).
\end{aligned}
```

Preparing the earlier outputs from their labels converts $`Y`$ to $`Z`$. Data processing therefore lower bounds the first term by the label test above. For the second, the normalized Choi state of $`W_+`$ is at most $`2d/(d+1)`$ times the Choi state of uniform replacement. Thus $`2^h`$ times replacement minus $`W_+`$ is completely positive. Hence $`\omega_{B_iY}\le2^h\pi\otimes\omega_Y`$. Operator monotonicity of the logarithm bounds the second term by $`h`$, restricting to supports or regularizing first.

Since $`J_0\ge0`$, summing gives

```math
J_n\ge\alpha\log d\sum_i b_{mi}^2-n(1+h).
```

## Why the labels fit

The final relative entropy splits into a classical divergence from $`q^{\otimes n}`$ and $`I(X^n:R)`$. This mutual information is at most $`S(R)\le\log K`$ because the labels are classical. For each history of earlier labels of positive probability, the next register has some conditional state $`\tau`$. Its label law $`r_x=dq_x\mathrm{Tr}(\tau P_x)`$ obeys

```math
\sum_x r_x^2/q_x=\frac{d(1+\mathrm{Tr}\,\tau^2)}{d+1}
\le 2^h.
```

Jensen's inequality gives $`D_{\rm rel}(r\Vert q)\le h`$. The classical chain rule gives $`J_n\le nh+\log K`$, even for an entangled input. Combining the two bounds and averaging over forward records proves the claim, since

```math
\mathbb E_m b_{mi}^2\ge(\mathbb E_m b_{mi})^2
 \ge (g/L)^2
```

at every site. Integrals replace sums for continuous forward records. The bound uses only finitely many unconditional acceptance gaps and extends by continuity to limits at fixed budget. Neither extra specimens nor access to a hidden measurement record are required.
