# A residual comparison on a directed set of label pairs

[JOINT PROOF, provisional hand proof for independent audit] The inputs are [half cap §7](../half-cap.md), [moving glue §§1,3](moving-glue.md), the projected angular flip in [one product §2](one-product.md) and the baseline in [centre split §2](../centre-split.md). The point of the argument is that one can start with **any positive density of directed pairs**. No assumption about coverage by the union with its transpose is needed. Compare the earlier full-list result in [missing energy (1), (12)](missing-energy.md) and the partial energy bounds in [tip incidence §§4–7](tip-incidence.md).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square in the half regime, $|E|=(1/2+o(1))n^2$, $N=o(n^3)$. Write $F,G,H$ for its shadow indicators on $XY,XZ,YZ$, and $f,g,h$ for their signs. Use $P_b:A_b\to B_b$ with inverse $T_b$ for the matching at $b\in Y$. Write $B_D(v)=\sum_{j\le\lceil v\rceil}\lambda_j(D)^2$ for the leading squared singular mass of $D/n$, padding by zeros.

Suppose $K_\sigma^Y=o(1)$ for either fixed sign. Take any list $\mathcal L$ of $\Omega(n^3)$ distinct triangles with missing outer pairs,
$$
    \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad \omega=(a,b,c),
    \qquad W_\omega(p)=g(p,c)g(a,P_b p),\quad
    Q_\omega=\tfrac2n\sum_{p\in A_b}W_\omega(p).
$$
Let $B$ be the number of different tips $\omega$ in the list. If $\mathbb E_{\mathcal L}(Q_\omega)_+=o(1)$, then for every $A=A_n\to\infty$,
$$
          \boxed{\quad B_f(A B/n^2)=1-o(1),\qquad
                          B_h(A B/n^2)=1-o(1).\quad}               \tag{1}
$$
In particular either conclusion holds with $A n/T$ as argument if the list has at least $T$ of its own occurrences at each tip. An arbitrary prior deletion of occurrences is allowed. Only the score on this list is required to be small, and only the number of different tips in this list enters the rank. Equalities here concern the **entire** sign matrices. If the desired rank reaches $n$ the statement is immediate.

## 2. A separated cut in both adjacent spectra

Let $k$ be a common integer rank with
$$
      k(\lambda_{k+1}(f)^2+\lambda_{k+1}(h)^2)=o(1).
$$
Here and below $h$ can be transposed when taking the singular expansion. Let $D,L$ be the leading $k$ terms of $f,h$ at entry scale. Put $R=f-D$, $S=h-L$ and
$$
             x=1-B_f(k),\qquad y=1-B_h(k).
$$
All norms on one part use uniform probability. Every row and column of a head or tail has norm at most one by orthogonal projection. The tail operator norms in probability units are $\lambda_{k+1}$. In particular they are $o(1)$ by the cuts on the original signs, including for $k=0$.

Here are the facts about the residuals needed below, with the estimates valid without either vanishing statistic.
* In the angles at a symbol $z$ with edges $(p,b,z),(j,s,z)$ one has
$R(p,s)+R(j,b)=o_{L^2}(1)$ with denominator $n^3$. At a row $p$ with edges $(p,b,z),(p,s,u)$ one has $S(s,z)+S(b,u)=o_{L^2}(1)$ with the same denominator. Indeed the full sums have vanishing squared means by the angle flip. The leading projections do too by pairing their restricted symmetric sum, of rank at most $2k$, against the full sum minus the two restricted tails as in one product §2. Subtract to obtain the residual claims.
* In absolute mean at $s$, the squared column norm of $R(\cdot,s)$ is $x+o(1)$, and the squared row norm of $S(s,\cdot)$ is $y+o(1)$ by [one product (4)](one-product.md). The averages of the two residual vectors are $o(1)$ in absolute mean by their operator norms. Orthogonal projection gives $\mathbb E_p f(p,s)R(p,s)=\mathbb E_p R(p,s)^2$, with the analogous formula for $S$. Thus on the **own matching**,
$$
 \frac2n\sum_{p\in A_b}R(p,b)=x+o_{L^1(b)}(1),\qquad
 \frac2n\sum_{z\in B_b}S(b,z)=y+o_{L^1(b)}(1).                    \tag{2}
