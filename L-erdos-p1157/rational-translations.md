# Rational translations by pair and triple walks

[PROOF, provisional, independent audit needed] This extends [paired specialization](paired-specialization.md) to rational functions, including poles at the zero-letter boundary. The proof here uses no specialization at that boundary. It gives a separate route to the count for polynomial offsets. Its conclusion on the structured coordinates is approximate. The specialization argument gives exact algebraic tests in the polynomial case.

## 1. Statement

Use the hypotheses and notation for (1) of paired specialization. In a basis of the internal $\mathbb F_p$-vector space $A$ take
$$
          b_j(x,y)=\operatorname{Tr}_{F/\mathbb F_p}
                          \frac{f_j(x,y)}{H(x,y)},                 \tag{1}
$$
where $F=\mathbb F_q$, $f_j,H$ are polynomials of total degree at most $d$, $H$ is nonzero, and $d,p,P,Q$ are fixed. Allow arbitrary translations at exceptional base cells with $H=0$. There is no bound on $\dim_{\mathbb F_p} A$. Then every fixed positive density set has $\Omega((m|A|)^3)$ ordered boxes on exactly seven vertices, $m=q-1$. The implied constant depends only on the density and fixed parameters. The common bounded-degree denominator matters for the subspace argument of §6.

We continue to use the local ten-letter geometric inputs of [fixed exponents](fixed-exponents.md), including the two separate inertia elements and the exceptional-word dimension bound. No claim is made for arbitrary translations.

## 2. Two unweighted bipartite walks

For $t=2,3$ use the two parts consisting respectively of ordered $t$-tuples of base rows and of base columns whose entries have pairwise ratios outside $\mu_D$, $D=Q/P-1$. Denote them by $X_t,Y_t$. The matchings $H_s$ of the twisted table preserve these exclusions by deck equivariance. Use uniform probability on each part. Put
$$
       (M_t h)(x_1,\ldots,x_t)
            =\mathbb E_s h(H_s x_1,\ldots,H_s x_t).
$$
For each of these two operators we have
$$
    \operatorname{tr}(M_t M_t^*)^5=1+O(q^{-1/2}),\qquad
    \|M_t|_{\mathbf 1^\perp}\|=O(q^{-1/20}).                      \tag{2}
$$
All operator traces here are ordinary traces of the indicated powers. Indeed the trace uses $t$ tracks of the **same** orientation. At a generic ten-letter word the ordered lifts in different projective blocks form a single orbit. By [twisted pairs §4](twisted-pairs.md), arbitrary block permutations and all zero-sum deck translations occur in one orientation while fixing the other. The degree is at least $Q>3$, so a spare block absorbs the shift. The row exclusions detect precisely these unrelated tracks by §3 there. For the nondominant contributions the exceptional locus has dimension at most five, with at most one dimension per track, giving $5+t<10$. Off that locus all fibres are finite. The same bounded-complexity point count as in fixed exponents §2 gives (2). The proof works in either starting orientation.

For $M=M_2$ we also have
$$
     \operatorname{tr}(MM^*)^2=O(1),\qquad
     \operatorname{tr}(MM^*)^4=1+O(q^{-1/5}).                     \tag{3}
$$
For row pairs $a,b$ the number of common column-pair neighbours is bounded by $Q^2$ for linearly independent $a,b$, by the invertible adjacent equations in twisted pairs §1. If $b=\lambda a$ with $\lambda\notin\mathbb F_P$, those equations force both linear forms $a_1 y-a_2 y'$ and $a_1^P y^Q-a_2^P(y')^Q$ to vanish, contradicting unrelatedness. For the at most $P-1$ remaining $b$ per $a$ use the degree $m$. Summing squared codegrees and dividing by $m^4$ proves the first assertion. Apply the fourth power of the nonconstant norm in (2) to this fourth moment to obtain the eighth moment. No shorter-word geometric estimate is needed.

## 3. Extracting a single pair without a boundary assumption

Write $k$ for the algebraic closure of the constant field and $\wp(h)=h^p-h$. Use the four-track top component of the original base trace. Every edge of each track is generic on its base plane, by projection onto that single cycle, so (1) has a well-defined rational interpretation there before applying the trace to $\mathbb F_p$. For four possibly different rational functions $C_a$ of the form $f/H$, let
$$
                 \Phi=\sum_{a=1}^4\pm\Psi_{C_a}(U_a)
