# Weighting a failed prism by the multiplicity at its tip

[PROOF, provisional hand proof] The finite estimate in §1 uses the **old** arms of the prism. The new feature in §2 is that this weight can be used in the one-plane spectral argument by choosing sublists of the same incidences. The conclusion counts host extensions of a retained prism. Only the six prism cells need obey any extra marks.

## 1. Two capacities for the same failed record

Use the arbitrary partial Latin table and retained triangles at three original holes of [prism failure §§1–2](prism-failure.md). Thus the first triangle consists of $(a,j,t),(i,b,t),(i,j,c)$ at $\omega=(a,b,c)$, with multiplicity $m=m(\omega)$ in the retained list. A record is an ordered pair of distinct triangles at $\omega$. Use the single ordered test $ij'$ on $XY$. Call a hit a failure if neither other plane is active and both $az,bz$ are absent, where $e=(i,j',z)$. A hit outside these failures gives a covered exact eight-set and a covered exact seven-set, with bounded multiplicity in either count. A failure is only failure of the indicated tests.

Write $D_X(p),D_Y(p)$ for the numbers of negative partners of cell $p$ at its $X,Y$ vertices. A negative angle has both opposite pairs absent. Put
$$
     C(p)=\sqrt{D_X(p)D_Y(p)},\qquad
     C=\sum_{p\in E}C(p)\le\sqrt{B_XB_Y}\le(B_X+B_Y)/2 ,
