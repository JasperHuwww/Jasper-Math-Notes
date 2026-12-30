# Two independently completed three-edge paths

[PROOF, provisional hand proof] The following strengthens [projected resampling](projected-resampling.md). It uses neither the five-step theorem nor an exclusion of near-opposite sign vectors. The argument works with the signs of the original shadows, and a real spectral projection that need not be bounded entrywise.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with parts of size $n$, $|E|=(1/2+o(1))n^2$, and $N=o(n^3)$ four-edge sets on at most seven points. Use $F,G,H$ for its projections to $XY,XZ,YZ$, $f,g,h$ for their signs, and $P_b:A_b\to B_b$ for the actual matching from rows to symbols at label $b\in Y$. Put $B_J(r)=\sum_{j\le\lceil r\rceil}\sigma_j(J/n)^2$. Uniform probability is used on the parts, including in the vector norms. For the **unsigned** reversal count of [reverse words (3)](reverse-words.md) we obtain, at every $1\le r\le n$,
$$
 \boxed{\quad K_3^Y=o(1),\qquad \min(B_f(r),B_h(r))=o(1)
                          \quad\Longrightarrow\quad B_g(r)=o(1).\quad}       \tag{1}
$$
In particular whenever one adjacent head vanishes, no fixed positive part of the input energy can remain there.

By transposition and subsequences take $B_f(r)=o(1)$. Choose $k\ge r$ with $B_f(k)=o(1)$ and $\sqrt{k}\,\sigma_{k+1}(g/n)=o(1)$ as in projected resampling §1. Let $D$ be the first $k$ terms of $g$ in entry scale, with row and column vectors
$$
          X_x=D(x,\cdot)\in L^2(Z),\qquad Z_t=D(\cdot,t)\in L^2(X).
$$
All their individual $L^2$ norms are at most one by orthogonal projection. It suffices to show $B=B_g(k)=o(1)$. In the proof $\simeq$ for vectors denotes vanishing $L^1$ distance in mean in the indicated law. We use unconditioned averages on restricted events. A relation with vanishing mean error transfers to any subprobability law on its arguments with point masses bounded by a fixed constant times the uniform mass.

## 2. A signed permutation action on the projected rows

We will obtain permutations $\Phi_b:X\to Z$ extending $P_b$, and signed permutation isometries $V_b:L^2(Z)\to L^2(X)$,
$$
             (V_b u)(p)=-f(p,b)u(\Phi_b p),
$$
with the following two properties:
$$
 \begin{split}
      V_b X_x&\simeq f(x,b)Z_{\Phi_b x}\qquad (b,x),\\
      V_b X_a&\simeq -Z_c\qquad
          \text{on triangles }(a,s,t),(i,b,t),(i,s,c).            \tag{2}
 \end{split}
$$
Triangles in this argument have the three outer pairs missing. Discarding other cases from an ordered angle with an actual cross costs $o(n^3)$ by the three angle flips. All of (2) uses the **full** triangle law.

Here are details. For each hole $a,b$ let $w_{ab}$ be the mean of $Z_c$ over those triangles, taking zero on empty lists. By [projected resampling (1)](projected-resampling.md) at the chosen separated rank (or use its proof at rank $k$ with $C=1$ and the new adjacent cutoff $k$),
$$
                         w_{ab}\simeq Z_c
$$
on the triangle law. Indeed the squared deviation at a hole averages to half the squared difference between two independent draws. Holes of fewer than $n/8$ choices have negligible mass, and each other hole carries at most $n$ occurrences. For the other side the number of occurrences at $b,c$ is likewise $n/4+o_{L^1}(n)$ on holes by [synchronization §1](ramsey/synchronization.md).

