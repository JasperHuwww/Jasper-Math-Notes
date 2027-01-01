# A logarithmic loss for meeting triples of cost at most fifteen

[PROOF, provisional hand proof] All counts are on the given partial Latin table. No statistical assumption about a quotient or about actual four-sets is used.

## 1. Quantitative alternative

Use $v=\Delta+S_0+S_1$ and $u=S_2+S_*$ of [transported overlap](transported-overlap.md). It suffices throughout to take the maximum for $S_2$ only over transports which return to their starting part through the same intermediate part, with two independent letters. These are the only two-step tests used in the domain bound of transported overlap (3). Here $\Delta=(1/2-d)_+$, $d=|T|/n^2$. The parts have equal size $n$ by padding. Let $K=\mathcal N/n^4$ with the ordinary cube count including repetitions. For a missing triple $q=(x,y,z)$ write $c(q)$ for the minimum number of conjugated entry relators and their inverses expressing $xyz$ in the free group on all vertices. No generator is set to one. Write $U_l$ for the number of such triples with $c(q)\le l$ and all three pairs occupied. They give loose triangles of three actual entries. We count targets, with no requirement of a pair between their tips.

On a nonempty table let $L=1+\min_X I_X$ where $I_X$ is the mutual information in bits for the ordered pair with mass proportional to $J^X_{xs}$ from [pin information §3](pin-information.md). This $I_X$ is unrelated to the overlap denoted by $I_X$ in earlier notes. Let
$$
     r=\max_X n^{-8}\sum_{x,s}(J^X_{xs})^2,\quad
     D_7=1+n^{-7}\sum_qG_7(q)^2,\quad R=1+K.
$$
Then $r\le D_7-1\le K$. If $d\ge1/3$, $L\ll\log(2+r)$ by (7) of pin information. One has
$$
 \boxed{\quad 1\ll L^2(\Delta+K/n)
       +(D_7-1)\frac{U_7}{n^3}
       +rL^4\frac{U_{11}}{n^3}
       +rL^2\frac{U_{15}}{n^3}.\quad}                              \tag{1}
$$
In particular, writing $H=\log(2+K)$ with natural logarithm, the coarser conclusion is
$$
              1\ll H^2(\Delta+K/n)+K H^4 U_{15}/n^3 .            \tag{2}
$$
This last inequality holds also for the empty table. When $d<1/3$ the deficit term suffices.

To see (1), we record the finite upper estimates on the raw successes. They hold also on restricting the missing terms to any prescribed set of targets of the stated size.
$$
 \begin{split}
 S_7 &\le K/n+\sqrt{(D_7-1) U_7/n^3},\\
 S_j &\le K/n+\sqrt{r U_{9+2j}/n^3}\quad (0\le j\le2),\\
 S_* &\le r/n+\sqrt{r U_{15}/n^3}.                               \tag{3}
 \end{split}
$$
For the first line close the cube at a true entry and use Cauchy. For the other lines use [transported overlap §5](transported-overlap.md) with the squared Frobenius parameter of [transported rank §4](transported-rank.md). With $A=J^X/n^4$ the matrix of the endpoint pair is $A/n$ and each transport averages partial injections on it. The true term uses its trace at most $K/n$. At length fifteen the matrix for fixed $z$ is $(G_7(s,y,z)/n^3)_{s,y}B/n^2$ with $B=J^Y/n^4$, the first factor a contraction. The sum of squared norms over $z$ is at most $r/n^3$, and closing gives the actual term $\sum B^2/n$. These arguments charge coincidences to the full counts. Now [pin information (10)](pin-information.md) says $1\ll S_7+L(\sqrt v+u)$. If the right side of (1) tended to zero, (3) would give $S_7=o(1)$, $v=o(L^{-2})$ and $u=o(L^{-1})$, a contradiction.

## 2. A measured improvement

Let $\chi$ be the maximum negative part of the shifted quadratic term in [pin variance (11)](pin-variance.md), and $\omega$ its second-factor parameter. The pin argument only needs a constant lower bound for the mass of flips, so only the independent error in it needs to be estimated on the scale $1/L$. By (1) there we obtain both
$$
     1\ll S_7+L(v+u+\chi),\qquad
     1\ll S_7+L(v+u+\sqrt{v\omega}).
