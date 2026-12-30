# Simultaneous path-free deletion at a quarter forces a label cut

[JOINT PROOF, provisional hand proof] The structural statement uses only the full half regime of [centre split §1](../centre-split.md) with $N=o(n^3)$. It is independent of the two reversal counts. The application uses $K_+=o(1)$ and [label cycles (11)](label-cycles.md). This is a different use of the shared start cell from [cycle transport §2](cycle-transport.md).

## 1. Statement

Use the full uniform occurrence law on the triangles with missing outer pairs. Write each occurrence in the following order, with the middle cell first,
$$
      v=(r,b,t),\quad v_X=(a,s,t),\quad v_Z=(r,s,c).
$$
In the symbol matching the arc goes from $v$ to $v_X$, in the row matching from $v$ to $v_Z$. Both end labels are $s$. For arbitrary fractional omissions $0\le D_\tau\le1$ let $e=\mathbb E_\tau D_\tau$. For $O=X,Z$ write $H_O=\mathbb E D_fD_a$ for the two consecutive arcs in a uniform directed cycle in that orientation, as in [opposite cuts §4](opposite-cuts.md). Equivalently, up to $o(1)$, $H_O$ is the actual cell average of the outgoing omitted fraction times the incoming omitted fraction in that orientation. The outgoing proportions agree in the two orientations.

Suppose
$$
                       e\ge1/4-o(1),\qquad H_X+H_Z=o(1).          \tag{1}
$$
Then $e=1/4+o(1)$ and there is a partition of the labels $Y=B\sqcup L$, with $|B|,|L|=n/2+o(n)$, such that
$$
              \boxed{\quad\mathbb E_\tau
                 |D_\tau-1_{\{b\in B,\ s\in L\}}|=o(1).\quad}     \tag{2}
$$
The converse holds as well. This does not require the deleted occurrences to be determined by the labels initially. Having just one small adjacent product is insufficient for the proof.

## 2. A single cell mark for both cuts

At cell $v$ let $x_v$ be its outgoing omitted proportion and $y^X_v,y^Z_v$ its incoming omitted proportions. Use zero at empty denominators. These refer to the full arc lists. The count of arcs leaving any given cell is identical in the two lists by the occurrence bijection. Using the full cut replacement of [cycle transport §2](cycle-transport.md) at the closing arc, in the uniform cell law
$$
              \mathbb E_v x_v(y_v^X+y_v^Z)=H_X+H_Z+o(1).
$$
Dividing by the full incident counts instead of the typical $n/4$ costs $o(1)$ in mean by degree concentration. The same holds for any other use of bounded vertex marks below.

Take the common cell set $S=\{v:x_v\ge y_v^X+y_v^Z\}$ and $T=E\setminus S$. The total omitted mass not going from $S$ into $T$ in **both** orientations is bounded by
$$
       \mathbb E_v \min(x_v,y_v^X+y_v^Z)+o(1)=o(1)
$$
by the union bound at the two ends and Cauchy. Each full forward cut has mass at most $1/4+o(1)$ by the tournament cut estimate, as in opposite cuts §4. Hence both full cuts differ from $D$ by $o(1)$ in mean absolute value. They are balanced on almost every matching in each orientation, since the mark proportion $p$ there contributes $p(1-p)=1/4-(p-1/2)^2$. In particular the $XZ$ projection $A$ of $S$ has degree $n/4+o(n)$ in absolute mean on both sides. We will only need its row degrees.

At every occurrence where $v\in S$, the two ends therefore have the same mark apart from $o(n^3)$ exceptions. Regard a cell label $s$ as fixed. For $(r,t)$ with $A(r,t)F(r,s)H(s,t)=1$, the two ends are exactly the cells of label $s$ at $r$ and at $t$. The assertion applies on all but $o(n^3)$ such triples. Indeed coincident cells cost $O(n^2)$ and a forbidden outer pair costs one failed angle with all three cells recovered from it. This is the ordinary translation between shadow triangles and the full list.

## 3. A label with both marks

Write $R_s^+,Z_s^+$ for the sets of rows and symbols of $S$ at label $s$, and $R_s^-,Z_s^-$ for those of $T$. By Latin uniqueness their fractions within the full parts are $a_s,a_s,b_s,b_s$ respectively, with $a_s+b_s=1/2+o_{L^1(s)}(1)$. For $\sigma=+,-$ write $u_s=a_s,b_s$ respectively. In absolute mean over $s$ we claim
$$
 \begin{split}
      \mathbb E_{r,t} 1_{R_s^\sigma}(r) 1_{Z_s^\sigma}(t) A(r,t)
                                      &=u_s/8+o_{L^1(s)}(1),\\
      \mathbb E_{r,t} 1_{R_s^\sigma}(r) 1_{Z_s^\sigma}(t) G(r,t)
                                      &=u_s^2/2+o_{L^1(s)}(1).
 \end{split}                                                      \tag{3}
$$
The second is the cut of $G$. For the first, by §2 we may replace $1_{Z_s^\sigma}(t)$ by $H(s,t)$ as the newly included terms have different end marks. At each fixed $r$ the cut of $H$ replaces $H(s,t)$ by $1/2$ against $A(r,t)$ and any function of $s$ bounded by one, including the test for the sign of the error times $1_{R_s^\sigma}(r)$. Use the row degrees of $A$ to finish. This argument makes no quasirandomness assumption on the marked subgraph $A$.

