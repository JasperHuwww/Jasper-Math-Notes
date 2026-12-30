# Returning a missing-label test to the opposite axis

[PROOF, provisional hand proof for independent audit] At the first scale below the one in [symmetric prediction](symmetric-prediction.md) a second application of positive activation gives a substantially smaller bound. The argument keeps a loss even far from equality of the first comparison. It uses a single threshold instead of reconstructing a whole order as in [group scores §5](group-scores.md).

## 1. Statement

Use the half regime, $v=n/(1+N/n^2)$, $f=2F-1$ and the partial matching $M_z:X\to Y$ of symmetric prediction. For every partition of $Y$ into $K\le(\log v)^{1/24}$ nonempty sets, put
$$
      W(x,S)=\mathbb E_{y\in S} f(x,y),\qquad \Pr(S)=|S|/n ,
$$
with $x$ uniform and independent. Then
$$
      \boxed{\quad\mathbb E W^2\le .2698+o(1),\qquad
       B_f(\lfloor(\log\log v)/150\rfloor)\le .27+o(1).\quad}       \tag{1}
$$
In particular at this rank the sum on two shadows is at most $.54+o(1)$ and that on all three is at most $.81+o(1)$. No signed centre, spectral decay or tip hypothesis is used.

## 2. First activation with the discarded misses retained

First allow any $K$ with $K\log(2K)=o(\log v)$. At each group $S$ of size $m$ let $I_S$ be any row set. Use
$$
  p(x,S)=(1+W(x,S))/2,\qquad
  D_z(S)=\{s\in S\cap\operatorname{im}M_z:M_z^{-1}s\in I_S\},
                   \quad b_z=|D_z(S)|/m.
$$
Write $a=\mathbb E_{S,x}1_{I_S}p=\mathbb E_{S,z} b_z$, $B=\mathbb E_{S,z} b_z^2$. The lost miss term in the first activation is
$$
 \ell=\mathbb E_{S,z}\frac1{m^2}\sum_{s\in D_z(S)}
                 \sum_{d\in S\setminus D_z(S)}(1-F(M_z^{-1}s,d)).
$$
The exact count on all $s\in D_z(S),d\in S$ gives $\mathbb E_{S,x}1_{I_S}p(1-p)$ by changing $z$ to the initial row. On $s,d$ both in $D_z(S)$ at least one of the opposite pairs is missing apart from repetitions and double positives. Thus, with the same errors as [symmetric prediction §2](symmetric-prediction.md),
$$
              a^2\le B,\qquad B+2\ell\le
                        2\mathbb E_{S,x}1_{I_S}p(1-p)+o(1).        \tag{2}
$$

## 3. A mask using one matched cell per row and group

In the reverse orientation we will test for actual cells with a mask constant along a partition of the rows into $o(v)$ classes. For any such deterministic mask $R(x,d)\in\{0,1\}$ let $D=\mathbb E R$, $l=\mathbb E R(1-F)$. Applying the group bound on common activations to these row classes with test sets given by the mask, and calling the row-class mean of $F$ at each $d$ by $p'$, gives
$$
 (D-l)^2\le 2\mathbb E R p'(1-p')+o(1)
           \le 2(D-l)l/D+o(1).
$$
Use zero at $D=0$. Consequently
$$
                 l\ge G_0(D)-o(1),\qquad G_0(w)=w^2/(2+w).            \tag{3}
$$
For the last inference take convergent scalar subsequences, including the case $D-l\to0$. The error is uniform at any prescribed class bound $o(v)$.

For each group $S$ sample independently a public list of $L_S=\lceil C n/m\rceil$ uniform symbols with replacement, with $C$ a large fixed number. At $x\in I_S$ choose the first list position where the row is matched to a label in $S$. Conditional on a hit, the selected actual label $s$ is uniform among the $mp(x,S)$ choices. The probability of a hit is
$$
           h=1-(1-mp/n)^{L_S}\ge1-\exp(-Cp)\ge (1-\exp(-C))p.
$$
Thin a hit independently with retention probability $(1-\exp(-C))p/h$, using zero if $h=0$. If retained and the symbol is $z$, put the mask $R(x,\cdot)$ on precisely $S\setminus D_z(S)$ within this group. Otherwise put it on the empty set there. Apply the same empty choice for $x\notin I_S$.

For every outcome of the public lists and thinning, a row is described by one index or zero per group. To control the number of classes even at very small $m$, ignore $m<\eta n/K$ for fixed $\eta>0$. This loses at most $\eta$ and the number of classes is at most
$$
                 (2+CK/\eta)^K=v^{o(1)} .
