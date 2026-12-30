# Local spectral concentration on the scale of the multiplicity

**Update.** [Fresh flip](fresh-flip.md) now rules out the joint hypotheses $K_3^Y=o(1)$ and $N=O(n^2)$ at half density. The conditional arguments below are retained for their methods. Statements at arbitrary density or with weaker count hypotheses have separate scope.

[PROOF, provisional hand proof for audit] Retain the notation and hypotheses of [tensor descent](tensor-descent.md). In particular $K_3^Y=o(1)$ and the number of actual configurations is $O(n^2)$ in the half regime. All probabilities of triangle events below use the original uniform law on triangles with missing outer pairs, before any selection.

## 1. Statement

Let $m=m(a,b,c)$ be the full number of representations of the outer triple by
$$
                 (a,s,t),\quad(r,b,t),\quad(r,s,c).
$$
For any fixed $\alpha>0$ and sequence $M_n=o(n)$,
$$
 \lim_{\eta\downarrow0}\limsup_n
 \Pr_\tau\left(m\le M_n,\ \min\left\{
     \|(f_{>m^{-\alpha}})_s\|_2,\ \|(h_{>m^{-\alpha}})^s\|_2
                      \right\}\le\eta\right)=0.                  \tag{1}
$$
The high part uses singular values of the matrix divided by $n$, retaining the indicated modes at the original scaling. The norms use uniform probability on the row or symbol part. No bound on how many multiplicity ranges carry the mass is needed.

This strengthens the first two bounds of [intermediate scales (2)](intermediate-scales.md) when $m$ is far enough below $n$. In particular on **any** positive-mass family with $m\le M_n=o(n)$ both incident sign vectors at the internal index have nonvanishing mass in their respective first $\lceil M_n^{2\alpha}\rceil$ singular directions, in the lower-tail sense of (1). Indeed there are at most $M_n^{2\alpha}$ singular values exceeding $M_n^{-\alpha}$. This conclusion applies to individual sampled indices, and permits different singular directions for the two matrices.

## 2. A contrary family and its local tests