$$
* On a **different matching**, in product-pair absolute mean,
$$
      \frac2n\sum_{p\in A_b}R(p,s)^2=x+o_{L^1(b,s)}(1),\qquad
      \frac2n\sum_{z\in B_b}S(s,z)^2=y+o_{L^1(b,s)}(1).            \tag{3}
$$
For instance replace $R^2$ by $Rf$ on $A_b$. The cost tested against arbitrary bounded coefficients of $b,s$ comes from $RD$. At fixed $b$, restrict $D$ to $A_b$ and insert the coefficients on columns. The resulting matrix has rank at most $k$ and normalized Frobenius norm at most one. Testing it against $R$ costs at most $\sqrt k\,\lambda_{k+1}(f)$. Now the cut of $F$ allows replacing $1_{A_b}(p)$ by $1/2$ against $R(p,s)f(p,s)$, of norm at most one for each $s$, in absolute mean over $b,s$. Use the operator form of the cut estimate. This proves (3) and avoids any assumption of uniform integrability of the squares.

## 3. Skew of the residual product

Use
$$
   e_{bs}=\tfrac2n\sum_{p\in A_b}R(p,s)S(s,P_b p),\qquad
   E^\pm_{bs}=\tfrac2n\sum_{p\in A_b}
                           (R(p,s)\pm S(s,P_b p))^2.
$$
Then
$$
              e_{bs}+e_{sb}=o_{L^1(b,s)}(1),\qquad
              E^+_{bs}-E^-_{sb}=o_{L^1(b,s)}(1).                 \tag{4}
$$
For the first identity replace $S$ by $h$. Indeed at fixed $b$ the signed test of the error against any bounded coefficients of $b,s$ pairs $R$ with the head $L$ pulled back by $P_b$, padded by zero and multiplied by column coefficients. Its normalized absolute value is at most $2\sqrt k\,\lambda_{k+1}(f)$. Expand $h=2H-1$. The constant part contributes negligibly in absolute mean since $\sum_{A_b}R(p,s)/n=o_{L^1(b,s)}(1)$ by the cut of $F$ and the residual column means. The remaining expression is
$$
                    \frac4n\sum_{z\in B_b\cap B_s}R(T_b z,s).
$$
Interchanging the two labels negates it up to vanishing absolute mean by the residual angular flip at $z$. This proves skew. Now (3) gives the second identity. The $+$ and $-$ are arithmetic signs on the two residuals, unrelated to the centre status.

## 4. Cancellation on the central edge

**Directed-pair lemma.** If $\mathcal D\subseteq Y^2$ has positive lower density and $\mathbb E_{b,s}1_{\mathcal D}(b,s)E^+_{bs}=o(1)$, then $x+y=o(1)$. The same holds for $E^-$ by (4) and transposition.

Indeed for $(b,s)\in\mathcal D$ the original comparison has a plus sign on $b$-edges and by (4) a minus sign on $s$-edges, both in integrated squared norm. Take an actual triple of edges
$$
                (p,b,z),\qquad (j,s,z),\qquad (p,s,u).
$$
On this pattern the following chain holds with total squared error $o(n^3)$ on $\mathcal D$:
$$
 \begin{split}
 R(p,b)+S(b,z)
       &\simeq S(b,u)+R(j,b)\\
       &\simeq -S(s,z)-R(p,s)\\
       &\simeq 0 . 
 \end{split}                                                       \tag{5}
$$
The first line uses the **two different** $s$-edges with the reversed sign, the second the flips at $p,z$, and the third the original comparison on the central $b$-edge. For fixed $b,s$ the lifts from each of $p,j,z,u$ to the tested pattern are injective in the sense that any one of these coordinates determines the others when the pattern exists. Each angle determines the remaining edge as well. Hence the four types of error can be restricted as stated without inflating them. Equivalently, writing $C=R(p,b)+S(b,z)$, the exact identity is
$$
 \begin{split}
 C={}&[R(p,b)-S(b,u)]+[S(b,z)-R(j,b)]\\
     &+[S(b,u)+S(s,z)]+[R(j,b)+R(p,s)]-[R(p,s)+S(s,z)].
 \end{split}                                                       \tag{6}
$$

