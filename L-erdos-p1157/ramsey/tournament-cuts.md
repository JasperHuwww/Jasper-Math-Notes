# A fixed tournament cannot predict the arcs up to one directed cut

[JOINT PROOF, provisional hand proof] The combinatorial result in §§1–3 uses no centre hypothesis. The score gain in §4 needs a vanishing occupied-centre count and has an explicit error for the missing sign. We use [prism errors (1)](prism-errors.md), [centre split §§2–3](../centre-split.md) and [cycle bias §2.1](cycle-bias.md).

## 1. Statement

Use a partial Latin square on $X,Y,Z$ of order $n$ at half density with $N=o(n^3)$ as in [half cap §7](../half-cap.md). For each $t\in Z$ put $V_t=\{b:H(b,t)=1\}$. Orient a tournament $T_t$ on these **labels** by
$$
                  b\to s\quad\text{if } F(T_b t,s)=1,
$$
where $T_b t$ on the right is the inverse matching at $b$. Repair the $o(n^3)$ failures of unique orientation arbitrarily. In original mean $|V_t|=n/2+o(n)$ and $T_t$ has cut discrepancy $o(n^2)$ from density $1/2$. This uses the cut of $F$ and injectivity at $t$. All comparisons below also apply upon interchanging $X,Z$.

Fix **any** tournament $R$ on $Y$ which may vary with the host but is common to all $t$. Mark the arcs $G_t$ of $T_t$ disagreeing with $R$. For arbitrary partitions $V_t=A_t\sqcup B_t$ let $X_t$ count marked arcs outside the directed cut $A_t\to B_t$. Then
$$
 \boxed{\quad \mathbb E_t X_t \ \ge\ n^2/448-o(n^2).\quad}         \tag{1}
$$
In particular for a uniform ordered directed three-cycle in the family of matchings the probability that its first two arcs are marked is at least
$$
                          \boxed{\ 1/3136-o(1).\ }                 \tag{2}
$$
The cycle law uses all $t$ together and distinguishes a first vertex. There is no randomness assumption on the tournaments.

## 2. Comparing two matchings

Write
$$
              d_{bs}=\frac2n\sum_{i\in A_b^{\rm row}}
                             f(i,s)h(s,P_b i)
$$
where $A_b^{\rm row}$ is the row domain of the matching. Up to $o(n)$ in absolute pair mean, the count of $t$ with $b\to s$ in $T_t$ is $n(1+d_{bs})/8$. Indeed count the positions with $F(i,s)=H(s,P_b i)=1$ on this matching, using the two marginal cuts. This also proves skew of $d$ up to vanishing absolute mean error by the codegrees of $H$.

For any $S\subseteq Y$ the mean count of marked arcs induced on $S$ therefore satisfies
$$
              \mathbb E_u |G_u[S]|\ \ge\ |S|^2/112-o(n^2).        \tag{3}
$$
For each unordered pair use the smaller direction count, then apply $\mathbb E_{b,s\in S}|d_{bs}|\le6/7+o(1)$ from prism errors (1) on dense squares. Small sets cost $o(n^2)$ along any subsequence with $|S|/n\to0$, proving the uniform assertion by contradiction. In particular $S$ may be a function of a different matching $t$ before averaging over $u$.

Write $X_t=S_t+D_t$ where $S_t$ counts marked arcs internal to the two parts and $D_t$ marked arcs directed from $B_t$ to $A_t$. For any arc set $J$ write $J[U]$ for its restriction to endpoints in $U$. For counts use the same notation on the counted arcs. The mean number of marked arcs at $u$ internal to the partition at $t$ is
$$
        L=\mathbb E_{t,u}(|G_u[A_t]|+|G_u[B_t]|)
           \ \ge\ \frac{1}{112}\mathbb E_t(|A_t|^2+|B_t|^2)-o(n^2)
           \ \ge\ n^2/896-o(n^2).                               \tag{4}
$$
Here $u,t$ are independent uniform symbols.

To bound $L$ from above, fix a part $C=A_t$ or $B_t$. On the rectangle $(C\cap A_u)\times(C\cap B_u)$ both $T_u,T_t$ are defined. The difference between the forward and backward counts of marked arcs of $T_u$ across this rectangle equals the forward count in $T_u$ minus the forward count in $R$. Replacing $R$ by $T_t$ costs at most the number of marked arcs of $T_t$ on that rectangle. After replacement the difference is bounded in absolute value by the sum of the two cut discrepancies. Thus the total crossing count of $G_u$ there is at most twice its backward count plus the replacement cost and the cut errors. Summing over the two choices of $C$, and adding the internal count at $u$, gives
$$
    |G_u[A_t]|+|G_u[B_t]|
     \ \le\ S_u[V_t]+2D_u[V_t]+S_t[V_u]+o_{L^1(t,u)}(n^2).       \tag{5}
$$
The replacement cost counts only arcs internal at $t$. Keeping this distinction is useful for the constant.

For **any** prescribed families of arc sets $J_u$,
$\mathbb E_{t,u}|J_u[V_t]|=\mathbb E_u|J_u|/4+o(n^2)$.
This follows from the absolute pair-mean codegree estimate for $H$ before inserting any bounded mark depending on $u$ and the endpoints. Hence $L\le\mathbb E_t X_t/2+o(n^2)$, proving (1).

## 3. Adjacent arcs