Because $A\le G$, the negative part of $u_s^2/2-u_s/8$ has mean $o(1)$ for either choice of mark. Fix $\xi>0$. On $J=\{s:\min(a_s,b_s)\ge\xi\}$ both fractions must consequently be $1/4+o(1)$ in full-denominator mean, as each is at least $1/4$ up to vanishing mean deficit and their sum is $1/2$ up to vanishing mean error. Subtract the two lines of (3) for the minus sign. We obtain
$$
     \sum_{s\in J}\sum_{r\in R_s^-,\,t\in Z_s^-}
                               (G(r,t)-A(r,t))=o(n^3).          \tag{4}
$$
This has a useful diagonal obstruction. Form the tripartite graph of the three shadows of the actual $T$ cells whose label lies in $J$. Its triangles are counted by the left side of (4) or a subset of it, since the $XZ$ projection lies in $G-A$. Yet the actual cells are edge-disjoint triangles by linearity. The [tripartite triangle removal lemma, Tao Theorem 1.1](https://arxiv.org/pdf/math/0503572#page=1) now implies that these cells number $o(n^2)$. There are at least $\xi n$ per label in $J$, so $|J|=o(n)$. This rules out the balanced mixed case. The diagonal cells themselves cannot simply be substituted into an assertion with $o(n^3)$ exceptions.

Let $\xi$ decrease to zero to get $\mathbb E_s\min(a_s,b_s)=o(1)$. Round $S$ by choosing $B=\{s:a_s\ge b_s\}$ and $L=Y\setminus B$. This changes only $o(n^2)$ cells. The total size of $S$ and the label degrees give $|B|=n/2+o(n)$. Each changed cell belongs to at most $3n$ occurrences over the three roles. This proves (2). Conversely a balanced label cut has mass $1/4+o(1)$ by either matching cut and the label degrees in typical matchings, using the shadow cut to count the marked vertices. No two consecutive arcs of that cut occur together. Both conclusions tolerate vanishing mean changes by the cycle marginal law.


## 4. A quarter-deletion result at a polynomial scale

Assume in addition $K_+=o(1)$. Write $v_*=n/(1+N/n^2)$ and $M_0$ for the original list size. For an actual set of deletions satisfying (1) let $m_R$ be the remaining multiplicity. For any fixed $C_0>0$ and $\gamma>0$ with $b_0=2.867\sqrt\gamma<1/75$,
$$
  \boxed{\quad
     \liminf \frac1{M_0}
       \sum_\omega (m_R(\omega)-\lfloor C_0 v_*^\gamma\rfloor)_+
            \ \ge\ \frac{1/75-b_0}{2(1.60-b_0)} .
  \quad}                                                         \tag{5}
$$
In particular for $\gamma=1/51200$ this is strictly greater than $1/5000$. The left side lower bounds the original proportion surviving at tips with remaining multiplicity above the displayed cap. The same excess estimate works for fractional omissions.

To prove this take separately the two full occurrence lists with $b,s\in B$ and $b,s\in L$. Each has original mass $1/4+o(1)$ and loses only $o(M_0)$ occurrences by (2). Apply [label cycles (11)](label-cycles.md) to each square **before** the deletion, using its own multiplicities. At limiting density $1/2$ one may take $\Delta_0=1/75$ in the limiting inequality by first using each fixed $\rho_0<1/2$ and then taking the supremum. Rounding the cap down cannot reduce the excess. Deleting a unit costs at most a unit of excess. The two tip families are disjoint by their outer label $b$, and any additional occurrences can only increase the sum. This proves (5).

The result has a fixed-tolerance consequence. At $\gamma=1/51200$ there exists a constant $\zeta>0$ such that, if $|e-1/4|+H_X+H_Z\le\zeta$ eventually, the lower limit in (5) is at least $1/5000$. Otherwise diagonal selection gives (1) and a lower limit at most $1/5000$, a contradiction. This works for each fixed $C_0$. To obtain the same tolerance for all fixed $C_0$ use in the contradiction a slightly larger exponent for which the strict numerical margin persists, so that a cap with a varying fixed constant can be dominated by selecting an order sufficiently far along each sequence. This does not evaluate $\zeta$. It gives a necessary positive adjacent omission count in **at least one** orientation on any sequence of exact quarter deletions destroying the indicated tail.

The result does not assume the mean score is near $1/3$, or constrain the scores of the deleted occurrences. The simultaneous path condition in (1) is substantive. Uniformly scattering omissions with probability $1/4$ would give an adjacent product around $1/16$ in each orientation. Also (1) uses a lower bound on omitted mass. Below $1/4$ a proper subset of a cell cut need not be close to a full label cut.


## 5. Checks

[DATA] [Finite tests](check_common_cuts.py), seed 1157499, checked 231 markings, 3,696 shadow expansions, 328 actual cut disagreements, 5,025 additional angle corrections, 2,605 edge-disjoint diagonals among 4,353 marked graph triangles and 462 roundings. The tests keep the corrections explicitly. They do not prove removal, cut convergence or the asymptotic posterior estimate. For the numerical consequence, $2.867^2/51150<.01268^2$ and $(1/75-.01268)/(2(1.60-.01268))-1/5000=493/85035000$. This supplies the spare exponent used in the fixed-tolerance claim.

