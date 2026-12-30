# Reversing the row transfer

[JOINT AUDIT and local lemma, provisional hand proof] The standing notation is that of [block transpose §§1–4](../block-transpose.md). In this note one only needs the corresponding local rules, not a hypothesis about the prism moment. The maximal prism case has since been excluded by [strict prism](../strict-prism.md).

## 1. A two-sided activation test

Consider an actual angle $x,i,j$ in $X_0,Y_0,Y_0$, with
$$
      t=Q_i x,\quad u=Q_j x,\qquad a=T_i u,\quad b=T_j t.
$$
Assume the transfer rule of block transpose (1), including its permutations, and the skew on completed angles. Assume the three half shadow cuts, a near-complete binary square and negligible aggregate exceptions, as in that note. On $r\in Z_1$, up to $o(n^4)$ choices in the full denominator, one has
$$
       g(a,r)\ne g(b,r)
       \quad\Longrightarrow\quad
       G(x,r)=0,\quad h(i,r)=-h(j,r).                            \tag{1}
$$
Neither implication for the two label signs separately is claimed. In particular this only yields equality of the row signs when the label signs agree or $G(x,r)=1$.

The $G$ test and exclusion of two positive label signs are [block transpose (3)](../block-transpose.md). We recall why. Put $y=T_i r,z=T_j r,k=N_r x$ and $A=g(x,r), B=h(i,r), C=h(j,r)$. If $A=+1$ or $B=C=+1$, both transfers apply, yielding $Q_k y=t,Q_k z=u$ with respective signs $-AB,-AC$. Thus
$$
  g(y,u)g(z,t)=-BC,\qquad
  g(y,u)g(a,r)=-B h(i,u),\qquad g(z,t)g(b,r)=-C h(j,t).
$$
The flip at $x$ gives the result. A failed transfer leaves one further label. A skew error at $k,y,z$ leaves only $r$, and one at $i,y,a$ leaves only $x$, with the analogous statement at $j$.

Orient the angle by $h(i,u)=+1$, so $h(j,t)=-1$. Use the extra rows $s$ from [block transpose §4](../block-transpose.md). All that is needed from the supply proof is that the number of good $s$ divided by $n$ stays away from zero in probability on the angles. More generally the next argument applies to any subfamily with such a supply, without invoking the supply proof. On these rows
$$
      I=N_t s,\quad J=N_u s,\quad T=Q_i s,\quad U=Q_j s,
$$
and the four cells
$$
         (x,I,T),\ (x,J,U),\ (a,J,T),\ (b,I,U)                   \tag{2}
$$
have signs $-,+,+,+$. Indeed for the old missing cell $(b,j,t)$ both incidence signs at $s$ are positive. Each of the two cells using $u$ has one negative incidence sign and the first has two positive signs. The transfer errors cost $o(n^4)$ choices of the original angle and $s$ since its two crossed cells each leave only $x$ to specify.

Fix the intermediate triple $(x,I,J)$. On all its incoming transfers in (2), $T,U$ are fixed by $x,I,J$, and so are **both** $a,b$ by the last two cells. Keep all eligible $s$ in this fibre. The original labels
$$
                  i=N_T s,\qquad j=N_U s
$$
are separately injective on the fibre. In particular $s$ and the triple recover the original angle. Put
$$
             R=\{r\in Z_1:g(a,r)\ne g(b,r)\}.
$$
This set is fixed throughout the fibre, even if it is different for each intermediate triple.

The difference between the numbers of pairs $(s,r)$ in the fibre times $R$ with two positive and with two negative original label signs is
$$
        \frac12\sum_{s,r}\big(h(N_T s,r)+h(N_U s,r)\big)=o(n^2)
$$
uniformly by the cut on $H$. There are at most $n^3$ fibres. The total double-positive count is $o(n^5)$ by the first part, charging at most $n$ auxiliary rows to any bad quadruple. The double-negative count is consequently $o(n^5)$ too. On the angles having at least $\eta n$ good auxiliary rows this costs $o_\eta(n^4)$ original quadruples. Send $\eta$ to zero to obtain (1). In particular no pointwise statement of cut control on a sparse fibre is needed.

Alternatively (1) strengthens the activation fraction on a fixed dense strip of the opposite symbol half from $5/8$ to $3/4$, by the same three successive shadow cuts as in block transpose §2. Thus for every such $D$ in their notation,
$$
  \mathbb E_{x,i,j}1_{\rm actual\ block\ angle}
                       (1/2-K_D(a,b))_+=o(1).
$$
This is a local conditional calculation. It is unnecessary for the exclusion of the prism endpoint.

## 2. Review of the strict moment step

[AUDIT] The second lift in block transpose §4 also works directly for $r\in Z_0$ when $G(x,r)=1$. On the moved angle with signs $-,+$ only $H(I,r)=1$ is needed. The map $s\mapsto I$ is injective on the row supply of each original angle. The cut estimate gives half of that supply in absolute mean over $r$, so the exceptional load stays negligible. The active-centre version is all that is needed for [strict prism §1](../strict-prism.md). In the opposite-label case the entry equality supplies $a=b$. In the same-label case use the first lift or the second lift, then multiply the two skew identities at the original labels. The relevant crossed entries at an occupied centre are actual.

In strict prism §2, for arcs $x\to y,x'\to y'$ of colour $i$ at $s$, the positive centre is $(x,P_s y')$ or $(x',P_s y)$ by the angle flip at $i$. Reversing which centre is tested reverses both comparisons, maintaining the same negative product. For a prescribed error either the centre and labels recover both arcs, or one remaining label recovers them from the skew error. Thus the active-square obstruction in [octahedron diamonds §§2–3](octahedron-diamonds.md) applies. It allows coincidences throughout, and every error in one paired arc has at most $n$ completions. Alternatively the common missing image argument in strict prism §3 is internal to one block. The transposition of ordered entries happens twice when comparing two inverse images, so the resulting pair has the same ordered entries. I found no gap in either final count.

[OPEN] A positive total moment alone does not give the second lift used here. If only some actual triangles have heavy roots one must prove coactivation at all four prescribed cells or find a different use for the partial transfers.

[DATA] [Finite checks](check_weighted_glue.py), seed 1157288, gave 10,360 inverse fibres and 154,264 row-test pairs with arbitrary masks and independently isotoped blocks. They tested the injective recovery and the difference of the two sign counts on the moving set. They do not prove existence of a positive fibre supply.