$$
Indeed, failure implies $v+u+S_7=o(1)$, so pin information (8) applies. Thus with $M=L+L^2\omega$ one has
$$
    1\ll M(\Delta+K/n)+(D_7-1)U_7/n^3
              +rM^2 U_{11}/n^3+rL^2 U_{15}/n^3 .                 \tag{4}
$$
Alternatively take $M=L$ in (4) and add $L\chi$ on the right. The version (1) does not depend on the variance calculation. A general bound $\chi=o(1/L)$ has not been established here.

## 3. Supply and protection

Assume
$$
                      L^2(\Delta+K/n)=o(1).
$$
For at least one of the following rows, with $l$ a single length in the indicated set, there is one ordered diagram shape with the supply in the second column. The third and fourth columns refer to the additional hypothesis $R L^4=o(n)$ and any fixed $\epsilon>0$. Constants there may depend on $\epsilon$.

| Length $l$ | Distinct original targets | Disjoint triangles after one deletion | Surviving ordered certificates per retained target |
| --- | --- | --- | --- |
| $7$ | $\Omega(n^3/(D_7-1))$ | $\Omega_\epsilon(n/(D_7-1))$ | $\Omega(n^2)$ |
| $9,11$ | $\Omega(n^3/(rL^4))$ | $\Omega_\epsilon(n/(rL^4))$ | $\Omega(n^{(l-3)/2}/L^2)$ |
| $13,15$ | $\Omega(n^3/(rL^2))$ | $\Omega_\epsilon(n/(rL^2))$ | $\Omega(n^{(l-3)/2}/L)$ |

One common deletion of at most $\epsilon n^2$ entries keeps the three actual owners at each selected target, vertex-disjoint between targets. Both the integral incidence cost and the conjugated word cost in the remaining table lie in $[7,l]$. Each target was already missing before deletion. Certificates count slot assignments, allowing coincidences.

For the proof use [pin information (10)](pin-information.md). Some raw success in the three rows is at least $\kappa/L^a$ with $a=0,2,1$ respectively and $\kappa>0$ absolute. The actual-entry contributions are negligible on that scale. Use (3) on the support of the given shape for the original count. For the deletion assertion erase tentatively at each $q$ its own first centres of the five-slot tests. At length seven the mass lost is at most $3\sqrt{K/n}+(K/n)^{1/4}$ by [five and seven (4)–(5)](five-seven.md). The load proof there counts even repeated assignments in the upper bounds and the three slots containing a root still cannot be lost. In the other rows the loss is $O(\sqrt{K/n})$ by [fifteen deletion §§3–4](fifteen-deletion.md). The transports for the domain estimate alternate along the same two parts, as required there. These losses are $o(L^{-a})$. Discard targets retaining fewer than $\kappa n^{(l-3)/2}/(4L^a)$ assignments, paying at most $\kappa/(4L^a)$ by the weight $n^{-(l+3)/2}$ and at most $n^3$ targets. Apply the restricted bounds (3) again to obtain the same orders in column two.

For clarity let $J=D_7-1,rL^4,rL^2$ respectively in the three rows. Under the assumptions $J=o(n)$ and $J$ is bounded below since $r\ge d^{16}$. A uniform target in the retained list meets a fixed vertex in its three owners with probability $O(J/n)$ since at most $6n^2$ targets can do so. A given entry is erased by that target with probability $O(J/n)$ as its first-centre targets form a partial Latin relation. The mean number erased is $O(nJ)$ by the global first-centre count $n^4$. Draw $\lfloor c n/J\rfloor$ independent samples. The expected total size of their deletions is $O(cn^2)$ and the expected fraction meeting another triangle or losing an owner or half their certificates through the other deletions is $O(c)$. For the last estimate condition on each list and use the single-entry probability at each of at most fifteen slots. Choose $c$ small depending on $\epsilon$ and apply Markov as in [fifteen deletion §6](fifteen-deletion.md). Keep only the good samples and their deletions. The selected centres kill all five-slot proofs and avoid the owners at their own target. The lower bound seven follows by oddness and [five and seven §2](five-seven.md), and the ordered diagrams give the upper bound in both costs.

The same assertions with the second row using $M^2$ in place of $L^4$ hold under $M(\Delta+K/n)=o(1)$ and, for deletion, $R M^2=o(n)$ by (4). In the variant $M=L$ require also $L\chi=o(1)$. This uses the raw success lower bounds with $1/M$ in place of $1/L^2$. The other two rows are unchanged.
