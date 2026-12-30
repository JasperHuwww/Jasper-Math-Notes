# Recovering every fixed product from the two ends of the same matching

[PROOF, provisional hand proof] The inputs are [missing paths (2)](missing-paths.md),
[mixed output charge (4)](ramsey/mixed-output-charge.md) and the weighted
incidence construction of [tip incidence §§1–4](ramsey/tip-incidence.md).
The latter gives a positive fraction of energy for mixed products. Here
under an additional product cut condition, the full list gives **all**
the energy at every fixed degree, on one label space. Without that
condition we obtain the simultaneous residual equation (5) and the
weighted test (7). The two orientations must be used together. The key
additional test is the actual $11$ event in each slot.

## 1. Statement

Use the half regime with $N=O(n^2)$ and assume
$$
             K_-^Y+|Q_*|=o(1).
$$
Use all triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with missing outer
pairs at $\omega=(a,b,c)$. Their count is $M_0=(1/8+o(1))n^3$.
Let $B$ be the number of distinct tips. For a list after arbitrary
occurrence deletion write $B'$ for its number of tips and $\delta$ for
the fraction of the original occurrences deleted. Let $U=X\sqcup Z$
with the uniform measure on its $2n$ points. For a label $s\in Y$ set
$$
  A_s(p)=F(p,s),\quad A_s(z)=H(s,z),\qquad D_s=2A_s-1.
$$
Here $A_s$ denotes a zero-one function. Write the row domain of a
matching as $\operatorname{dom}P_b$. On products sample the coordinates
independently with replacement. All norms use probability measures.

For the quantitative bound at all degrees assume also
$$
 \mathfrak c=\mathbb E_s \left\|
      F(p,s) f(p,b)h(b,P_s p)
                     \right\|_{\square(p,b)}=o(1),                 \tag{C}
$$
using signed tests of modulus at most one with full probability
denominators. This is the product cut at the **output** part $Y$.
In particular it follows from the same small missing-centre and
small score assumptions on **either** other output, by
[missing paths (1)](missing-paths.md). It is not the product cut
at one of the inputs in the original hypotheses.

For $t_0>0$ the label projection $\Pi$ in §2 below satisfies
$$
 \operatorname{rank}\Pi\le 169 B'/(t_0 n^2),\qquad
 \|(1-\Pi)A^{\otimes k}\|_2^2
  \le (4/\sqrt6)^{4k/3}
     \left(\sqrt{13\delta/8}+\sqrt{t_0/8}\right)^{2/3}
            +o_k(1) .                                             \tag{1}
$$
In this display $0<t_0\le 1$, possibly varying. Each matrix has row
at $s$ given by the indicated tensor of the **one** vector there.
The projection is the same at all degrees $k\ge1$ and is chosen
before the probes. The errors tend to zero uniformly in the chosen
deletion for each fixed $k$.

In particular, for any deletion of $o(n^3)$ occurrences and any
$C_n\to\infty$, one common space of rank at most
$1+\lceil C_n B'/n^2\rceil$ captures $1-o(1)$ of the squared norm
of **every** fixed tensor
$$
        f(\cdot,s)^{\otimes i}\otimes h(s,\cdot)^{\otimes j}.       \tag{2}
$$
Add the constant, expand the signs and restrict the slots of $U$
to the specified sides. This last restriction costs at most $2^{i+j}$
in squared error. The same applies to products of prescribed incidence
bits and their complements. By [tip incidence §1](ramsey/tip-incidence.md)
$B'\le B=o(n^3)$, so the common rank can be $o(n)$ by taking $C_n$
slowly growing. The claim with small error is for deletion tending
to zero. At fixed positive deletion (1) can become vacuous.

**Continuation.** [Paired probe kernel](paired-probe-kernel.md)
proves qualitative (2) for $i+j\le2$ without (C) under the same
full-list hypotheses with $\delta=o(1)$. The two coupling identities
used in that argument alone fail to imply the corresponding cubic
pairing.