Use the rounding of [twin quotient §2](twin-quotient.md). At each $b$ put weights $4m(a,b,c)/n$ on the two hole sets. Their row and column sum deviations from one have total $o(n^2)$ over $b$. Delete pairs with $\|w_{ab}-Z_c\|_1$ above a slowly vanishing tolerance, losing total weight $o(n^2)$. Trim excess above one on rows and columns. By bipartite matching integrality the remaining support permits a matching of at least its total weight at each $b$. Complete arbitrarily on the equal-size unused hole sets, obtaining $\Phi_b$. Thus $Z_{\Phi_b a}\simeq Z_c$ on triangles.

Write $L(p,x,b)=f(x,b)D(p,\Phi_b x)$. First
$$
                 L(p,x,b)+L(x,p,b)\simeq 0                       \tag{3}
$$
in scalar mean absolute error whenever at least one of $p,x$ is active at $b$. If both are active this is projected angle skew by [one product §2](ramsey/one-product.md). If $x$ is a hole and $p$ active, use [projected resampling (5)](projected-resampling.md) and the just-selected permutation. The count of triangles at a typical hole permits averaging there. Each triple with $x,b$ exceptional costs at most a constant in mean over $p$, since the relevant column and permuted row norms are at most one. Exchanging $p,x$ gives the other case.

For completeness extend (3) to all triples as in twin quotient §3. At a symbol $t$ index its actual edges as $(x_i,b_i,t)$. On a triple of indices define
$$
                      T(l,i,j)=L(x_l,x_i,b_j).
$$
It changes sign under the swap of $i,j$ up to vanishing mean error by the triangle comparison $Z_{\Phi_{b_j} x_i}\simeq Z_c$ on the missing cross and the actual value at the other cross. The two crosses have opposite occupancy except at $o(n^3)$ angles. For the swap of $l,i$ use (3) whenever one of $F(x_i,b_j),F(x_l,b_j)$ holds. In these tests the denominator over $t,l,i,j$ is $n^4$. For the first swap the angle determines the triangle and $x_l$ is injective at $t$. For the second each prescribed triple has at most $n$ lifts. Ignore repeated indices and any failure of the three ordinary flips, on $o(n^4)$ choices. The two adjacent swaps on six permutations form a cycle, and at most one second-swap test is missing since at most one vertex beats both others. The other five comparisons force that one by addition. All discarded events cost $o(1)$ in absolute mean by Cauchy, since each entry in any of the six orders has bounded second moment by the same lift bound. Finally the number of $t$ activating $p,x,b$ simultaneously is $n/8+o_{L^1}(n)$ by the cuts. Hence (3) holds without restrictions, again discarding atypical triples by Cauchy. This proves both formulas of (2). The proof only transfers **first** moments over the exceptional sets.

## 3. Anticommutation on all row vectors

Put $M_{bd}=V_b^*V_d+V_d^*V_b$ on $L^2(Z)$. We first have
$$
          M_{bd}X_x\simeq0 \qquad\text{on }F(x,b)F(x,d)=1 .         \tag{4}
$$
In fact let $t=P_d x,\ u=P_b x$. Exactly one of $H(b,t),H(d,u)$ holds off $o(n^3)$ angles. Suppose $H(b,t)=0$ and $H(d,u)=1$, and take $a=P_d^{-1}u$. Then $(a,d,u),(x,b,u),(x,d,t)$ are a triangle with missing outer pairs up to negligible exceptions. By (2), $V_b X_a\simeq-Z_t$ and $V_d X_a\simeq Z_u$. Together with the two edges through $x$ this gives
$$
              V_b^*V_d X_x\simeq-X_a,\qquad V_d^*V_b X_x\simeq X_a .
$$
The other orientation interchanges $b,d$. All ordered angles are counted with full denominator $n^3$. For example fixing $a,d$ leaves at most $n$ choices of $b$, and the triangle determines the angle. Signed permutations and their inverses preserve $L^1$ exactly.

We now remove both masks without assuming any uniform pointwise bound on $D$. Let $g^x=g(x,\cdot)$ and form
$$
             J(x,b,d)=\langle M_{bd}X_x,M_{bd}g^x\rangle.
