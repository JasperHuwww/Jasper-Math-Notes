# A single adjacent sign constrains both the outer comparison and the matching bias

[PROOF, provisional hand proof for audit] Use [centre split §§1–2](centre-split.md) with $N=O(n^2)$, half density, $Y$ the output and $K_\sigma\to0$ for one sign. In this note a flat sign means that its squared singular values are uniformly integrable on the square-root scale. Assume this of **one** adjacent sign, say $f$:
$$
         \lim_{L\to\infty}\limsup_n
           n^{-2}\sum_{\sigma_i(f)>L\sqrt n}\sigma_i(f)^2=0.       \tag{1}
$$
This does not assume flatness of $g$ or of $h$. Exchange $X,Z$ for the other case.

Take triangles $\tau=((a,s,t),(r,b,t),(r,s,c))$ with all pairs at $\omega=(a,b,c)$ missing. Let $m=m(\omega)$ denote their full multiplicity. On $A_b=\{p:F(p,b)=1\}$ write $z=P_b p$ and
$$
   W_\omega(p)=g(p,c)g(a,z),\qquad Q_\tau=\frac2n\sum_{A_b}W_\omega,\qquad
   d_{bs}=\frac2n\sum_{A_b} f(p,s)h(s,z).
$$
All $o(1)$ assertions in probability refer to the indicated uniform triangle or pair law. Use $u_0=(8\sqrt6-3)/25<2/3$.

## 1. Conclusions

* $Q_\tau\le u_0+o(1)$ in triangle probability. The proof of this upper bound only needs $m/n\to0$ in triangle probability in place of the centre hypothesis.
* On $m\ge l_n$ for **any** $l_n\to\infty$, $Q_\tau\ge(1+d_{bs})/2-o(1)$ in the sense of negligible unconditional exceptional triangle mass.
* For uniform labels $b,s$, $|d_{bs}|\le 2u_0-1+o(1)$ in probability. Consequently
$$
               \limsup e_Y=\limsup\mathbb E_{b,s}d_{bs}^2
                         \le ((16\sqrt6-31)/25)^2<1/9 .           \tag{2}
$$
On every large-multiplicity range as above this also yields $Q_\tau\ge 1-u_0-o(1)$, **without** a condition on the sign of $d_{bs}$.

The input $m/n\to0$ follows from the [octahedron estimate (6)](ramsey/octahedron-diamonds.md). We improve the [activation cap §1](ramsey/activation-cap.md) by also counting outputs off the matching domain. The extra second moment there comes from a two-column test.

## 2. Two uses of flatness

Here vector norms and products use uniform probability. For any random unit-ball vector $V$ and random label $b$ with marginal atoms $O(1/n)$ and conditional atoms $o(1)$ uniformly given $V$, we have
$$
                         \mathbb E|\langle f_b,V\rangle|=o(1).   \tag{3}
$$
The same assertion holds with conditioning on any data determining the vector. Indeed replace $f$ by its singular part at most $L\sqrt n$. The sum of squares of the inner products over $b$ is at most $L^2$. The discarded term costs at most a constant times the square root of the tail in (1), by the marginal bound. Send $n$ and then $L$ to infinity. More generally, if $V$ is determined by an index $j$ in a set of size $n^2$, joint atoms $o(1/n^2)$ on $(b,j)$ suffice in place of the conditional bound. Use the same squared sum for each $j$ and then the maximum joint atom.

## 3. Upper bound on sublinear multiplicities