## 2. A positive operator on probe tuples

This section does not require (C).

For $p\in\operatorname{dom}P_b$ put $z=P_b p$. Let
$$
        (S_b v)(p)=\tfrac12(v(p)+v(z))
$$
and set it to zero elsewhere. The map is a contraction from $L^2(U)$
to $L^2(X)$. Its adjoint copies a value to both endpoints of the
matching and is zero on unmatched points. With $S_{b,k}=S_b^{\otimes k}$
write
$$
          \mathcal L_k=\mathbb E_b S_{b,k}^*S_{b,k}.
$$
It acts only on probe coordinates, so it commutes with every label
projection. The same $b$ is used in all slots.

At a tip define $Z_\omega$ on $U$ by placing
$$
             \tfrac12(1+g(p,c)g(a,P_b p))
$$
at both endpoints of each $b$-edge, zero elsewhere. Let $k_{bs}$
be the original number of occurrences at $(b,s)$. Put
$w_{bs}=\min(13,n/k_{bs})$ for nonempty pairs and zero at empty ones.
Writing $d_{bs}=2\mathbb E_p F(p,b)f(p,s)h(s,P_b p)$ with the usual
zero padding, the earlier estimates give
$$
 k_{bs}/n=(1+d_{bs})/8+o_{L^1}(1),\qquad
                (|d_{bs}|-1/3)_+=o_{L^1}(1).                     \tag{3}
$$
In particular $w_{bs}k_{bs}/n=1+o_{L^1}(1)$, including empty pairs.

The full-list predictor satisfies
$$
  \widehat A_k(s)=n^{-2}\sum_{\tau:\,s} w_{bs} Z_\omega^{\otimes k}
              =\mathcal L_k A_s^{\otimes k}+o_{L^2(s,U^k)}(1).      \tag{4}
$$
Indeed, by missing paths (2) we can replace the positive indicator
at the row $p$ of an edge by
$$
       (S_b A_s)(p)
        +\tfrac12 g(p,t)\big(H(s,P_b p)-F(p,s)\big)
$$
in absolute mean over occurrences and $p$. Copy this value to the
symbol end as well. The error in the product costs at most the sum
of $k$ single errors, since all values are in $[0,1]$. At fixed $b,s$
the remaining sum over occurrences runs over a subset of $t$ with
no repetitions, by the key $b,s,t$. Expand. In each term with a
nonempty set of $g$ factors fix all probe rows except one of those
factors. The absolute mean over the free row of the $t$ sum divided
by $n$ is bounded by the signed cut norm of $g$, since all the other
$t$ weights are bounded by one. This remains true on copying to
either side by the matching. It is important that the other probes
are independently sampled. This argument includes all coincidences.
The empty term gives (4) by (3). The predictor lies in $[0,1]$
pointwise, so absolute mean convergence suffices.