For each label in $V_t$ let $a,b$ be its outgoing and incoming counts of marked arcs in that matching. Put the label on side $A_t$ if $a\ge b$ and on side $B_t$ otherwise. Every marked arc missed by this directed cut contributes at least once to the sum of the minima. Thus
$$
 \mathbb E_t\sum_{V_t}ab
 \ \ge\ \frac{(\mathbb E_t\sum_{V_t}\min(a,b))^2}{\mathbb E_t|V_t|}
 \ \ge\ \frac{(n^2/448)^2}{n/2}-o(n^3).
$$
For each middle vertex close the path from the incoming set to the outgoing set by a reverse arc. The cut of $T_t$ gives half the product up to $o(n^3)$ after summing and averaging. The mean number of ordered directed cycles is $n^3/64+o(n^3)$, by the three cuts or the degree formula. This proves (2). The bound is unchanged after deleting cycles using a repaired arc or an arc without three outer holes, since there are $o(n^3)$ such arcs.

## 4. A quantitative score gain

Use $K_+^Y=o(1)$ and the original uniform triangle measure of [cycle bias §1](cycle-bias.md). Define
$$
                 e=\mathbb E 1_G(1-Q_\tau),\qquad \mu=\mathbb E Q_\tau,
$$
where $G$ is disagreement with $R$ on the ordered pair of labels $b\to s$ of that triangle. This is the **same mark** at the transposed arc since the middle and internal labels are unchanged. Then for every $R$,
$$
             \boxed{\quad \mu+e\ge\frac13+\frac1{6272}-o(1).\quad} \tag{6}
$$
Equivalently, if all disagreements are given score one, the full mean clears $1/3$ by an explicit amount.

In either orientation, on a directed cycle the three test signs $W$ have product one by [centre split §3](../centre-split.md). Write $z$ for the probability of all three being positive, averaged between the two orientations. Write $q$ for the conditional probability of a positive test on a cycle through the specified arc, one function per orientation. The two arc marginals differ from the original law by $o(1)$ in total variation, since cyclic completion counts are $n/8+o(n)$ in mean. [Cycle bias (5)](cycle-bias.md) gives $Q_\tau=(q_X+q_Z)/2+o_{L^1}(1)$, using just the baseline and the two cyclic classes of nonbaseline tests. Therefore
$$
              \mu=1/3+2z/3+o(1).
$$
When the first two arcs are marked, either all signs are positive or at least one of these two arcs has negative sign. By (2), a union bound, rotation, and the same two arc marginals,
$$
                         1/3136\le z+2e+o(1).
$$
These relations give (6).

Choose $R$ to orient by the larger of $d_{bs},d_{sb}$, with ties arbitrary. On disagreements $d_{bs}\le0$ up to vanishing mean excess. If also $K_-^Y=o(1)$, then on these occurrences $Q_\tau\ge1/2-o(1)$ in mean deficit. Indeed both active tests in [centre split (3)](../centre-split.md) hold for both signs, leaving negative $W$ only where $I=J=0$ up to $o(n^4)$ errors. This has matching mass $(1+d_{bs})/4+o(1)$ in mean by the marginal cuts. Thus $Q_\tau\ge(1-d_{bs})/2-o(1)$.

For any fixed $0\le x<1/2$ we obtain
$$
      \boxed{\quad
       x+(1-x)\Pr_{\rm orig}(Q_\tau>x)
           \ \ge\ \frac13+\frac1{6272}-o(1)
                          \qquad(K_3^Y=o(1)).\quad}                \tag{7}
$$
Indeed in mean the threshold upper bound on $Q$ is also an upper bound after replacing the score on disagreements by one. In particular the fraction above $1/4$ is at least $1/9+1/4704-o(1)$.

If only the occupied sign vanishes, the right side in (7) may be reduced by $64K_-^Y(1-x)/(1/2-x)$. For the deficit of $(1-d_{bs})/2$ from the active tests, the negative active mass is at most $2K_-^Y n^4+o(n^4)$ by the two instances of centre split (3). Multiply by $4/n$ and divide by $M_0\sim n^3/8$, giving $64K_-^Y+o(1)$. On a marked occurrence below or at the threshold the deficit is at least $1/2-x$ up to the mean errors. Each such occurrence costs $1-x$ in the threshold upper bound.

## 5. Application after a fresh deletion

In the binary interior saturation case of [typed centres §§3–4](typed-centres.md), with either vanishing sign in the parent, the child $A=1,B=S=0$ has both signs vanishing. Apply (7) internally at $x=1/4$. The same full score comparison and multiplicity transfer as in [typed probes §7](typed-probes.md) apply. This type has original mass $1/8+o(1)$. Thus for every fresh deletion of at most a quarter of the occurrences, every fixed $C,\epsilon>0$ and the **remaining** multiplicities,
$$
 \boxed{\begin{split}
 \Pr_{\rm orig}(\text{survives},\ m>CL/r,\ Q_\omega>1/8-\epsilon)
                     &\ge 7/18+1/37632-o(1),\\
 \Pr_{\rm orig}(\text{survives},\ m>CL,\ Q_\omega>1/8-\epsilon)
                     &\ge 1/72+1/37632-o(1).
 \end{split}}                                                      \tag{8}
$$
The direct mark argument (1)–(2) does not assume saturation. The application (8) does. Neither implies a strict half-density gap.


## 6. Finite accounting

[DATA] [Checks](check_tournament_cuts.py) use 114 boards in both input orders, with a bias-oriented reference tournament and an independent one. Among 456 families, the checks included 36,480 rectangles in (5), 2,736 partitions by the larger degree, 5,623 ordered closed paths, 7,752 incidence expansions and 32 cycle sign and mark assignments. The checks keep the cut errors and count the 5,815 repaired arcs separately. None of the finite boards is assumed to obey the limiting hypotheses. The final constants were recomputed over rationals.