Suppose on a subsequence that $Q_\tau\ge q>u_0$ on positive triangle mass, taking $q<1$. Keep only these triangles and require $m\le M'=o(n)$ by the hypothesis. Retain holes $a,b$ with lists of at least $\delta n$ such triangles, for a sufficiently small fixed $\delta>0$. This gives $\Omega(n^2)$ holes, from which we sample uniformly. Given a hole draw an occurrence uniformly on its list, with $c$ law $\pi$. Its atoms are $\le M'/(\delta n)$. The marginal $(b,c)$ has atoms $O(1/n^2)$ since at fixed $b,c$ the internal label $s$ determines the triangle. For conditionally independent $c,c'$ the joint atoms of $(b,c,c')$ are therefore $O(M'/n^3)=o(1/n^2)$.

Write $\theta_p=\mathbb E_{c\mid a,b}G(p,c)$ and $v_p=2\theta_p-1$. Apply (3) with the index $(c,c')$ and vector $g_cg_{c'}$. Thus
$$
                   \mathbb E_p f(p,b)v_p^2=o_{L^1(a,b)}(1).       \tag{4}
$$
The expectation over $p$ here includes the whole row set. No restriction is removed for a test vector depending also on $b$.

Divide the rows into $A^\pm=\{p\in A_b:g(a,P_b p)=\pm1\}$ and $D=X\setminus A_b$. Write $\int_T$ for the full-denominator row average on $T$. In mean over holes their densities are $1/4,1/4,1/2$ up to vanishing errors by the same cut estimates as in [activation cap (2)](ramsey/activation-cap.md). Also $\int_{A_b} v=o_{L^1}(1)$ by the diffuse $(b,c)$ marginal and the cut estimate on $G$, and $\int_D v=o_{L^1}(1)$ by the column degree bound. Define $q'= \mathbb E(Q_\tau\mid a,b)\ge q$. Then
$$
      \int_{A^+}v=q'/4+o_{L^1}(1),\qquad
      \int_{A^-}v=-q'/4+o_{L^1}(1).
$$
By Cauchy, $\int_{A_b}v^2\ge(q')^2/2-o_{L^1}(1)$, and (4) gives the same lower bound on $D$. Take $T=A^+\cup D$. Consequently, for $u=\int_T\theta$,
$$
     u=(3+q')/8+o_{L^1}(1),\qquad
     \int_T\theta^2\ge (1+q')^2/16+(1+(q')^2)/8-o_{L^1}(1).       \tag{5}
$$
The first term on the right uses Cauchy on $A^+$, the second the transferred square on $D$.

At a fresh uniform label $y$ activate a symbol $c$ when $T_y c$ exists in $T$. Jensen over $y$ gives joint activation probability at least $u^2$ for the two conditionally independent draws. The repeated symbol probability is $o(1)$. Their unconditional pair atoms are $O(M'/n^2)$ so the mean cost of both opposite crosses occupied at distinct symbols is $O(M'N/n^3)=o(1)$. A missing cross costs at most $\int_T \theta(1-\theta)$ in either direction by dropping the other activation and using the uniqueness of $y$ at $(p,c)$, exactly as in the activation cap. Hence
$$
     \mathbb E u^2\le2\mathbb E\left(u-\int_T\theta^2\right)+o(1).
$$
Substitution of (5) gives $\mathbb E[25(q')^2+6q'-15]\le o(1)$, impossible by $q'\ge q>u_0$. This proves the upper bound.


## 4. Lower bound and bias bound

Write $B_\omega=\{p\in A_b: W_\omega(p)=-1\}$. In the following, errors averaged on a subfamily always retain the original triangle denominator. On a positive mass of roots with $m\ge l_n\to\infty$ in the size-biased law, the conditional internal label $s$ given $\omega$ has atoms at most $1/l_n$ and marginal atoms $O(1/n)$. By (3), testing with $1_{B_\omega}$,
$$
             \frac1n\sum_{B_\omega} F(p,s)=
                   \frac{|B_\omega|}{2n}+o_{L^1}(1)
                    =\frac{1-Q_\tau}{8}+o_{L^1}(1).              \tag{6}
$$
This is also valid with the full denominator if the high family has vanishing mass. The estimates use the whole list at a retained root.

Put $J_{ij}(b,s)=\{p\in A_b:F(p,s)=i,\ H(s,P_b p)=j\}$. The two tests of [centre split (3)](centre-split.md) show that on the left of (6) one must have $p\in J_{10}$ and $g(p,t)=-\sigma$, apart from $o(n^4)$ exceptions. Indeed a positive second bit on a negative comparison requires $g(r,P_b p)=-\sigma$, which is opposite to $g(p,t)$ by the flip at $b$. Now the $10$ and $01$ quadrants both have size $(1-d_{bs})n/8+o_{L^1}(n)$ by [reverse words §5](reverse-words.md). At fixed $b,s$, $t$ parametrizes the triangle injectively, so the cut estimate on $G$ gives
$$
      |J_{10}(b,s)\cap\{p:g(p,t)=-\sigma\}|/n
                            =(1-d_{bs})/16+o_{L^1}(1).            \tag{7}
$$
Equations (6)–(7) give the lower bound on $Q_\tau$ in §1.

For every fixed $\epsilon>0$ the pairs $b,s$ with $d_{bs}\ge 2u_0-1+\epsilon$ cannot have positive density. Otherwise by the triangle count $n(1+d_{bs})/8+o_{L^1}(n)$ they carry positive triangle mass. Almost all this mass escapes any bounded multiplicity by [fibre descent (14)](fibre-descent.md), so a slow $l_n\to\infty$ still leaves positive mass. The two bounds on $Q_\tau$ contradict one another there. Apply $d_{bs}+d_{sb}=o_{L^1}(1)$ for the opposite tail. This proves (2). The bound transfers to triangle sampling since each pair has at most $n$ occurrences.

## 5. Removing the double-missing disagreements with just one flat side

For a slowly increasing $l_n$ call the occurrences with $m<l_n$ small and the others large. Choose it slowly enough that the small ones have $Q=o(1)$ in mean absolute value with the original denominator, by [centre split (3a)](centre-split.md). Write
$$
                         b_{ij}(\tau)=|J_{ij}\cap B_\omega|/n.
$$
The baseline tests always give $b_{11}=o_{L^1}(1)$. On small occurrences $b_{10}=b_{01}+o_{L^1}(1)=(1-d_{bs})/16+o_{L^1}(1)$ by [fibre descent (3)–(4)](fibre-descent.md) and the cut estimate in (7). On large ones (6) says $b_{10}=|B_\omega|/(2n)+o_{L^1}(1)$, whence
$$
                b_{10}-b_{01}=b_{00}+o_{L^1}(1).
$$
But $b_{10}$ and $b_{01}$ have equal global sums up to $o(n^3)$. For clarity, $p\in J_{10}$ gives the opposite triangle with middle row $p$, labels $s,b$, internal symbol $P_s p$, first row $T_bP_s p$ and outer symbol $P_b p$. The row flip puts $P_s p\in B_b$ with negligible exceptions. The other outer holes follow by the angle rule. This is the switch of [opposite centres §2](opposite-centres.md), sending the test row to the first row $a$ of the original triangle, which belongs to $J_{01}(s,b)$. Conversely for that $01$ test the symbol $P_s a$ identifies the old middle row $T_b P_s a$ and the remaining coordinates are recovered. In this direction use the angle at $P_s a$ to see that this old middle row is active at $s$. Each failed flip costs at most $n$ extensions and the comparison signs agree by (6) of that note. Thus
$$
                   n^{-3}\sum_{\tau:m\ge l_n} b_{00}(\tau)=o(1).
                                                                    \tag{8}
$$
For any other threshold tending to infinity apply the argument with the smaller of it and the slow threshold. On large occurrences, up to $o(n^4)$ errors on $B_\omega$, this gives the simultaneous relation
$$
                  f(p,s)=-h(s,P_b p)=-\sigma g(p,t).               \tag{9}
$$
One flat adjacent shadow suffices. This argument makes no assertion of (9) on bounded multiplicities or outside the discrepancy set.


## 6. Restricting the output, and a rate consequence

It suffices throughout to have (1) on the columns of $f$ in a single $S\subset Y$ of density bounded below, provided both $b,s\in S$ and $m$ is the multiplicity restricted by this same rule. Indeed (4) tests only columns $b\in S$ and (6) only $s\in S$. The switch preserves the restriction. Use [root incidence §4](root-incidence.md) for the bounded-multiplicity exclusion on these tables. The sublinear upper cutoff is inherited from the full host. The bias conclusion (2) then concerns pairs uniform in $S^2$.

On the unrestricted label set, except on negligible mass the triangles with $d_{bs}\ge-\eta_n$ have $Q_\tau\ge (1+d_{bs})/2-o(1)$ and the simultaneous rule (9). This follows from the slow cutoff in [fibre descent (14)](fibre-descent.md), without a decay hypothesis. When $D_4(g)$ has polynomial decay one can further require $mD_4(g)$ bounded away from zero in iterated lower tail on those triangles, by [fibre descent (16)](fibre-descent.md). A whole adjacent sign of ordinary operator norm $O(\sqrt n)$ suffices for (1) and $D_4(g)=O(n^{-1/2})$ by [strip transfer](strip-transfer.md). In that case the high comparisons require multiplicities on at least the square-root scale in this lower-tail sense.

These are restrictions under a vanishing bit. In particular (2) offers a sufficient additional bias hypothesis for both bits, but no unconditional lower bound on $e_Y$ of this size is established here.