$$
where $B_X,B_Y$ count ordered negative angles in the host. For a first triangle $\tau$ let $p(\tau)=(i,b,t)$ be its arm at $b$. For a second triangle $\tau'$ let $q(\tau')=(a,j',u)$ be its arm at $a$, with $u=t'$. Use arbitrary nonnegative weights $w_\omega$ and define
$$
     H_p(w)=\sum_{\tau:p(\tau)=p} (m(\omega)-1)w_\omega^2 .
$$
Define $H'_q$ with the other arm. Then
$$
 \boxed{\quad
     \sum_{\rm failures} w_\omega
       \le \min\left(\sum_{p\in E}C(p)\sqrt{H_p(w)},
                      \sum_{q\in E}C(q)\sqrt{H'_q(w)}\right).
       \quad}                                                     \tag{1}
$$
In fact the first bound allows a weight depending on the entire record if the summand in $H_p$ is replaced by the sum of squared weights over the possible second triangles. The second bound uses the reversed conditioning.

To prove (1), fix $p=(i,b,t)$. A failed record gives a negative partner $e$ at $i$ and a negative partner $(i',b,u)$ at $b$. These two choices recover $j',u$, then $a$ at $j',u$, $j$ at $a,t$ and $c$ at $i,j$. Thus the number of failures with this arm is at most $C(p)^2$. The sum of their squared weights is at most $H_p(w)$ **on the original retained list**. Apply Cauchy at this arm and sum. For $q$ use the partners $(a,j,t)$ and $e$, as in [prism failure (2)](prism-failure.md).

There are at most $n$ choices of $\tau$ at any fixed $p$, since $j$ recovers $a,c$ and the whole triangle. At $q$ use $i'$ instead. In particular
$$
     \sum_{\rm failures}\frac1{\sqrt{m-1}}\le\sqrt n\, C,\qquad
     \#\{\text{failures}\}\le \min\left\{
       \sqrt{n\max m}\ C,\ C^{2/3}\left(n\sum m^3\right)^{1/3}\right\}.       \tag{2}
$$
There is no term at $m=1$ in the first sum. For the last bound put $S_p=H_p(1)$. Then $\sum S_p^2\le n\sum m(m-1)^2$. Sum the estimates $\min(C(p)^2,S_p)\le C(p)^{2/3} S_p^{2/3}$ by Hölder. The same proof allows replacement of $n$ by the maximum number of retained incidences using a fixed first arm. Using the second arm instead gives a further choice of this maximum.

## 2. Carrying tip weights through the spectral test

For $0\le w_\omega\le1$ put
$$
    W_w=\sum w_\omega m^2,\qquad
    T_w=\sum\sqrt{w_\omega}\,m,\qquad
    M_w=W_w/n^3,\quad P_w=T_w/n^3 .
$$
Suppose $M_w\to\infty$ and that on the possible internal product in $XY$ the shadow $F$ satisfies [prism spectral (7)](prism-spectral.md) at $M_w,P_w$. Explicitly for a fixed $\rho>0$ and each fixed $c>0$ it suffices to have
$$
         F\ge\rho+S+T,\qquad
       \|S\|_{\rm op}\le cW_w/T_w,\qquad
       \|T\|_F^2=O_c(W_w/n^2)                                    \tag{3}
$$
in ordinary matrix norms. In particular $f=2F-1$ on the whole plane with $D_4(f)=\sum_j\sigma_j(f/n)^4=O(M_w^3/(n^3P_w^2))$ suffices for $\rho=1/2$.

Along any subsequence with $A_8=o(W_w)$ one must have
$$
 \left(\frac{3\rho}{4}-o(1)\right)W_w
    \le \sum_{\rm failures}w_\omega
    \le \min\left(\sum_p C(p)\sqrt{H_p(w)},\sum_q C(q)\sqrt{H'_q(w)}\right).
                                                                    \tag{4}
$$
Here $A_k$ uses the original list and counts unordered sets of $k$ cells on exactly $k+3$ vertices containing a record, with each cell in a loose triangle. If $A_7=o(W_w)$ the hypotheses themselves give a contradiction.

Indeed, at each tip keep $r=\lfloor\sqrt{w_\omega}\,m\rfloor$ of its incidences so as to minimize the number of ordered hits there. A uniform choice would retain each such hit with probability
$r(r-1)/(m(m-1))\le w_\omega$ when $m\ge2$. The total actual hit count on the chosen sublist is therefore at most the weighted original one. Its first moment in counts is at most $T_w$ and its squared sum lies between $W_w-2T_w$ and $W_w$. Since $T_w\le n^3=o(W_w)$, (3) holds on this sublist with the same $\rho$ by using $c/2$ for the original approximation.

On either failure subsequence only $o(W_w)$ sublist records have two active planes, by the exact-span constructions. Apply [prism spectral §§2, 4, 6](prism-spectral.md) to the sublist. For the ordered $XY$ test only the rectangle from type $X$ to type $Y$ at each tip is excluded. Its area is at most $r^2/4$. Thus at least $(3\rho/4-o(1))W_w$ ordered hits remain after dropping diagonals. Each hit already gives a seven-set. For eight, the original successful hits, even before weighting, number $o(W_w)$ by bounded description multiplicity. This proves (4). In particular all these comparisons use the same host and no change of the original multiplicity in (1).

A strict asymptotic upper bound below $3\rho/4$ on the right of (4) divided by $W_w$ gives both $A_7,A_8=\Omega(W_w)$. The selection is only a way to prove a lower bound. It does not impose a hereditary hypothesis on the negative angles of a new host.

## 3. A moment between the first and second

Let the list be nonempty and write
$$
   T=\sum m,\quad P=T/n^3,\quad J=\sum m^{3/2},\quad
   L=(J/T)^2,\quad W_* = J^2/T=TL,\quad W=\sum m^2 .
$$
Thus $1\le L\le n$ and $W_*\le W$ by Cauchy. Suppose $PL\to\infty$ and that (3) holds with $W_*,T$ in place of $W_w,T_w$. If
$$
                 \limsup\frac{\sqrt n\,C}{J}<\frac{3\rho}{4},
                                                                    \tag{5}
$$
then $A_7,A_8=\Omega(W_*)$. One can replace $\sqrt n$ by the square root of the maximum first-arm incidence count as in §1.

Indeed for fixed $0<\theta<1$ take $w_\omega=\min(1,\theta\sqrt{L/m})$ at nonempty tips. Since $x-x^2\le1/4$ on $[0,1]$,
$$
     \theta(1-\theta/4) W_*\le W_w\le \theta W_*,
       \qquad T_w\le T.                                           \tag{6}
$$
For the lower bound average $\min(m/L,\theta\sqrt{m/L})$ with weights $m/T$ and use $\mathbb E\sqrt{m/L}=1$. The difference from $\theta\sqrt{m/L}$ is at most $\theta^2/4$. Thus (3) transfers for each fixed $\theta$, adjusting $c$ by a fixed factor. By (1) the upper bound for failures in (4) is at most $\theta\sqrt{nL}\, C$. Choose $\theta$ sufficiently small in (5) to contradict (4). Seven also follows as in §2.

An alternative direct use of (2) at $w=1$ gives the **full** $\Omega(W)$ bound under (3) at $W,T$ and $C^2 n\sum m^3=o(W^3)$. For instance if $\sum m^3=O(W^2/T)$ it suffices to have $C=o(\sqrt{WT/n})$. The distinction between $W$ and $W_*$ matters for a small population of very large tips.

## 4. A single sign and a four-cell count

Assume $P$ is bounded below, $L\to\infty$, and on the whole $XY$ plane
$$
      D_4(f)=O((L/n)^3),\qquad
      \limsup\frac{(N+3I_6)\sqrt n}{J}<\frac34 .                 \tag{7}
$$
Here $N$ counts four-cell sets on at most seven vertices and $I_6$ counts those on six. Then $A_7,A_8=\Omega(W_*)$. In particular $\limsup N\sqrt n/J<3/16$ suffices for the count condition. The proof uses the earlier [prism failure (5)](prism-failure.md) for a concentration alternative and to avoid a tail assumption. The constant in (7) is a sufficient one.

First the total ordered positive-angle counts satisfy
$$
                    n^3(p_X+p_Y)/2\le N+3I_6 .                   \tag{8}
$$
A positive angle and its two completions have four distinct cells. If the two new points at the pivot part differ, the two completing cells are disjoint, and the original angle is the unique pair each of whose members meets all three other cells. There are at most two ordered descriptions across all pivots. If the new points agree the cells form an intercalate, with four ordered descriptions for each pivot part. Conversely any four cells on six vertices are an intercalate, since each part must have at least two vertices by linearity and the three two-point parts are then fully matched. This gives (8).

Put $r=L/n$. If $r$ stays bounded below on a subsequence then $W=\Omega(n^4)$, and [prism failure (5)](prism-failure.md) applies directly. On a contrary subsequence assume $r\to0$. A failure for seven is already excluded by [prism spectral §1](prism-spectral.md) on the full list, since $W/n^3\ge PL$. Suppose $A_8=o(W_*)$. From (7), $N=O(n^3\sqrt r)$. Necessarily
$$
                          W=o(n^4 r^{2/3}).                      \tag{9}
$$
Otherwise on a further subsequence $N=O(W^{3/4})$, and $D_4(f)=O((W/n^4)^3)$ as before, contradicting prism failure (5).

By [shadow transfer (3)](shadow-transfer.md), $|\nu|,|D|\le\|f/n\|_{\rm op}=O(r^{3/4})$. Use (8), discard the nonnegative variances and bound the diagonal by $n^2$. This gives
$$
               C\le(B_X+B_Y)/2\le N+3I_6+o(J/\sqrt n),
                   \qquad v_Z=O(\sqrt r).                         \tag{10}
$$
Here $J/\sqrt n=P n^3\sqrt r$ and $v_Z=\mathbb E_t(2d(t)/n-1)^2$. The variance bound follows from the same scalar identity at $X$ and $B_X\ge0$.

For a cell $p=(i,b,t)$ the number of eligible first arms is at most the common label count
$$
       \sum_j F(i,j)H(j,t)
             =\tfrac12 d(t)+\tfrac12\sum_j f(i,j)H(j,t).
$$
For fixed $\epsilon>0$ this is at most $(1/4+\epsilon)n$ off $O_\epsilon(n^2\sqrt r)$ cells. Indeed the signed term divided by $n$ has mean square over $i,t$ at most $\|f/n\|_{\rm op}^2=O(r^{3/2})$, and use $v_Z$ for the other term. The pair $i,t$ specifies the cell.

Delete from the incidence list those triangles whose first-arm cell is exceptional. At most $O_\epsilon(n^3\sqrt r)$ incidences are lost. If $m'$ denotes the new multiplicity, then
$$
    0\le J-\sum (m')^{3/2}
      \le \tfrac32\sum (m-m')\sqrt m
      \le \tfrac32\sqrt{\left(\sum (m-m')\right)W}=o_\epsilon(J).
$$
The last step uses (9), since $1/2+2/3>1$. Thus $T',J',L',W_*'$ are each asymptotic to the original values. No angles or host cells were deleted. Apply §3 to the trimmed list with $\rho=1/2$, using $D_4(f)=O((L'/n)^3)$ and $P'$ bounded below. By (10) the left side of (5) with the improved arm count is at most
$$
         \sqrt{1/4+\epsilon}\ \limsup (N+3I_6)\sqrt n/J .
$$
Choose $\epsilon$ fixed sufficiently small to make this less than $3/8$. This proves (7). The trimming step cannot simply appeal to a small exceptional **unweighted** first moment without controlling its effect on $J$.

## 5. From centre comparisons to the three-halves moment

Return to the notation of [centre split §1](../centre-split.md) with **output $Y$**, controlled plane $XZ$, sign $g=2G-1$ and $d=D_4(g)$. Thus §§1–4 are used with $Y,Z$ interchanged. Assume the subcubic half setting there. Suppose for some fixed $\zeta>0$ the retained list, of multiplicity $m$ at the original holes, satisfies
$$
      n^{-3}\sum_\omega m(\omega) Q_D(\omega)\ge\zeta-o(1),
      \qquad Q_D(a,b,c)=\frac2n\sum_{(p,b,z)\in D}g(p,c)g(a,z),      \tag{11}
$$
where $D\subseteq E$ is any fixed probe mask for the instance, possibly the entire host. The triangle list need not coincide with that mask. Then $P=\Omega(1)$ and
$$
                \frac{J\sqrt d}{n^3}\ge\zeta^{3/2}/\sqrt2-o(1).
                                                                    \tag{12}
$$

To verify the constant, trim the probe mask to vertices of degree at most $(1/2+o(1))n$ on all three parts using degree concentration in the original host. This deletes $o(n^2)$ probe cells. At fixed $b$ there are at most $n^2$ occurrences, since $i,j$ and $b$ determine the triangle. Thus the loss in (11) is $o(1)$. Write $U_b$ for the trimmed matching matrix from $X$ to $Z$ in row-column order and $\widehat Q$ for the resulting array. Then $|\widehat Q|\le1+o(1)$ uniformly, and
$$
     \sum_{a,b,c}\widehat Q(a,b,c)^2
                  =\frac4{n^2}\sum_b\|gU_b^\top g\|_F^2
                  \le(2+o(1))n^3d .                              \tag{13}
$$
Indeed, for each $b$ the squared norm inside the sum is the sum over ordered pairs of cells $(p,b,z),(p',b,z')$ of
$(gg^\top)_{pp'}(g^\top g)_{zz'}$. Apply Cauchy over all these pairs including equal cells. Each ordered row pair occurs at most $(1/2+o(1))n$ times, and the same holds for each ordered symbol pair. Each Gram matrix has squared Frobenius norm $n^4d$. This proves (13). In particular one may halve the squared-sum coefficient of [centre split (3a)](../centre-split.md) **after** trimming for bounded linear statistics as here. The original matrix has not been approximated on the relative scale $d$.

Hölder gives
$$
  (\zeta-o(1))n^3\le\sum_\omega m\widehat Q
       \le J^{2/3}\left(\sum_\omega|\widehat Q|^3\right)^{1/3}.
$$
Use (13) and the uniform bound to obtain (12). In particular $L\gg_\zeta 1/d$. If
$$
  d=O(n^{-3/4}),\qquad
  \limsup (N+3I_6)\sqrt d/n^{5/2}
                      <3\zeta^{3/2}/(4\sqrt2),                    \tag{14}
$$
then $d=O((L/n)^3)$ and (7) holds. Consequently
$$
                 \min(A_7,A_8)\gg W_*\gg n^3/d.
                                                                    \tag{15}
$$
Here the two lower bounds mean $A_k\gg W_*$ and $W_*\gg n^3/d$. They do not give $A_k\gg W$ without a comparison of moments or other input. The older [prism failure (5)](prism-failure.md) can still give $A_k\gg W$ at smaller four-cell counts.

**Conditional applications.** Assume $K_+^Y=o(1)$, with the half hypotheses as above.

* For the full list and probes take $\zeta=1/24$ by [centre split (1)](../centre-split.md).
* Fix any set of labels $S\subseteq Y$ of density at least $s>0$. Keep any fraction at least $p_0>1/2$ of the triangles with **both** their labels in $S$. Use the actual multiplicities of this retained list. By [cycle surplus (4)](cycle-surplus.md) the full probe mask gives (11) with
$$
        \zeta=s^3\max\{(2p_0-1)^2,3p_0-2\}/24 .
$$
  This includes arbitrary deletion of up to a quarter of triangle occurrences with $S=Y$, for which $\zeta=1/96$. The deletions can depend on the host. There is no claim that the new edges or every triangle inside the final set survived an occurrence deletion.
* For **any** dense edge subfamily $D$, take all triangles inside it at the three original holes. The penultimate display of [centre split §7](../centre-split.md) gives (11) for some $\zeta$ depending only on the minimum density, with this same $D$ as the probe mask. In this application use the pre-Cauchy inequality there.

In particular $N=o(n^{23/8})$ suffices for (14) at the displayed fourth moment rate. This increases the exponent $45/16$ of the earlier marked application at the cost of using $W_*$ as the lower scale. The positive comparison is essential. No lower bound (11) is inferred here solely from vanishing of the missing-centre sign. These are conditional statements about the partial Latin half regime. Neither existence of such hosts nor a strict half gap is proved.

## 6. Requiring all seven or eight labels to lie in the same class

Take the label application of §5, now with the additional bound
$$
       D_4(G_S-\alpha G)=O(n^{-3/4}),\qquad
       \alpha=|S|/n\ge s>0,                                      \tag{16}
$$
where $G_S$ is the $XZ$ shadow of cells whose label is in $S$ and $D_4$ is the normalized fourth singular moment for any real matrix. Assume $d=O(n^{-3/4})$ and $N=o(n^{23/8})$. Then **all** cells in the sets of (15) may be required to have label in $S$.

Indeed apply §3 in the host $E_S$ of cells with label in $S$, keeping all denominators unchanged. Original holes remain holes. By (16) and $G_S=\alpha/2+\alpha g/2+(G_S-\alpha G)$ the one-sided estimate (3) at $W_*,T$ holds with $\rho=s/2$. For instance truncate each of the two error matrices at $cL/2$ in ordinary singular values, using $P=\Omega(1)$ and $L\gg 1/d\gg n^{3/4}$. Negative angles in $E_S$ at pivots in $X$ or $Z$ are negative in $E$, since **both** opposite pairs tested there already have labels in $S$. No such statement is made at pivots in $Y$. By the full-host scalar identity,
$$
     C(E_S)\le (B_X(E)+B_Z(E))/2
        =O(n^2+N+n^3d^{1/4})=o(J/\sqrt n),
$$
using (12). Thus (5) holds and all added cells belong to $E_S$.

For example, colour the labels independently with fixed positive colour probabilities $\pi_1,\ldots,\pi_k$. With probability tending to one (16) holds simultaneously for all colour classes. For a fixed class with probability $\pi$, expand $D_4(G_S-\pi G)$ as the normalized sum over ordered rectangles with repetitions. Each present entry is a centred random variable of magnitude at most one depending on its label. An expected product vanishes when a label occurs only once. There are at most $2n^3$ rectangles with a repeated row or column. On distinct rows and columns the labels must coincide across both diagonals. Three coordinates already determine the fourth by Latin uniqueness for the first diagonal. The expectation is therefore at most $3/n$. Markov gives the claimed order with probability tending to one, and replacing $\pi$ by $\alpha$ costs $O_{\Pr}(n^{-2})$ in fourth moment by the variance of the colour density. One may use the Schatten norm triangle inequality for the replacement. Union bound over the fixed palette. For each such class the conclusion holds simultaneously for all permitted retained lists, including adversarial choices made after colouring.

This last consequence concerns colours assigned by label, with a spectral condition on each class or with the stated random choice. Full-shadow control alone has not been transferred to arbitrary deterministic label colourings, let alone to arbitrary colourings of individual cells.

## 7. Finite tests

[DATA] [Checker](check_prism_loads.py) passed 181 boards. It checked the two capacities at 272 arms supporting 138 oriented failures, 56,700 common-neighbour upper bounds, 2,172 third-moment tests, 588 clipped-weight bounds and 10,464 hit lists, including 4,376 with a proper selected sublist of size at least two. The ordered angle descriptions in (8) were checked on 6,201 seven-vertex sets and 4,506 six-vertex sets. These tests do not check the limiting inputs.

## 8. Allowing nonconstant structure in a deterministic label class

Continue with the half hypotheses of §6, $d=O(n^{-3/4})$, $N=o(n^{23/8})$. Take a list of triangles using labels in $S$ and satisfying (11). This includes the retained lists in the label application of §5. For this section drop (16). Put
$$
     h=\frac1{nd},\qquad \lambda_j=\sigma_j(G_S/n)
$$
in decreasing order. These singular values are for the uncentred class projection. The following two conditions suffice for $\Omega(n^3/d)$ covered sets **entirely in $E_S$**, for both sizes.
$$
 \begin{split}
   \sum_{\lambda_j>c h}\lambda_j&=O_c(1)
                                &&\text{for every fixed }c>0,\\
   \lim_{r\to\infty}\limsup_n
           \sum_{j>r,\ \lambda_j>r h}\lambda_j&=0 .
 \end{split}                                                       \tag{17}
$$
In particular it suffices to have the first bound with $\lambda_j^p$ replacing $\lambda_j$ for some fixed $0<p<1$. Indeed the second sum is then $O((r+1)^{-(1-p)/2})$ for $r\ge1$ by $\sum\lambda_j^2\le1$. Another sufficient case is a fixed number of arbitrary singular values followed by a tail with fourth moment $O(h^3)$. For the first bound divide by $(ch)^3$, and for the second by $(rh)^3$ after the fixed indices have been omitted. This includes (16) by the rank-one constant term, the fourth moment of the remainder and $h\gg n^{-1/4}$.

The key is that each triangle of the list has an **actual** marked diagonal on $XZ$, namely its middle cell $(i,b,t)$ in the notation of §1. For fixed $i,t$ the label $b$ is unique and the remaining internal label $j$ determines the triangle. Thus each diagonal position supports at most $n$ occurrences, regardless of the deletion rule.

**Proof.** It is enough to argue on subsequences. If $h$ stays bounded below, (12) gives $W\ge W_*\gg n^4$. Apply [prism containers §7.1](prism-containers.md) to the marked host, which requires no cut or negative-angle bound in this case. Suppose $h\to0$. Fix $\epsilon=\zeta/100$, decreasing $\zeta$ to at most one if necessary. Choose a fixed $r$ making the second sum in (17) at most $\epsilon^2$ eventually. Decompose
$$
                G_S=U+V+R
$$
by assigning singular terms with $\lambda_j>r h$ to $U$ for $j\le r$ and to $V$ otherwise. All terms with $\lambda_j\le r h$ belong to $R$. In particular $\|R/n\|_{\rm op}\le r h=o(1)$.

For $V$ use the two SVD factors with entries $\sqrt{n\lambda_j}$ times the corresponding singular vector coordinates. The mean squared row norm of each factor is at most $\epsilon^2$. Deleting at most $\epsilon n$ points on each side ensures $|V|\le\epsilon$ entrywise on the remaining product. The same factorization of $U$ has mean squared row norms at most $\sqrt r$. After discarding another at most $\epsilon n$ points per side, both factors have bounded row norms depending only on $r,\epsilon$. Partition the remaining points on each side by a sufficiently fine fixed grid on these vectors of dimension at most $r$. The resulting block matrix $B$ approximates $U$ with entrywise error at most $\epsilon$.

Discard also all blocks with value $B<4\epsilon$. On their union the total number of occupied positions of $G_S$ is at most $(6\epsilon+o(1))n^2$, by the entry errors and the cut bound on $R$ summed over boundedly many blocks. Therefore at most $(10\epsilon+o(1))n^3$ occurrences have their marked diagonal outside the surviving blocks. As $|Q_D|\le2$, the remaining blocks retain at least $\zeta n^3/2$ of the signed sum in (11). Choose one block with a positive constant times $n^3$ of that sum and keep precisely the occurrences with diagonal there. The block may depend on the instance. Its number of choices is bounded independently of $n$.

On this sublist (12) applies with a new positive constant. Its quantities $T',J',L'$ thus satisfy $T'\gg n^3$, $J'\gg n^3/\sqrt d$, $L'\gg 1/d$. The possible internal product is inside the chosen block, where $G_S\ge 2\epsilon+R$. For each fixed $a>0$, the normalized squared Frobenius energy in $R$ above normalized operator threshold $aL'/n$ is at most
$$
                r h\sum_{\lambda_j>c_a h}\lambda_j=O_{r,a}(h)
$$
for a suitable constant $c_a>0$. This gives exactly (3) at $W_*',T'$ with $\rho=2\epsilon$, since $h=O(L'/n)$ and $T'\gg n^3$. The full-host bound for $C(E_S)$ in §6 still gives $o(J'/\sqrt n)$. Now apply §3 inside $E_S$. The selected block can lose much of the original $J$, which is why the lower bound here uses $n^3/d$.

Consequently any failure for a fixed positive-density label class with the stated score and host parameters requires a violation of at least one of (17) on the failure subsequence. A finite set of large singular values by itself does not obstruct the conclusion. This is a sufficient test for the marked problem. It supplies no estimate of (17) for a general adversarial class.