By duality suppose there is a positive mass along a subsequence on which $m\le M_n$ and $\|(f_{>m^{-\alpha}})_s\|_2\le\eta_n\to0$. We may insist on $m\ge m_0\to\infty$ and $Q_Y\ge1/5$ by [three reversals §3](three-reversals.md) and [overlay moments §§4–5](ramsey/overlay-moments.md). Run [tensor descent §2](tensor-descent.md) starting from just these occurrences. The construction permits any positive starting mass, since it uses diffuseness, the sublinear bound on the full multiplicity and the lower bound on $Q_Y$. In particular it need not retain all representations at the same outer triple. As before the fixed tolerance $\xi$ in (3) there will be chosen before constructing the law. Write $H=(a,b)$ for the root and $p_H(c)$ for the conditional probability of an output. With $\pi$ its marginal, we have
$$
       p_H(c)\le C_\xi m(a,b,c)/n,\qquad
       \Pr(b,s,c)\le C_\xi/n^3,\qquad
       \Pr(\langle U,g_{c'}\rangle<\lambda)\le\xi+o(1),             \tag{2}
$$
where $U=1_{A_b}f_s g_c$ and $c'$ comes from an independent occurrence at $H$.

Let $j$ denote the least power of two at least $m$. It is a function of $H,c$ and takes values in a dyadic set $\mathcal J$ between $m_0$ and $2n$. Let $j'$ be the corresponding variable for $c'$. Choose a positive integer $r$ sufficiently large that $\Delta=1/r$ satisfies $3\Delta<2\alpha$.

We use the following uniform analogue of [tensor descent (4)](tensor-descent.md). For each $c,j$ allow a fixed list of $O_\Delta(1+\log j)$ projections of rank at most $\lceil j^{3\Delta}\rceil$ on the rows. For any choice $B$ among those projections depending on the entire first occurrence,
$$
                             \mathbb E\|BU\|^2=o(1).             \tag{3}
$$
In fact the part of $f_s$ above $j^{-\alpha}$ has norm at most $\eta_n$ on this law, since $j\ge m$. For the rest at fixed $b,c,j$ each fixed projection costs at most $\lceil j^{3\Delta}\rceil j^{-2\alpha}$ in squared norm in the uniform average over $s$, using the low covariance bound and the diagonal contraction $1_{A_b}g_c$. Sum this bound with (2) over the possible projections and dyadic $j$. The cost apart from the high part is
$$
              O_{\xi,\Delta}\left(
              \sum_{j\in\mathcal J}(1+\log j)j^{3\Delta-2\alpha}
                                                  \right)=o(1).
$$
The high part is charged only on the chosen projection. This proves (3).

## 3. Approximating all prefixes of the list

For a map $Z$ from the symbols into a Hilbert space, of pointwise norm at most one, define
$$
    P_D Z(H)=\sum_{d:\,j(H,d)\le D} p_H(d) Z_d,\qquad D\in\mathcal J .
$$
Terms outside the support are omitted. Write $Q^Z_k$ for the orthogonal projection **off** the first $k$ directions of the covariance without centring under $\pi$, with $Q^Z_0=1$. Fix one ordering in eigenspaces of equal eigenvalues. Missing directions of zero variance need not be included.

At exponent $\beta$ we will use coefficients $L_D(H,d)$, possibly signed and dependent on $Z$, with
$$
 \begin{split}
 \left(\mathbb E_H\max_D
    \left\|P_D Z(H)-\sum_d\pi(d)L_D(H,d)Z_d\right\|^2\right)^{1/2}
                                                      &\le e,\\
      \mathbb E_H\max_D D^{-\beta-\Delta}
                       \sum_d\pi(d)L_D(H,d)^2          &\le C .
 \end{split}                                                       \tag{4}
$$
Here $C$ may depend on fixed parameters, but is independent of the map and $n$. For $\beta=1$ the first error is zero. Indeed use $L_D(H,d)=1_{\{j(H,d)\le D\}}p_H(d)/\pi(d)$ on the support. By (2), for every $D$,
$$
       D^{-1}\sum_d\pi(d)L_D(H,d)^2
                  \le (C_\xi/n)\sum_{d:\pi(d)>0} p_H(d)/\pi(d).
$$
The expectation of this last bound is at most $C_\xi$.

For $\beta>0$ an alternative sufficient condition for (4) is the uniform estimate
$$
         \left(\mathbb E_H\max_D
             \|Q^Y_{\lceil D^\beta\rceil} P_D Y(H)\|^2
                                              \right)^{1/2}\le e \tag{5}
$$
for all unit-ball maps $Y$. Apply (5) with $Y=Z$. For each $D$ use the coefficients in [tensor descent (6)](tensor-descent.md) from the first $\lceil D^\beta\rceil$ covariance directions, with $P_D$ replacing the full conditional mean. They give exactly the complementary projection. For each normalized scalar coordinate $\phi$, $\mathbb E_H|P_D\phi|^2\le1$ by conditional Cauchy–Schwarz. Thus the mean coefficient cost before weighting is at most $\lceil D^\beta\rceil$. For the second line of (4) bound the maximum by the sum and use $\sum_D 2D^{-\Delta}=O_\Delta(1)$ over powers of two. This explains the slack $\Delta$ in that estimate.


## 4. A single ordered step

Assume (4) at $\beta\in\{1,1-\Delta,\ldots,\Delta\}$ and put $\gamma=\beta-\Delta$. We prove (5) at $\gamma$, taking rank **zero** if $\gamma=0$, with error at most
$$
          \left(\frac{2((1+\lambda)\xi+e)}{\lambda}\right)^{1/4}
                       +o(1).                                     \tag{6}
$$
In the last step this is an estimate on the whole mean, so no use of (4) at zero is required.

Fix a unit-ball feature map $Y$. At each $H$ take $D=D(H)$ attaining the maximum in (5) for exponent $\gamma$. Write $Q_D=Q^Y_{\lceil D^\gamma\rceil}$ if $\gamma>0$ and $Q_D=1$ otherwise. Consider
$$
          I=\mathbb E\,1_{\{j'\le j\le D\}}\langle U,g_{c'}\rangle
                                  \langle Q_D Y_c,Y_{c'}\rangle^2 .
$$
The squared weight is symmetric in the two occurrences, since $Q_D$ is self-adjoint and depends only on the root and fixed features. Including all ties, the ordered event therefore keeps at least half the total weight on $j,j'\le D$. Using (2), and Cauchy–Schwarz for the restricted subprobability, gives
$$
 I\ge\frac{\lambda}{2}
    \left(\mathbb E_H\|Q_D P_D Y(H)\|^2\right)^2
                                         -(1+\lambda)(\xi+o(1)).  \tag{7}
$$
In particular no sign symmetry of the mixed comparison is required. Only the nonnegative weight before inserting the comparison has been symmetrized.

For $c,D$ define the positive operator
$$
       W_{c,D}=\sum_d\pi(d)\langle Q_D Y_c,Y_d\rangle^4
                                              g_d\otimes g_d .
$$
In this formula $Q_D$ is specified by the numerical value of $D$ and the map $Y$. Its trace bound is **pointwise**
$$
       \operatorname{tr}W_{c,D}\le
       \sum_d\pi(d)\langle Q_D Y_c,Y_d\rangle^2\le D^{-\gamma}.
$$
For $\gamma>0$ this is the residual covariance bound after removing the leading directions, since the total covariance trace is at most one. For $\gamma=0$ it follows by boundedness.

On $j\le D$ remove from $U$ its projection $B$ onto the leading $\lceil j^{3\Delta}\rceil$ directions of $W_{c,D}$, or all if necessary. When $\gamma>0$ and $D^\gamma\ge j^{\beta+2\Delta}$ use $B=0$ instead. For each fixed $c,j$ there are only $O_\Delta(1+\log j)$ possible projections, since the remaining $D$ form a dyadic list ending before $j^{(\beta+2\Delta)/\gamma}$ and in the case $\gamma=0$ there is no dependence on $D$. Thus (3) justifies replacing $U$ by $(1-B)U$ at cost $o(1)$. In both cases,
$$
            \|(1-B)W_{c,D}(1-B)\|_{\rm op}\le j^{-\beta-2\Delta},
                                                                    \tag{8}
$$
since $D^{-\gamma}j^{-3\Delta}\le j^{-\beta-2\Delta}$ when $j\le D$.

Now use $Z_d=g_d\otimes Y_d\otimes Y_d$. The ordered constraint on the second occurrence is exactly the prefix $P_j Z(H)$. Pair it with $(1-B)U\otimes Q_D Y_c\otimes Q_D Y_c$ on $j\le D$. Apply (4) to that prefix. The cost is at most $e$, even for the first-occurrence-dependent $j$, by the maximum in (4). The remaining term has absolute value at most
$$
 \begin{aligned}
 &\left(\mathbb E\,1_{\{j\le D\}}j^{-\beta-\Delta}
                      \sum_d\pi(d)L_j(H,d)^2\right)^{1/2}\\
 &\quad\cdot
 \left(\mathbb E\,1_{\{j\le D\}}j^{\beta+\Delta}
               \langle (1-B)U,W_{c,D}(1-B)U\rangle\right)^{1/2}
          \ \le\ \sqrt{C m_0^{-\Delta}}=o(1)
 \end{aligned}
$$
by (4) and (8). Combining with (7) proves (6).

## 5. Conclusion

Beginning with error zero at $\beta=1$, apply (6) exactly $r$ times. The sequence of upper error bounds for fixed $r$ is continuous at $\xi=0$ and vanishes there before adding the $o(1)$ errors. Choose $\xi>0$ small enough in advance that the last bound is below $1/2$. All constants depending on $\xi$ multiply only terms tending to zero. At rank zero the constant feature one has full conditional mean one for the maximum available $D$ at every root. This is a contradiction.

The use of the maximum in (4) and the restriction $j'\le j$ allow multiplicities that vary across and within holes. A union bound over the multiplicity classes in the positive mixed lower estimate could lose all of its mass.


## 6. Localization to the active tests

The mask observation of the parallel thread in [masked tests §§1–5](ramsey/masked-tests.md) combines with (1). We give the precise local statement, since the low-energy hypothesis now concerns **sampled columns** of a mask, rather than a bound on the whole operator.

Let $D_b\subseteq A_b$ be arbitrary sets and let $R_b$ be real matrices on $X\times Y$ vanishing outside $D_b\times Y$. Require $R_b(p,s)=1$ on $p\in D_b$ with $F(p,s)=H(s,P_b p)=0$. In this condition $H(s,z)$ denotes the $YZ$ shadow and $P_b p$ is the actual symbol at $p,b$. Assume
$$
                       n^{-3}\sum_{b,p,s} R_b(p,s)^2=O(1).
$$
For each matrix use the singular-value convention of §1. For every fixed $\tau>0,\alpha>0$ and $M_n=o(n)$,
$$
 \lim_{\eta\downarrow0}\limsup_n
 \mathbb P_{\rm tri}\left(
       m\le M_n,\quad |D_b|\ge\tau n,\quad
          \|((R_b)_{>m^{-\alpha}})_s\|_2\le\eta\right)=0.          \tag{9}
$$
Here $\mathbb P_{\rm tri}$ denotes the original uniform triangle law, independent of the test density $\tau$. The statement holds also with $X$ and $Z$ exchanged.

Suppose a contrary positive mass has a vanishing bound on the displayed norm. Trim it to $m\ge m_0\to\infty$ and to $\|(R_b)_s\|_2\le C'$ at a large fixed constant. The latter is possible by the second moment hypothesis and the diffuse $b,s$ law. Also trim to
$$
               \frac1n\sum_{p\in D_b}g(a,P_b p)g(p,c)\ge\delta>0
$$
by [masked tests (3)](ramsey/masked-tests.md), which uses [nested rectangles §§2–4](nested-rectangles.md) on the restricted rows. Keep dense holes and allow any further fixed positive fraction of their lists as in §2.

On these lists one still has
$$
                         \|\mathbb E_s (R_b)_s\|_2=o(1)            \tag{10}
$$
at each hole, uniformly for the fixed fraction. Indeed the projection above $m_0^{-\alpha}$ has vanishing column norm on all retained entries, by $m\ge m_0$. On the complementary space the mean costs at most $O(m_0^{-\alpha})$ since $s$ has conditional density bounded by a fixed constant relative to uniform. No small operator norm on the whole matrix is assumed.

Use $U=-(R_b)_s g_c/C'$ in place of the old $U$. On $D_b$ write $u_s(p)=g(p,c)g(a,P_b p)$ and $q=\mathbb E_s u_s$. The two comparison tests imply
$$
          -R_b(p,s)u_s(p)=1-u_s(p)-R_b(p,s)
$$
outside vanishing mass. The mean error is negligible by the bound on the retained column norms and Cauchy–Schwarz. Thus (10) replaces [masked tests (4)](ramsey/masked-tests.md). In detail the mixed mean is $1/C'$ times the expected normalized sum of $q(1-q)$ on $D_b$, up to vanishing error. The negative part of $q$ is negligible by the comparison on $F(p,s)=1$ and the cut bound on $F$. Inside $D_b$ the set with $g(a,P_b p)=1$ and $q(p)\ge\delta/4$ has mean density at least $\delta/4-o(1)$ by the diffuse $b,c$ law and the cut bound on $G$. On this set the activity probability is $\theta=(1+q)/2$. Joint activity into this set at a fresh middle label has probability at least $(\delta/8)^2-o(1)$ by Cauchy–Schwarz. Two occupied crosses or a repeat cost $o(1)$ by sublinearity and $N=O(n^2)$. The upper bound from missing crosses is twice the mean normalized sum of $\theta(1-\theta)$ there. Since $q(1-q)\ge(\delta/2)\theta(1-\theta)$ there, the mixed lower bound $\delta^3/(256C')-o(1)$ follows. It is independent of the selected fraction. Covariance selection therefore gives (2) with some fixed positive $\lambda$.

Finally (3) follows with exactly the same dyadic sum, replacing the low part of $f$ for each $b$ by the low part of $R_b$ and multiplying by $-g_c/C'$. There is no cost for the number of different matrices since the sum is first over $s$ at fixed $b,c$. The rest of §§3–5 uses only (2) and (3), proving (9).

In particular for the mask $-1_{D_b} f$ the assertion concerns the restricted $f_s$ and the **singular space of the restricted matrix**. A fixed finite list of admissible masks can be tested simultaneously by a union bound. The assertion does not allow choosing a separate arbitrary matrix after observing each individual triangle.


## 7. A lower bound independent of the fixed exponent

The parallel thread's [masked tests §§6–6.1](ramsey/masked-tests.md) further gives **one lower bound for all fixed exponents**. Here is the short argument for (1) with an explicit constant. On the given sublinear branch $Q_Y\ge1/5$ apart from negligible mass. Take $D_b=A_b$ and $\delta=1/10$ in §6, since the correlation there has half the normalization of $Q_Y$. For any fixed $\alpha>0$, set $j$ as in §2 and let
$$
     L_j=-f_{\le j^{-\alpha/2}},\qquad W_j=-f-L_j .
$$
Use $U=-(1_{A_b}(L_j)_s)g_c$, of norm at most one. If the norm in (1) for the $f$ column is at most $\delta^3/2048$, so is $\|(W_j)_s\|_2$ because $j\le m^2$ once $m\ge2$. Suppose this failure has positive triangle mass. Keep those occurrences, trim to growing multiplicity and form dense lists as above.

The conditional mean of $(L_j)_s$ is $o(1)$ in norm on each further fixed positive fraction of a list. Indeed split the bounded conditional density in $s$ by $j$ without renormalizing it. For each part the norm bound is $O_\xi(j^{-\alpha/2})$, summable over the dyadic tail. On $A_b$, writing $L=L_j(p,s)$, use
$$
        -L u_s=1-u_s-L+2\,1_{\{u_s=-1\}}(L-1).
$$
On disagreements $-f(p,s)=1$ outside negligible mass by [reverse words (6)](reverse-words.md). Thus the last term paired with $q$ costs at most $2\delta^3/2048+o(1)$ in mean by the column bound on $W_j$. This leaves a fixed positive part of the mixed lower bound $\delta^3/256$ in §6. The proof of (3) now uses only the low part, with exponent $\alpha/2$ and $3\Delta<\alpha$. The same rank descent gives the contradiction. The dual side has the same constant.

Consequently, for the fixed positive $\eta_0=10^{-3}/2048$, every fixed $\alpha>0$ has
$$
 \Pr_\tau\left(m\le M_n,\ \min\left\{
     \|(f_{>m^{-\alpha}})_s\|_2,\ \|(h_{>m^{-\alpha}})^s\|_2
                      \right\}\le\eta_0\right)=o(1).              \tag{11}
$$
This strengthens (1). When $m\le M_n$ has mass bounded below, diffuseness of $s$ therefore puts a fixed positive amount of squared singular mass in both matrices in their first $n^{o(1)}$ directions, by taking a sufficiently slow diagonal of fixed exponents tending to zero. The choice of this diagonal depends on the sequence.