$$
Since $|M_{bd}g^x|\le2$ entrywise, (4) gives $\mathbb E F(x,b)F(x,d)J=o(1)$. For fixed $d$ the matrix on $x,b$ has entries bounded by four and normalized nuclear norm at most $4\sqrt k$. Indeed write $X_x=\sum_{\ell=1}^k u_\ell(x)v_\ell$ with orthonormal $v_\ell$ in probability $L^2(Z)$ and $\sum u_\ell(x)^2\le1$. Then $J$ is the pairing of the two direct sums
$$
       (u_\ell(x)g^x)_\ell,\qquad (M_{bd}^*M_{bd}v_\ell)_\ell,
$$
of lengths at most one and $4\sqrt k$. The same bounds hold after multiplying by $F(x,d)$, and hold also with $b,d$ interchanged. Apply [projected resampling (3)](projected-resampling.md) to remove first $F(x,b)$ then $F(x,d)$ at factor $1/2$ each. Consequently $\mathbb E J=o(1)$. At fixed $b,d$ the inner product of the two transformed matrices averaged over $x$ is exactly the squared norm of the transformed projection. This is because $D$ is the projection on the **row index** of $g$ and $M_{bd}$ acts only on its other index. Thus
$$
                    \mathbb E_{x,b,d}\|M_{bd} X_x\|_2^2=o(1).     \tag{5}
$$
Only here, after the unrestricted averaging, was the second moment deduced.

Fix a base label $o$ and set $A_j=V_o^*V_j$ on $L^2(Z)$, with dependence on $o$ suppressed. For independent uniform $o,i,j,x$ we obtain
$$
                        A_i A_j X_x\simeq -A_j A_i X_x.           \tag{6}
$$
Indeed $A_j X_x\simeq\pm X_{\Phi_o^{-1}\Phi_j x}$ by (2), including inverse transport by substituting the inverse permutation. Given $o,j,i$ the new index is uniform. Hence $(A_i+A_i^*)A_j X_x\simeq0$ by (5) with $o,i$. This changes $A_i A_j X_x$ to $-V_i^*V_j X_x$. Now (5) with $i,j$ and the same calculation with $i,j$ reversed prove (6).

In (6) we may append to the right of both words any fixed-length common suffix in additional independent uniform indices. Each step on $X_x$ follows a permutation of the row index up to a sign and a vanishing mean $L^1$ error, and the transported index stays uniform given all indices. Left prefixes preserve the error norm. In particular swapping two consecutive letters inside a word with all formal letter indices independent and uniform changes the sign, up to vanishing mean error. These conclusions hold also on a subprobability law bounded by a fixed multiple of this joint uniform law.

## 4. Two paths, two different signs

Draw $x,o,j,i$ independently uniformly and require the four actual edges
$$
            (x,j,t),\quad (y,o,t),\quad (y,i,z),\quad (x,d,z).     \tag{7}
$$
Here $t,y,z$ and then the last label $d$ are determined in order, or the sample is dropped. The successful mass is $1/16+o(1)$, since the four inputs $x,t,y,z$ form exactly an ordered four-cycle of the half-cut shadow $G$. No label distinctness is needed. By the actual instances of (2) one has
$$
                         A_d X_x\simeq A_i A_j X_x.               \tag{8}
$$
Indeed $A_j X_x\simeq X_y$ and $V_i X_y\simeq Z_z\simeq V_d X_x$. Each of the four actual edges leaves at most $n^2$ choices for the rest of (7) as witnessed by the four-cycle.

