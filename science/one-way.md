# Why a single defect forces a large one-way resource

[Model](README.md) · [Interactive search](feedback.md) · [Sources](../references/README.md)

All logarithms are base two. We bound the acceptance probability for the **all-positive** answer. Comparing the positive string with a defect at any specified site gives a gap of at least $`g=4/5`$. The same procedure must achieve every one of these gaps.

## One message, one common input

Use the product test states from the model. With no messages back, collect Alice's whole instrument into a POVM with effects $`M_x`$. Bob can defer his operations and incorporate their private outcomes into his final effect conditional on $`x`$. Include shared randomness by conditioning on it as well. Alice sees the maximally mixed state, hence

```math
p_x=\frac{\mathrm{Tr}\,M_x}{d^nK},
\qquad
\sigma_x=\frac{M_x^{\mathsf T}}{\mathrm{Tr}\,M_x}.
```

Discard zero weights. For a continuous record use densities of the effects with respect to their trace measure and integrate the same bounds. The state $`\sigma_x`$ lives on $`n`$ input copies and a reference $`R`$ of dimension $`K`$. The normalized Choi state of

```math
W_s(X)=\frac{(\mathrm{Tr}\,X) I+sX^{\mathsf T}}{d+s}
```

is exactly the single-pair test density. This follows by evaluating on matrix units. The resource is the normalized Choi state of the identity on $`R`$. Thus Bob's conditional state is obtained by applying the sign channels to $`\sigma_x`$ and leaving $`R`$ alone. Both the law of $`x`$ and the pre-channel input are common to all strings.

## What a gap costs at one site

Fix the record. Apply the positive channels at every site except $`i`$. Write $`\rho_{AZ}`$ for the state with $`A`$ the remaining input and $`Z`$ all other outputs and the reference. Pull Bob's accepting effect $`E`$ back through the difference of channels. With $`\bar E=\mathrm{Tr}_A(E)/d`$, the gap and its witness are

```math
\begin{aligned}
b_x&=\mathrm{Tr}(\rho D),\\
D&=((W_+-W_-)^*\otimes\mathrm{id})(E)\\
 &=\frac{2d}{d^2-1}
 (E^{\mathsf T_A}-I\otimes\bar E).
\end{aligned}
```

Here input and output bases are identified. The two pulled-back effects each lie between zero and the identity, so $`-I\le D\le I`$. Consequently $`D^2`$ is a binary test with probability $`u\ge b_x^2`$ on $`\rho`$.

On $`\omega=I/d\otimes\rho_Z`$ its probability $`v`$ is much smaller. Writing $`E`$ as a block matrix on $`A`$, transposition exchanges its two block indices, so summing diagonal blocks of the square gives the same sum over all ordered pairs. In particular

```math
\begin{aligned}
\mathrm{Tr}_A[(E^{\mathsf T_A})^2]&=\mathrm{Tr}_A(E^2),\\
v&=\frac{4d^2}{(d^2-1)^2}
\mathrm{Tr}\!\left[\rho_Z
\left(\frac{\mathrm{Tr}_A(E^2)}d-\bar E^2\right)\right]\\
&\le\frac{d^2}{(d^2-1)^2}.
\end{aligned}
```

We used $`E^2\le E`$ and $`\bar E-\bar E^2\le I/4`$. In general the partially transposed effect itself need not be positive.

**Account for the local marginal.** The measure of correlation needed below is the deficit of conditional entropy from its dimensional maximum. Data processing for the test gives

```math
\begin{aligned}
J(A:Z)&:=\log d-S(A\mid Z)\\
&=D_{\rm rel}(\rho\Vert\omega)\\
&\ge u\log(1/v)-1\\
&\ge b_x^2\,L_d-1,\qquad
 L_d=\log\frac{(d^2-1)^2}{d^2}.
\end{aligned}
```

The binary entropy is at most one bit. Interpret zero probabilities by continuity. In particular $`J`$ includes $`\log d-S(A)`$ as well as mutual information. Conditioning on Alice's message may change the local marginal substantially. Using mutual information alone in this display would need a separate argument.

## Replace sites in order

For each record, start with $`\sigma_x`$ and apply the positive channels in order. Just before site $`i`$, the side register $`Z'`$ contains the reference, earlier outputs and all later **inputs**. Converting the latter to positive outputs produces $`Z`$. Relative entropy contracts under that conversion on both arguments. Thus $`J(A:Z')\ge J(A:Z)`$.

The normalized Choi matrix of $`W_+`$ has largest eigenvalue $`2/[d(d+1)]`$. The channel that outputs $`I/d`$ on every density matrix has normalized Choi matrix $`I/d^2`$. Twice that replacement channel minus $`W_+`$ is completely positive. Therefore the new state $`\tau`$ satisfies

```math
\tau_{BZ'}\le 2(I/d)\otimes\tau_{Z'},
\qquad S(B\mid Z')_\tau\ge\log d-1 .
```

The second statement follows from operator monotonicity of the logarithm in relative entropy, restricting to the support or regularizing first. The side marginal is unchanged. The increase of total entropy at this step is at least $`J(A:Z')-1`$. Average over messages. Since $`\mathbb E_x b_x\ge g`$ at each site, Jensen's inequality gives a gain of at least $`g^2L_d-2`$ per site.

The initial total entropy is nonnegative and the final one is at most $`n\log d+\log K`$. Summing and rearranging gives

```math
\boxed{\log K\ge n\bigl(g^2L_d-2-\log d\bigr).}
```

In particular the leading coefficient of $`n\log d`$ is $`2g^2-1=7/25`$. The subtraction of the entire data dimension in bits is essential. Even a product input can gain nearly a full register of entropy per use without assistance. At success two thirds this proof gives no positive leading coefficient. The original specimen need not survive an attempted decision, so ordinary independent repetition cannot be assumed.

The [classical label argument](bounded-feedback.md) avoids this dimensional subtraction. It settles two-thirds success and the lower success probabilities that arise when guessing a bounded reply.