$$
For retained groups and any $x\in I_S$ the probability of selecting any given actual $s$ at this row is exactly $(1-\exp(-C))/m$. Thus in expectation over the construction,
$$
  \mathbb E D=(1-\exp(-C))(a-B)+O(\eta),\qquad
  \mathbb E l=(1-\exp(-C))\ell+O(\eta).
$$
Indeed at each $z$ the number of ordered pairs in $D_z(S)\times(S\setminus D_z(S))$ is $m^2 b_z(1-b_z)$. The second identity counts the misses among just these pairs. The factor $p$ in the thinning is necessary for these identities. Apply (3) and Jensen to the convex $G_0$ before sending $\eta\downarrow0$, $C\to\infty$. This proves
$$
                           \ell\ge G_0(a-B)-o(1).                    \tag{4}
$$
No list is chosen after seeing the fresh test label. The mask is evaluated on every label once the lists and row indices are fixed.

## 4. Scalar bound and reflection by public lists

Let $0\le t\le1$, $r=(1-t)/2$ and $I_S=\{W>t\}$. By (2) and (4),
$$
 \mathbb E h_t(W)=4ra-4\mathbb E1_{I_S}p(1-p)
              \le 4ra-2B-4G_0(a-B)+o(1),\qquad h_t(w)=(1+w)(w-t)_+.
$$
For any $D_0\in[0,1/4]$ put $P=8G_0'(D_0)=8(1-4/(2+D_0)^2)<4$. Use the tangent to $8G_0$ at $D_0$, then $B\ge a^2$ and optimize the resulting quadratic over all real $a$. We get
$$
 2\mathbb E h_t(W)\le
   U(t;D_0)+o(1),\qquad
   U(t;D_0)=\frac{(8r-P)^2}{4(4-P)}+\frac{16D_0^2}{(2+D_0)^2}.
                                                                    \tag{5}
$$
Write $U(t)=\min_{0\le j\le250}U(t;j/1000)$. The zero choice gives the old $(1-t)^2$. All constants used here are independent of the grouping.

To transfer (5) to negative values take $l=23$ public independent uniform symbols as in [repeated flips §5](repeated-flips.md). Each row stores for each symbol either absence or the group of the matched label. For $K\le(\log v)^{1/24}$ the resulting row classes admit (5) because $(K+1)^{23}\log(2(K+1)^{23})=o(\log v)$.

Given a fresh label $y$, take the first trial with both endpoints matched. At symbol $z$ its prediction is $-W(M_z^{-1}y,S(M_z x))$, measurable from the row code, $y$ and the public list. If the hit probability at fixed $x,y$ for one trial is $\alpha=\mathbb E_z G(x,z)H(y,z)$, the previous misses at trial $j$ cost $(1-\alpha)^{j-1}=(3/4)^{j-1}+o_{L^1}(1)$. Change variables to $i=M_z^{-1}y$, $s=M_z x$ and use the angular sign flip. The remaining density on $i,s$ is $\mathbb E_z G(i,z)H(s,z)=1/4+o_{L^1}(1)$. Thus the tangent at the indicated prediction gives, as in repeated flips (4),
$$
        2(1-(3/4)^{23})\mathbb E h_t(-W)\le U(t)+o(1) .            \tag{6}
$$
More explicitly apply (5) in the reverse orientation to the actual row-class average of $f$ for each fixed public list. The tangent tests that average with the true sign since they are row-class measurable. Average over the list and perform the changes of variables just given. This uses the positive comparison on a new partition, so (6) does not assume reflection symmetry of $W$.

## 5. Integrating with rational upper chords

Set $h=.16$, $t_j=h+(1-h)j/64$ for $0\le j\le64$ and $s_{-1}=0$,
$$
          s_j=1-\frac{1-h^2}{(1+t_j)(1+t_{j+1})},\qquad 0\le j<64.
$$
The piecewise linear interpolation with these slopes majorizes $(x^2-h^2)_+/(1+x)$ on $[0,1]$ by convexity, with value zero below $h$. Thus (5) and (6) give
$$
 \mathbb E W^2\le
  h^2+\frac{1+(1-(3/4)^{23})^{-1}}2
        \sum_{j=0}^{63}(s_j-s_{j-1})U(t_j)+o(1).