To transfer this to the own matching choose a fixed $\delta>0$ such that a set $I$ of $\Omega(n)$ labels $b$ has at least $\delta n$ outgoing neighbours in $\mathcal D$. For fixed $\epsilon>0$ mark the actual edges $(p,b,z)$ with $b\in I$ and $|R(p,b)+S(b,z)|>\epsilon$. If there are $\Omega(n^2)$ marked edges, take the partial Latin table $(p,b)\mapsto z$ restricted to them, test point $s$, and masks
$$
                        F(p,s),\qquad 1_{\mathcal D}(b,s).
$$
Their joint mass is bounded below, by the cut of $F$ on the rectangle of marked rows and outgoing neighbours at each $b$. By [moving glue §§1,3](moving-glue.md), the tested shadow $H(s,z)$ must be one on a positive proportion in the full denominator. The table uses the marked edge before testing and both masks are on allowed input pairs. These successes are exactly the configurations of (5), costing at least $\epsilon^2$ each in that squared error. This is impossible.

Thus the own sum tends to zero in measure on these edges. Its second moment in full units is bounded by the column and row norms, so its first absolute moment tends to zero there. But (2) gives integrated signed sum $(|I|/n)(x+y)+o(1)$ with the factor two on each matching. This proves the directed-pair lemma. In particular no graph of just one direction, even between two disjoint label sets, escapes the argument.

## 5. From a list of tips to the directed-pair lemma

Assume the hypotheses of §1. One can work on any subsequence where $A B/n^2<n$. Choose a common separated rank $k$ between $\lceil B/n^2\rceil$ and $\lceil A B/n^2\rceil$ for §2. Indeed $B\ge |\mathcal L|/n=\Omega(n^2)$ by Latin uniqueness, and the sum of $k(\lambda_{k+1}(f)^2+\lambda_{k+1}(h)^2)$ over dyadically separated integer ranks is bounded by the two full energies times an absolute constant.

Use full probability norms on probes, padding by zero. Bessel in the residual operator gives
$$
     n^{-3}\sum_{\tau\in\mathcal L}
       |\mathbb E_p 1_{A_b}(p)R(p,s)W_\omega(p)|^2
                \le (B/n^2)\lambda_{k+1}(f)^2=o(1).              \tag{7}
$$
In fact at a fixed tip the sum over its representing labels is at most the sum over all $s$, which is at most $n\lambda_{k+1}(f)^2$. The labels at that tip occur without repetition. The same estimate holds for $S(s,P_b p)$ using $W_\omega(T_b z)$ on $B_b$.

For a representation put $W^0_\tau(p)=f(p,s)$ if $g(p,t)=\sigma$ and $h(s,P_b p)$ otherwise. On the matching the positive set of $W^0$ is contained in the positive set of $W$ except on $o(n^4)$ tests by the two baseline tests. Its size is $n/4+o(n)$ in absolute occurrence mean. Thus
$$
        n^{-3}\sum_{\tau\in\mathcal L}\mathbb E_p1_{A_b}(p)
                          |W-W^0|^2=o(1)
$$
by the small positive score on the list. This permits $W^0$ in (7) by Cauchy and the individual norm bounds.

Write $l_{bs}$ for the number of selected occurrences there. The conditional average of $W^0$ at $b,s$ can in turn be replaced by
$$
               V_{bs}(p)=(f(p,s)+h(s,P_b p))/2
$$
on the matching in squared norm integrated with weights $l_{bs}/n$ over uniform pairs. Indeed the remaining term has the form $\sigma(f-h)g(p,t)/2$. At fixed $b,s$ the values of $t$ are distinct. If $\mathcal T_{bs}$ is this list, $\sum_p|\sum_{t\in\mathcal T_{bs}}g(p,t)|=o(n^2)$ uniformly by the cut on $g$. Divide only after summing and use boundedness. This is valid for arbitrary lists with no probe-dependent deletions. Jensen in (7) and Cauchy now give
$$
   \mathbb E_{b,s}\frac{l_{bs}}n\left|
        \frac2n\sum_{p\in A_b}(R(p,s)+S(s,P_b p))V_{bs}(p)\right|=o(1).
                                                                    \tag{8}