$$
be the signed alternating sum of [paired specialization §2](paired-specialization.md). Suppose $\Phi$ belongs to the image of $\wp$ in this geometric function field. For every $C=C_a$ we claim
$$
                  \Psi_C(U)-\Psi_C(U')\in\wp(k(\text{pair}))      \tag{4}
$$
for the unrelated pair in its orientation, with original vertex coordinates.

Apply the subtraction argument in paired specialization §2, up to and including the root in the joint separable splitting field $L$ after taking $P$th powers. In particular for **all** ordered unrelated lifts $U,V$ choose a root $h_{UV}\in L$ of
$$
                   \wp(h_{UV})=(\Psi_C(U)-\Psi_C(V))^P.
$$
The choices differ only by constants in $\mathbb F_p$. On the stabilizer of the two indicated lifts, the translation character of the root kills the kernel of the action on all projective sheets, since the kernel has order prime to $p$. As in that note, modulo this kernel the stabilizer is generated by separate transpositions of unused blocks in the same orientation and arbitrary blocks in the other. These transpositions have order-two representatives.

For odd $p$ this suffices. For $p=2$ we give a different argument since the functions could have poles at the branch image. For any one such representative $\gamma$ choose a third lift $W$ from a fresh block, also fixed by $\gamma$. In this orientation the degree is at least $Q\ge8$, so even avoiding the two exchanged blocks leaves room. The group contains a three-cycle on the three chosen blocks sending $U$ to $V$, $V$ to $W$, $W$ to $U$, fixing all other lifts. This is obtained by composing two of the swaps with prescribed deck matchings in twisted pairs §4. It commutes with $\gamma$ since the supports are disjoint. Conjugation by this three-cycle shows that $\gamma$ translates $h_{UV},h_{VW},h_{WU}$ by the same element of $\mathbb F_2$. Their sum is constant by the three equations. Hence three times that element is zero and the element is zero. This removes any need to evaluate the functions at a branch point.

Thus each root descends to its pair of lifted sheets. Pass to the original coordinates and remove the $P$th power modulo $\wp$ as in paired specialization. This proves (4).

## 4. A nearly maximal weighted pair trace

For a single rational function $C$ in (4), set $a(x,y)=\operatorname{Tr}_{F/\mathbb F_p} C(x,y)$ off the exceptional cells, with arbitrary $\mathbb F_p$ values on them. Write $\chi$ for a faithful character of $\mathbb F_p$. Form the weighted operator on pairs
$$
 (R h)(x,X)=\mathbb E_s
     \chi(a(x,H_s x)-a(X,H_s X))\,h(H_s x,H_s X).
$$
Then
$$
          \operatorname{tr}(RR^*)^5=1+O(q^{-1/2}),\qquad
                       \|R\|\ge1-O(q^{-1/5}).                    \tag{5}
$$
For (4) in the opposite starting orientation one may start the trace on columns or cyclically rotate the walk by one edge, reversing the overall sign.

Here is the arithmetic detail. On the smooth integral open of the pair model in paired specialization §3 restrict to nonzero actual vertices and letters and invert the finitely many denominators. A root $h$ in (4) is regular there by normality. The difference between its coefficientwise $q$-Frobenius conjugate and itself is in $\mathbb F_p$, since the equation is defined over $F$. Thus at every rational point of this open the field trace of the right-hand phase is the same constant in $\mathbb F_p$, by $h(P)^q-h(P)$. The complement in the return count contributes $O(q^9)$ by the fixed-complexity argument of (2). For the adjacent invertibilities use twisted pairs §3, and for the denominators use the generic plane projections. There is no degree cost for the chosen root. Consequently the weighted trace has modulus $1+O(q^{-1/2})$ and is real nonnegative by positivity. This proves its first estimate.

By entrywise domination of the length-eight return count, $\operatorname{tr}(RR^*)^4\le\operatorname{tr}(MM^*)^4$. Divide the tenth moment by this eighth-moment upper bound to obtain the norm bound in (5). A large tenth trace by itself would not imply it.

## 5. From a pair phase to a vertex sum

The following step is purely finite and applies on other bases satisfying the pair and triple gaps. In normalized squared error, (5) gives unit vectors $f$ on row pairs and $g$ on column pairs with
$$
        \mathbb E_{\rm pair\ edge}|f-\chi(a_1-a_2)g|^2
                         =O(\epsilon),\qquad \epsilon=q^{-1/5}.
$$
Here a pair edge means a uniform row pair and one uniform common base letter, and $a_i=a(x_i,H_s x_i)$. The graph has uniform marginals. By the reverse triangle inequality the same bound holds between $|f|$ and $|g|$. Whenever the second singular value of a bipartite walk is at most $1/2$, the mean squared difference across edges of two functions dominates half the sum of their variances and the squared difference of their means. This follows by centring both and bounding the cross term. Thus both moduli have variance $O(\epsilon)$ and are within $O(\epsilon)$ in squared error of one by their unit norms. Normalize pointwise to phases, with arbitrary phases at zeros. The edge error remains $O(\epsilon)$.

Taking $p$th powers of the phases now gives two functions with squared edge difference $O_p(\epsilon)$, since $\chi^p=1$. They are both close in squared error to a common unit constant. Divide the original phases by a common $p$th root of this constant and round to the nearest $p$th root of unity. This incurs $O_p(\epsilon)$ squared cost since distance to those roots is bounded by a fixed multiple of the error after taking powers. By separation of the roots there are functions $U,V$ with values in $\mathbb F_p$ such that
$$
       a_1-a_2=U(x_1,x_2)-V(y_1,y_2)
                    \quad\text{except on }O_p(\epsilon)
                    \text{ of the pair edges}.                    \tag{6}
$$

Now sample a triple edge as in (2). Each ordered projection to two slots is a pair edge because every class of related elements has the same size. Thus the functions
$$
       U(x_1,x_2)+U(x_2,x_3)-U(x_1,x_3),\qquad
       V(y_1,y_2)+V(y_2,y_3)-V(y_1,y_3)
$$
agree on all but $O_p(\epsilon)$ of the triple edges. The triple gap applied to their characters shows both are constant with the same value off $O_p(\epsilon)$ of their respective vertex triples. Indeed the edge variance inequality makes both unit-valued characters close to one common constant, and rounding uses the fixed separation. Subtract that value from both $U,V$. Extend arbitrarily on related pairs. Passing to independent triples loses $O(D/m)$ in probability. Fixing a good third row and independently a good third column now gives
$$
       U(x,X)=u(x)-u(X),\qquad V(y,Y)=v(y)-v(Y)
$$
apart from $O_p(\epsilon+D/m)$ of the respective pairs. For example take $u(x)=U(x,x_3)$ at the chosen third row. Substitution in (6) shows that at a uniform symbol $s$ the function $a(x,H_s x)-u(x)+v(H_s x)$ agrees at two independent rows except with average probability $O_p(\epsilon+D/m)$. A most frequent value $w(s)$ disagrees no more often. We have proved
$$
                  a(x,y)=u(x)-v(y)+w(\sigma(x,y))                 \tag{7}
$$
off $O_{P,Q,d}(q^{-1/5})$ of the base cells.

## 6. Simultaneous splitting and the remaining Fourier sectors

Set the offsets on $H=0$ temporarily to zero. This changes $O_d(q)$ base cells. For each $\xi\in A^*$ let $C_\xi$ be the corresponding $\mathbb F_p$-linear combination of $f_j/H$. Take $N$ to be the subspace of those $\xi$ satisfying (4) in one specified orientation. Both orientations give the same condition by rotating the pair cycle by one step, with a possible sign. The image of $\xi\mapsto C_\xi$ has dimension at most $k_0\binom{d+2}{2}$ over $\mathbb F_p$, where $q=p^{k_0}$. Choose a basis of $N$ containing a basis of the kernel of this map. All the kernel coordinates vanish identically. For the other $O_d(\log q)$ basis elements of $N$, (7) holds simultaneously off $O_{P,Q,d}(q^{-1/5}\log q)$ of all base cells, by a union bound. This argument needs no bound on the number of original coordinates.

Complete the dual basis to split the internal coordinates. On the $N$ coordinates translate the inputs and output by the three functions in (7), with the corresponding signs. Off the exceptional base cells these coordinates become the unshifted additive table. On the complementary coordinates every nonzero surviving Fourier sector has some $C_\xi$ failing (4). Therefore by §3 the combined four-track phase is **not** a $\wp$-image over the geometric function field. Restrict to the open of nonzero denominators, losing $O_{P,Q,d}(q^9)$ return tuples as before. Apply the Artin–Schreier point count in [paired specialization §6](paired-specialization.md). For each sector the normalized tenth trace is $O_{P,Q,d}(q^{-1/2})$, giving the $O_{P,Q,d}(q^{-1/20})$ norm off constants on the good set, including the zero sector there by the base theorem. This works also when no complementary coordinates remain.

Finally delete the exceptional base cells from the original marks. This costs $o(1)$ in normalized density. All surviving marks now occur in the direct product of the complementary lift and the additive table after relabellings. Its positive-density count follows by one-part counting for the complementary lift and [extension counting §6](extension-counting.md), using [abelian steps §1](abelian-steps.md) for the additive factor. Every box of these marks transfers back, and projection to the original base removes only $o(n^3)$ boxes with coincident diagonal letters as in twisted translations §5. This proves §1.