$$
The rational part is less than $.269767$. To prove the spectral assertion cover projected sign columns in rank $r\le(\log\log v)/150$ by balls of radius $.005$. These columns have norm at most one, so $401^r\le(\log v)^{1/24}$ balls suffice for large $n$ since $401^{24}<\exp(150)$. Averaging within the resulting groups loses at most $4(.005)^2$ of the projected mean square, as in [multiplicity gap §6](multiplicity-gap.md). This proves (1).

The packing cost in §3 grows exponentially in $K\log(2K)$. This calculation does not prove (1) at all ranks $o(\log v)$ or for arbitrary posteriors over a parameter space of unbounded complexity.

## 6. Public sampling for an arbitrary bounded prior

Let $(s,U)$ be **any** joint law with $\pi(s)\le C/n$ and at most $K$ data values. At independent uniform $i$ let $W(U,i)=\mathbb E[f(i,s)\mid U,i]$. In fact
$$
      K\le(\log v)^{1/128}\quad\Longrightarrow\quad
      \mathbb E W^2\le .2698+o(1).                                \tag{7}
$$
This has no uniformity requirement on the prior beyond a fixed marginal atom bound. Conditioning on any positive mass of data values shows that the positive excess above $.2698$ of the per-datum squared norm tends to zero as well.

For clarity, fix a positive integer $l$ and $0\le t\le1$. Suppose that for the opposite orientation, every deterministic partition of $X$ into at most $(1+LK)^l$ classes gives an upper bound $B_t+o(1)$ on the expectation of $h_t$ of the class mean at a uniform probe, for every fixed positive integer $L$. Then
$$
           (1-2^{-l})\mathbb E h_t(-W)\le B_t+o(1).               \tag{8}
$$
The same implication holds with both signs reversed inside the hinges. In this display $L$ is a list length, unrelated to the energy constants.

Take $L$ independent public uniform symbols. At a row $x$ and a symbol $z$ with $s=M_z x$ defined, accept with probability $n\pi(s)/C$ and, on acceptance, sample $U$ conditionally on $s$. Make the choices independently at each row and position. For this row store only the indices and data of the **first $l$ accepted positions**, with padding for a short list. For every outcome of all this randomness, the code gives a partition of the uniform row set into at most $(1+LK)^l$ classes. In particular the labels $s$ themselves are not stored.

At a fixed row $x$ the independent attempts have probability $d(x)/C$ of acceptance, where $d(x)=\sum_s\pi(s)F(x,s)=1/2+o_{L^1}(1)$ by the cut of $F$. Extend the public list to infinity for this calculation. At $d(x)\ge1/4$ the first $l$ accepts have the independent conditional laws of [repeated flips §3](repeated-flips.md), including the matching symbols, by sampling until acceptance. The probability of fewer than $l$ accepts by $L$ there is at most $\Pr(\operatorname{Bin}(L,1/(4C))<l)$. Rows below the cutoff cost $o(1)$. At a fresh label $y$ use the first **accepted** position among the stored ones which is also matched at $y$. Given the public list the test and tangent prediction are functions of the row code and $y$. At fixed lists and row choices compare this tangent with the hinge of the true row-class mean, as in §4. On averaging, the law of the tangent is that of [repeated flips (4)](repeated-flips.md) up to the short-list error and $o(1)$. That identity alone needs no posterior cap. Sending $L\to\infty$ after the order tends to infinity proves (8).

Take $l=11$ and $\rho=1-2^{-11}$. Use (8) with (5) to bound $2\mathbb E h_t(-W)$ by $U(t)/\rho+o(1)$. Apply (8) with reversed signs to bound $2\mathbb E h_t(W)$ by $U(t)/\rho^2+o(1)$, using the first conclusion on the intermediate uniform row partition. For each fixed pair of public list lengths the largest partition bound used is $O(K^{121})$, which satisfies the condition of §2. The two limits in list lengths may be taken successively. With the same slopes as in §5 the resulting constant is
$$
       h^2+\frac{\rho^{-1}+\rho^{-2}}2
                      \sum_{j=0}^{63}(s_j-s_{j-1})U(t_j)<.269782.
$$
This proves (7). The role of the order of quantifiers is important. A prior cap $C$ may require an arbitrarily large **fixed** public list. It does not increase the power of $K$ in the number of codes.

## 7. Checks and iteration

[DATA] [Finite checks](code/check_codex_returned_masks.py) include 504 sampled row partitions with the exact double-positive correction, 8,791 first matched labels checked against the required thinned probability, 45,920 pairs of accepted attempts in independent sampling, and rational calculations of both constants using 16,064 quadratic prices. This does not certify any limiting assertion. [Iterated masks](iterated-masks.md) uses the same sampling procedure at further levels.
