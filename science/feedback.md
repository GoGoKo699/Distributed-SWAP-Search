# Interactive search and its lower bound

[Model](README.md) · [One-way obstruction](one-way.md) · [Sources](../references/README.md)

## A physical phase query

Bob prepares an address, including the option 0 for an identity operation. He uses a blank traveling register and swaps it with his addressed register, controlled on the nonzero address. He teleports the address and traveling register to Alice. She swaps the traveling register with her addressed register, again skipping 0, and teleports both wires back. Bob reverses his local routing.

At address $`i\ne0`$ the three swaps exchange the two labs' original registers at $`i`$ and leave the traveling register blank. All teleportations include their classical corrections, implementing identity channels even on entangled inputs. No one reads the address. By linearity the action on an arbitrary promised vector is

```math
\sum_{i=0}^n z_i|i\rangle|\psi\rangle
\longmapsto
\sum_{i=0}^n s_i z_i|i\rangle|\psi\rangle,
\qquad s_0=1.
```

The same holds on purifications supported in the sector. The entire input is available for another query. Each use consumes at most $`2(\lceil\log_2(n+1)\rceil+\lceil\log_2 d\rceil)`$ Bell pairs. Bob can verify a candidate exactly by interference between address 0 and the candidate with equal amplitudes.

## Search without knowing the defect count

In each trial first verify a uniformly random position. Also start fresh in the uniform superposition on the real positions, apply a uniformly chosen number $`j`$ of Grover iterations from 0 through $`L-1`$, measure a candidate and verify it. Use $`L=\lceil2\sqrt n\rceil`$. One iteration is one phase query followed by the local reflection about that superposition. Stop on any verified defect.

For $`m`$ defects with $`1\le m\le n/2`$, put $`\sin^2\theta=m/n`$. The reflection pair rotates in the plane of the uniform marked and unmarked vectors. Averaging its success probabilities gives

```math
\begin{aligned}
\frac1L\sum_{j=0}^{L-1}\sin^2((2j+1)\theta)
 &=\frac12-\frac{\sin(4L\theta)}{4L\sin(2\theta)}\\
 &\ge\frac12-\frac1{8\sqrt2}\gt\frac25 .
\end{aligned}
```

Indeed $`\sin(2\theta)\ge\sqrt{2/n}`$. For more defects the initial random check alone succeeds with probability above one half. With no defects the protocol never signals one. Six independent trials have failure at most $`(3/5)^6\lt1/10`$, using at most $`6(L+1)`$ queries. This gives the asserted upper bound since the address width is at most of order $`\log d`$ in our regime.

## Bound any interactive test

Take the yes effect $`M`$ on input and resource together. Write $`\Gamma`$ for transpose on Bob's factors. Every LOCC branch has a product Kraus operator when refined. Both decisions therefore have separable effects, giving $`0\le M^\Gamma\le I`$. The inequalities survive limits. Substitute the rank-$`K`$ entangled density $`\Phi_K`$ to obtain an input effect $`E`$. For a unit input vector $`v`$,

```math
\begin{aligned}
|\langle v|E^\Gamma|v\rangle|
&=|\mathrm{Tr}[M^\Gamma
 (|v\rangle\langle v|\otimes\Phi_K^\Gamma)]|\\
&\le\|\Phi_K^\Gamma\|_1=K ,
\end{aligned}
```

since the resource transpose is a swap divided by $`K`$. Here the transpose on the left acts on input factors alone.

Average $`E`$ independently at each pair under identical unitaries on its two halves. Conjugating on Bob's side by the conjugate unitary after transpose preserves the norm bound. Acceptance on the product Werner test states is unchanged. The symmetric and antisymmetric sectors are the two inequivalent irreducibles for the two-copy unitary action, each with multiplicity one. The average is therefore

```math
\widetilde E=\sum_{S\subseteq[n]}c_S F_S,\qquad
 F_S=\prod_{i\in S} F_i.
```

On the test states the answer probability is the multilinear polynomial $`\sum_S c_S\prod_{i\in S}s_i`$. Transpose turns each swap into $`d`$ times the rank-one maximally entangled projector. For every subset $`T`$ choose vectors in that projector exactly on the sites in $`T`$ and in its orthogonal complement elsewhere. The corresponding eigenvalues satisfy

```math
\left|h(T)\right|\le K,\qquad
h(T)=\sum_{S\subseteq T}d^{|S|}c_S .
```

Subset inversion gives $`d^{|S|}c_S=\sum_{T\subseteq S}(-1)^{|S|-|T|}h(T)`$, hence $`|c_S|\le K(2/d)^{|S|}`$.

## A degree cutoff

The [approximate-degree theorem for OR](../references/README.md) gives a constant $`c\gt0`$ such that error at most one third requires degree at least $`c\sqrt n`$. Changing Boolean variables to signs preserves degree. Set $`r=\lfloor c\sqrt n\rfloor`$. Removing terms of degree at least $`r`$ changes the acceptance probability uniformly by at most

```math
K\sum_{j=r}^n {n\choose j}(2/d)^j
 \le 2K(2n/d)^r
```

for $`n\ge4`$ and $`d\ge n^2`$. If this were at most $`1/5`$, the truncated polynomial would have error at most $`3/10`$ with degree below the required threshold. Thus

```math
\log_2 K\gt r\log_2(d/(2n))-\log_2 10 .
```

The logarithm multiplying $`r`$ is at least $`(\log_2 d)/2-1`$. This proves the matching lower order for unrestricted interaction. Neither the estimate of the degree tail nor the address accounting gives the same conclusion in fixed dimension.