Independently repeat this experiment **at the same $x,o$**, giving $j',i',d'$. Keep both successes without renormalizing. The retained mass is at least $(1/16+o(1))^2$ by Jensen. For fixed $x,o$, any prescribed closing label $d$ has subprobability at most $1/n$. To see this choose $j$, recover $y$ and use $z=P_d x$ to recover $i$. Thus the following are all dominated by the uniform law on the listed arguments:
$$
 \begin{array}{ll}
 (x,o,d,d'), & (x,o,i,j,i',j'),\\
 (x,o,d,i',j'), & (x,o,d',i,j).
 \end{array}                                                     \tag{9}
$$
No such assertion is needed for $(x,o,d,i,j)$. In particular the closing label is never swapped past one of its own two generating labels.

Use (6) on the first law of (9). It gives
$$
                        A_d A_{d'} X_x\simeq -A_{d'}A_d X_x.
$$
On the other hand (8), **two** swaps by the third law of (9), and then (8) again give
$$
    A_d A_{d'}X_x
        \simeq A_d A_{i'} A_{j'} X_x
        \simeq A_{i'} A_{j'} A_d X_x
        \simeq A_{i'} A_{j'} A_i A_j X_x .
$$
In the other order use the fourth law of (9) to get $A_i A_j A_{i'} A_{j'} X_x$. These two length-four products agree up to vanishing error by **four** swaps on the second law of (9). We have obtained both signs of the same equality. Since every $A$ preserves $L^1$, the unnormalized integral of $\|X_x\|_1$ on double successes tends to zero.

But for every $x$,
$$
           \|X_x\|_1\ge\langle X_x,g^x\rangle=\|X_x\|_2^2 .
$$
The equality holds because $D$ is also the projection on the **column index** of $g$. These row energies equal $B+o_{L^1(x)}(1)$ by [one product (4)](ramsey/one-product.md). The positive retained mass and the bound on its $x$ marginal force $B=o(1)$, proving (1).

## 5. Immediate consequences

At global $K_3^Y=o(1)$ the same argument gives the uniform statement
$$
 \lim_{\delta\downarrow0}\limsup_n
    \max_{\substack{1\le r\le n\\\min(B_f(r),B_h(r))\le\delta}}
                B_g(r)=0,                                        \tag{10}
$$
where an empty maximum is zero. Otherwise choose a maximizing rank on a contrary subsequence. In particular, if some moving rank has a fixed positive input energy and a vanishing adjacent head then $\liminf K_3^Y>0$ (assuming the input energy has positive liminf).

On every triangle list with its own multiplicity $m$ and $\min(B_f(r),B_h(r))=o(1)$, (1) and [adaptive triangles §§1,5](adaptive-triangles.md) give $m/r\to\infty$ in occurrence measure when $K_3^Y=o(1)$. This removes $R=r^{o(1)}$ from [projected resampling (8)](projected-resampling.md). At $r=\lceil\sqrt n\rceil$ both conditions in [adaptive triangles (10)](adaptive-triangles.md) on the two signs now follow from just the adjacent one under a contrary hypothesis. Hence
$$
       N=O(n^{5/2}),\quad
       \min(B_f(\lceil\sqrt n\rceil),B_h(\lceil\sqrt n\rceil))=o(1)
                  \quad\Longrightarrow\quad\liminf K_3^Y>0.        \tag{11}
$$
This conclusion concerns a six-edge reversal statistic. It does not assert an unconditional positive reversal probability or a density gap.

## 6. Finite accounting

[DATA] [Integer checks](code/check_codex_anticommuting_paths.py) enumerated 22,554 paths and 660,912 ordered pairs of paths on 90 partial Latin squares, including diagonal cases. The script compares the one-path count with the shadow four-cycle count, tests the four edge loads and all four projected laws of (9), and checks the signed triangle inequality along the nine swaps and four expansions on 13,459 samples. It also checked the left-projection orthogonality identity in 2,700 cases. These are checks on the finite bookkeeping, not on the limiting hypotheses.

**Update.** [Marked paths (8)](marked-paths.md) drops the extra count bound in (11), using the same hypothesis on one adjacent head.