On the retained list put $m_\omega$ equal to its own multiplicity
and let $u_\omega(s)=w_{bs}$ on retained incidences, zero otherwise.
A fixed $s$ occurs at most once at a given tip. Use
$$
 J'= n^{-2}\sum_{\omega:m_\omega>0}u_\omega u_\omega^\top/m_\omega,
                  \qquad \Pi=1_{(t_0,\infty)}(J').
$$
The rank bound follows from the trace. Form $\widehat A'_k$ as in
(4) on the retained list. Then
$$
 \|(1-\Pi)\widehat A'_k\|_2^2\le t_0 M_0/n^3,\qquad
       \|\widehat A'_k-\widehat A_k\|_2^2\le 13\delta M_0/n^3.
$$
For the first inequality use the ordinary matrix with columns
$u_\omega/(n\sqrt{m_\omega})$. Its product with its transpose is
$J'$, and at each probe tuple the input vector has coordinates
$\sqrt{m_\omega} Z_\omega^{\otimes k}/n$, of squared Euclidean norm
at most $M_0/n^2$. The extra $1/n$ comes from the label norm.
For the second use the absolute error, since deletion decreases an
entry in $[0,1]$. With $R=(1-\Pi)A^{\otimes k}$ and
$\Delta=\sqrt{13\delta/8}+\sqrt{t_0/8}$ we obtain
$$
    \mathbb E_b\|S_{b,k}R\|_2^2
       =\langle R,\mathcal L_k R\rangle
       \le \|R\|_2(\Delta+o_k(1)).                                \tag{5}
$$
In particular there is no need to assert a separate small error
for each of the $2^k$ individual summands of the lift.

## 3. Testing all slots at two occupied ends

Define
$$
 J_{bs}(p)= F(p,b)F(p,s)H(s,P_b p),\qquad
                        L_{bs}=S_b^*J_{bs}.
$$
The following tensor identity uses (C), the half-regime cuts and
flips. It uses no centre or multiplicity assumption.
$$
               \mathbb E_b L_{bs}^{\otimes k}
                 =4^{-k}A_s^{\otimes k}+o_{L^2(s,U^k)}(1).         \tag{6}
$$
For the row end, on $F(p,b)F(p,s)=1$ the angular flip at $p$ gives
$H(s,P_b p)=1-H(b,P_s p)$ off $o(n^3)$ triples. Consequently, in
absolute mean over $s$, the $U$ by $Y$ matrix
$L_{bs}(u)-A_s(u)/4$, in $u,b$, has cut norm $o(1)$. In detail on
the row side the only nonlinear term left to test is
$F(p,s) f(p,b) h(b,P_s p)$. Its cut bound needs a separate
argument. In fact on $F(p,s)=1$ the row expression is
$$
       \tfrac14(1+f(p,b)-h(b,P_s p)-f(p,b)h(b,P_s p)).
$$
The two linear terms use the individual cuts and injectivity of $P_s$.
The product is precisely the one controlled by (C). On the symbol
end, reindex by $z=P_s p$ on the active set. The expression is
$\tfrac14(1-f(p,b)+h(b,z)-f(p,b)h(b,z))$. In particular the product
terms **do not cancel**. In the tensor product telescope the $k$
replacements, fixing every probe except the one being replaced.
All the other factors are tests of $b$ at fixed $s$ and fixed other
probes. Take absolute values after the $b$ average and then use the
cut bound. This proves (6) in $L^1$, hence in $L^2$ by boundedness.

Here is the weighted test, without (C):
$$
 \left|\left\langle R,\mathbb E_b L_{bs}^{\otimes k}\right\rangle\right|^2
       \le (6^{-k}+o_k(1))\|R\|_2(\Delta+o_k(1)).                  \tag{7}
$$
This follows by adjunction and Cauchy from (5), since
$\|J_{bs}\|_2^2=(1+d_{bs})/8+o_{L^1}(1)$ by the two linear cuts and
hence $\mathbb E_{bs}\|J_{bs}^{\otimes k}\|_2^2\le6^{-k}+o(1)$
by (3). Under (C) the pairing on the left before squaring equals
$4^{-k}\|R\|_2^2+o_k(1)$ by orthogonality and (6). This gives
$\|R\|_2^4\le(16/6)^k\|R\|_2\Delta+o_k(1)$ and proves (1), including
the case where the residual tends to zero.

For $k=1$ the mean identity (6) holds without (C), since
$\mathbb E_b F(p,b)H(s,P_b p)=\mathbb E_z G(p,z)H(s,z)$, and
likewise at the other end. This averaging does not directly give
the assertion for two slots using a common $b$.

## 4. A quantitative alternative when the product cut is retained

Without (C), the same telescoping gives
$$
   \|\mathbb E_b L_{bs}^{\otimes k}-4^{-k}A_s^{\otimes k}\|_2^2
                         \le k\mathfrak c/4+o_k(1).                \tag{8}
$$
For example if $\delta,t_0\to0$, then
$$
       \|R\|_2^2\le 16^k k\mathfrak c/4+o_k(1).
$$
Indeed use Cauchy for the pairing of $R$ with the difference in
(8), then (7). Thus failure at fixed degree on any sublinear rank
dominating the incidence trace by a divergent factor forces an
output product cut bounded away from zero. By missing paths (1)
on either other output $D\in\{X,Z\}$ that same cut satisfies
$\mathfrak c\le16Q_*^D+256K_-^D+o(1)$. These statements remain
conditional on the original small-score missing hypothesis at $Y$.

## 5. Arbitrary dense sublists and separated singular ranks

There is a second, localized form. It only requires $N=o(n^3)$.
Take **either** $K_\sigma^Y=o(1)$ and any list $\mathcal L$ of
$\Omega(n^3)$ occurrences on which the average of $(Q_\omega)_+$
tends to zero. Write $B'$ for its own number of tips and put
$$
          \rho_{bs}=n^{-1}\#\{\tau\in\mathcal L\text{ at } b,s\},
          \qquad d_s=\mathbb E_b\rho_{bs}.
$$
We now use the singular truncation idea of
[central residuals §5](ramsey/central-residuals.md), in the space of
all tuple orientations at once. For any fixed $k$ write $C_s=A_s^{\otimes k}$,
let $P$ be its leading $r$-space on the **probe** side, including any
choice at ties, and put $R_s=C_s-PC_s$. Use singular values in
probability normalization and set $\ell=\lambda_{r+1}(C)$. For clarity
$P$ acts on probe functions, so the coefficient matrix of the residual
in ordinary row notation is $C(I-P)$ in uniform coordinates.

We have
$$
 \boxed{\quad
   \mathbb E_{bs}\rho_{bs}\|S_{b,k}R_s\|_2^2
       \le \sqrt{B'/n^2}\,\ell+\sqrt r\,\ell+o_k(1).
       \quad}                                                     \tag{9}
$$
Neither (3) nor (C) is needed here. In particular this also works on
a directed restriction in $(b,s)$. Each $\|R_s\|_2\le1$ and
$\langle R_s,C_s\rangle=\|R_s\|_2^2$ by orthogonal projection.

To see (9), Bessel at each tip gives
$$
   n^{-3}\sum_{\tau\in\mathcal L}
       |\langle R_s,Z_\omega^{\otimes k}\rangle|^2
        \le (B'/n^2)\ell^2 .
$$
Indeed, the sum over labels at one tip is at most $n\ell^2$ since
$\|Z_\omega^{\otimes k}\|\le1$. In the mean pairing replace the
test by $S_{b,k}^*S_{b,k}C_s$, just as in (4), now with no inverse
weights. For either sign the positive baseline is contained in the
positive set up to negligible exceptions and has size $n/4+o(n)$
in occurrence mean by [centre split §2](centre-split.md).
The small positive score on the list suffices for replacing the
positive indicator. For the other sign the coefficient of $g(p,t)$
is reversed. At fixed $b,s$, restrict to the chosen subset of $t$,
using full denominator $n$ and boundedness to upgrade the cut error
to a squared error before pairing against $R_s$. Thus
$\mathbb E_{bs}\rho_{bs}\langle S_{b,k}R_s,S_{b,k}C_s\rangle$
is at most the first term on the right of (9) plus $o(1)$.
Subtract the pairing with the head. For fixed $b$ the matrix with
rows $\rho_{bs}S_{b,k}^*S_{b,k}PC_s$ has rank at most $r$ and norm
at most one in probability Hilbert–Schmidt units. Its nuclear
norm is at most $\sqrt r$. This proves (9).

If (C) holds, then for every $L_n\to\infty$ the leading probe
space at rank $\lceil L_n B'/n^2\rceil$ satisfies
$$
             \boxed{\quad\mathbb E_s d_s\|R_s\|_2^2=o(1).\quad}    \tag{10}
$$
Indeed, the proof of (6) works with the extra bounded factor
$\rho_{bs}$ inside the average, giving $4^{-k} d_s C_s$ on the
right. Choose a separated rank between $\lceil B'/n^2\rceil$
and the requested one, with $r\ell^2=o(1)$ by summing over
dyadic ranks, or stop at full rank. Here $B'\gg n^2$ since a
tip has at most $n$ representations. Then (9) tends to zero.
Test against $J_{bs}^{\otimes k}$ in this weighted mean and
use the weighted (6). The result is (10) at the separated rank.
Extending the probe space only decreases each squared distance.
The rank with a tie can be handled by extending its chosen ordered
singular basis backwards to the separated rank.

For (10) it even suffices to have (C) locally with the cut restricted
at each $s$ to the $b$ indices where $\rho_{bs}>0$. The conclusion
uses the actual distribution of $s$ in the list. We have not proved
full approximation on unused labels for product degrees. For degree
one the stronger global conclusion of central residuals needs no (C).

## 6. Consequences on the actual label vectors

Extend probe approximants at degrees $0,\ldots,k$ to the product
space $U^k$ by ignoring unused coordinates. By expanding the signs,
(10) puts $D_s^{\otimes k}$ within vanishing mean squared distance
in the list law of a common space of dimension at most
$1+(2^k-1)\lceil L_n B'/n^2\rceil$. For the mixed sign products (2)
restrict the corresponding slots to the specified parts. The same
holds if one asks for the finitely many products at once by summing
their dimensions. If the list density is bounded below and the label
law is uniform up to constant factors on a subset, this gives full
energy on that subset. For arbitrary lists an explicit weight on
labels is necessary in this argument.

Here is a size consequence independent of the entropy of the tip
law. In the hypotheses of §5 including (C), write
$v_*=n/(1+N/n^2)$. Then for **every** fixed $j>0$,
$$
             \frac{B'}{n^2(\log v_*)^j}\longrightarrow\infty .    \tag{11}
$$
Indeed on $\Omega(n)$ labels $s$ the value $d_s$ is bounded below
by a positive constant, the matching size is at least $0.45n$ and
the above approximation error at any one fixed degree is $o(1)$
individually after trimming. Two such labels whose $D$ vectors have
distance $<1/4$ in $L^2(U)$ have fewer than $n/32$ differing bits
over the two parts together. At each common row of the matchings,
both opposite symbol incidences are present except at most the
size of the symmetric difference on symbols, by injectivity.
There are at least $0.4n$ such double positives for that pair.
Each gives a four-set by completing the two crosses, with bounded
overcount over all labels and rows. Hence the number of close
distinct pairs is $O(N/n)$. Taking an independent set in this
graph gives $\Omega(v_*)$ separated signs, by the degree bound
on average.

For integer $k>j$ the sign packing bound in
[entropy powers §1](ramsey/entropy-powers.md) now gives dimension
$\Omega_k((\log v_*)^k)$ on those signs. The vanishing errors apply
to the separated subset because of the individual trimming.
Take $L_n=(\log v_*)^{(k-j)/2}$ and use the dimension upper bound.
This proves (11). Consequently no positive fraction of this list
can have own multiplicity at least $c n/(\log v_*)^j$ for fixed
$c>0$. Apply (11) to that fraction, selected by whole tips. This
last logarithmic-scale consequence is not meant to improve the
power exclusions with additional restrictions in
[signed erasures](ramsey/signed-erasures.md).

[DATA] [Exact checks](code/check_codex_tip_tensor_lift.py) include
562 tips, 101 with multiple representations, 19,124 angular
expansions at both ends, 1,440 adjunction tests, 240 weighted
projection comparisons and 2,161 product expansions, including
1,282 with repeated indices. The finite tests retain the baseline
and angular defects. They do not prove any asymptotic cut estimate.