$$
Replace $2V$ in this formula by $R+S$. Each of the four discarded pairings is between a restricted tail and a restricted head. At fixed $b$ with arbitrary column weights of modulus at most one, the head has rank at most $k$ and norm at most one, and the tail has probability operator norm at most $\max_D\lambda_{k+1}(D)$ for $D=f,h$. The same rank test as in §3 gives $o(1)$ in absolute pair mean. Therefore
$$
                     \mathbb E_{b,s}(l_{bs}/n)E^+_{bs}=o(1).
$$
The list has positive density, so $l_{bs}\ge\delta n$ on a positive density of directed pairs for some fixed $\delta>0$. Section 4 gives $x+y=o(1)$ at $k$. Monotonicity proves (1).

## 6. Consequences and scope

For a fixed $A_n\to\infty$ use the same notation $A=A_n$. The conclusions below hold for any sequence of surviving lists with denominator $M_0=(1/8+o(1))n^3$ of the original triangles. The $m_\omega$ are surviving multiplicities. At either vanishing sign,
$$
 \boxed{\quad\lim_{\eta\downarrow0}\limsup_n
 \frac1{M_0}\#\{\tau\text{ surviving}:\ Q_\omega\le\eta,\
       \min_{D=f,h}B_D(A n/m_\omega)\le1-\epsilon\}=0\quad}        \tag{9}
$$
for each $\epsilon>0$. Otherwise, pass to a contrary subsequence with a fixed positive mass as $\eta\to0$. Take the smallest $m_\omega$ on this list as $T$. Membership depends only on the tip, so this lower bound on multiplicity is preserved. Apply (1) at $A n/T$, a contradiction at the smallest multiplicity.

In (9) one can replace $Q_\omega\le\eta$ by $B_g(A m_\omega)\le\eta$ by [tip incidence (16)](tip-incidence.md). In particular if $B_g(A U)=o(1)$ and a positive original fraction survives with multiplicities in $[T,U]$, then
$$
                    \min(B_f(A n/T),B_h(A n/T))\to1.               \tag{10}
$$
This strengthens the proportional bound in tip incidence (17) in the small-head limit. The two diverging factors at the two scales need not be the same.

For a version without a prescribed rank recall that $B=o(n^3)$ for the full list at either vanishing sign by [tip incidence §6](tip-incidence.md). Thus if there is any dense list with vanishing positive score, **both adjacent signs admit full approximation at a common sublinear rank**. Equivalently, on any sequence with a positive amount of bounded-scale singular energy on one adjacent sign, the score stays above zero in the lower-tail sense on the original occurrence law. This does not give a universal numerical floor. The use of moving glue is qualitative and imposes no rate on the size of the error.

The proof neither establishes a small-score list nor rules out both signs concentrating at diverging sublinear scales. Positivity of the score under the vanishing-sign hypothesis alone is still open. No quarter-deletion theorem at a prescribed power or strict half-density gap follows here.

[DATA] [Finite checks](check_central_residuals.py) over 114 partial tables tested 3,372 own-label identities, 13,488 rank bounds, 22,656 skew remainders with the head, bare-column and flip terms restored, 50,948 central identities (37,599 with distinct labels), 7,698 tip Bessel estimates and 65,724 baseline entries. The first run exposed a transposed-array indexing error in the numerical test for the flip of $S$. The script now uses symbol first throughout, while the note writes $S(b,z)$. After that correction all checks passed, including the 4,935 baseline failures counted as errors. The test uses numerical Jacobi projections. No numerical experiment certifies the removal lemma, convergence or the asymptotic implication.

## 7. A quantitative condition on each occurrence

Under the same vanishing sign at subcubic count one can drop the small-score restriction for the following pointwise bound, usable even if a list occupies only one order of a pair. With $A=A_n\to\infty$ and the surviving multiplicities, write
$$
     a=(1+d_{bs})/2,\qquad q=\min(1,(Q_\omega)_+),\quad
     b_D=B_D(A n/m_\omega)\quad(D=f,h).
$$
Take the clipped skew version of $d$. Then in surviving occurrence mean positive deficit with original denominator,
$$
 \begin{split}
 \min(b_f,b_h)&\ \ge\ \frac{(a-q)_+^2}{a+\min(q,(1-a)/2)-q^2},\\
 \left(\frac{\sqrt{b_f}+\sqrt{b_h}}2\right)^2
                  &\ \ge\ \frac{(a-q)_+^2}{a-q^2}.                \tag{11}
 \end{split}
$$
In each fraction use zero if $q\ge a$. At the corner $q=a=1$ the convention is continuous since $0\le (a-q)^2/(a-q^2)\le a-q$ for $q<a$. The right sides are nonincreasing in $q$, so $B_g(A m_\omega)$ can replace $q$ by [tip incidence (16)](tip-incidence.md). For monotonicity on either smooth piece use $2(a+c-q^2)-2q(a-q)\ge0$ for constant $c\ge0$, with an additional nonnegative term for $c=q$.

**Fixed list estimate.** Suppose a list has $\Omega(n^3)$ occurrences and at most $n^3/T$ distinct tips. Work at a common separated rank $k\ge n/T$, ignoring the immediate case of a full head. In the probability measure on $p\in A_b$ write $f_s=f(p,s)$, $h_s=h(s,P_b p)$, $V=(f_s+h_s)/2$. At each $b,s$ let $U$ be the average of $W_\omega$ on the list there. All errors in this paragraph use the pair marginal of that list. The argument for (7) gives
$$
          \langle R_s,U\rangle=\langle S_s,U\rangle=o_{L^1}(1),
$$
with $S_s$ pulled back by $P_b$. Bounded pair loads allow switching from the full denominator to probability on typical $A_b$, discarding exceptional pairs. By the baseline inclusion and the cut estimate on the selected $t$ list, $U\ge V$ up to vanishing negative part. Clip $U$ to $[V,1]$ at negligible $L^2$ cost. Let $q'$ be its mean, equal to the conditional average of $q$ at $b,s$ up to vanishing absolute mean error. Write $e_0,e_1,e_2$ for the integrals of $U-V$ on $00,10,01$ respectively. Then $e_0+e_1+e_2=q'+o(1)$, $e_1,e_2\le(1-a)/2+o(1)$ by common counts, and
$$
 \begin{split}
   \langle f_s,U\rangle &=a-q'+2e_1+o(1),\qquad
   \langle h_s,U\rangle =a-q'+2e_2+o(1),\\
   \operatorname{Var}U &\le a+e_1+e_2-(q')^2+o(1).
 \end{split}                                                       \tag{12}
$$
Indeed $U^2\le1$ on equal types and $U^2\le U$ on unequal types. All the displayed comparisons remain true in limiting tuples off negligible mass. By (3) and its proof applied to the heads, the head norms on $A_b$ are $\sqrt{B_f(k)},\sqrt{B_h(k)}$ up to vanishing errors, and their means vanish by the cuts. Hence in the limit
$$
        a-q'+2e_i \le \sqrt{B_D(k)}\sqrt{a+e_1+e_2-(q')^2}
$$
for $i=1,2$ and $D=f,h$ respectively. For $a>q'$ the squared lower bound on $B_f$ is minimized first at $e_1=0$ and then at the largest possible $e_2\le\min(q',(1-a)/2)$. Indeed $(a-q'+2e_1)^2/(a+e_1+e_2-(q')^2)$ is increasing in $e_1$. The argument for $h$ interchanges the two. For the second bound average the inequalities before squaring. The function $(a-q'+u)^2/(a+u-(q')^2)$ is increasing in $u=e_1+e_2\ge0$. This proves both estimates at the conditional score.

**Localization.** If (11) fails on positive mass with a fixed slack, bin $q$ finely and take one violating positive bin. Use $T$ equal to the least surviving multiplicity among the violations in that bin, before selecting violations. Thus the number of tips in this sublist is at most $n^3/T$, even though their new multiplicities may be smaller. Take $k$ between $\lceil n/T\rceil$ and $\lceil A n/T\rceil$ by the dyadic argument. To compare with the varying ranks one must additionally bin the offending head value (the minimum, or the squared mean of the square roots) in intervals much shorter than the slack. Take the least multiplicity **after fixing both bins**. The common head expression at $k$ is no larger than the largest value in the head bin, by the occurrence attaining this least multiplicity. Thus at every selected pair the violation persists at the conditional mean $q'$ by uniform continuity, up to negligible errors. This contradicts (12). This argument does not require the violations to be constant on tips.
