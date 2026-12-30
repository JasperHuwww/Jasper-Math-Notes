# The two input products at a missing centre

[PROOF, provisional hand proof] The path parity in [centre split §6](centre-split.md) has a consequence for arbitrary rectangles in either input product. It requires only the half regime and $N=o(n^3)$. We use no hypothesis about $K_+$.

**Continuation.** [Column masks](column-masks.md) uses the same path identity on bounded multiplicities and proves positivity of both centre signs for $M=O(1)$ without the product-norm condition.

## 1. Statement

Use its notation $K_-,Q_\tau,Q_*=n^{-3}\sum_\tau Q_\tau,D_4,M$ for output $Y$. With actual matchings $P_b:A_b\to B_b$ and inverses $T_b$, use full $n$ by $n$ grids, padding with zero,
$$
  U_i(p,b)=1_{A_b}(i) f(p,b)g(p,P_b i),\qquad
  U'_t(z,s)=1_{B_s}(t) h(s,z)g(T_s t,z).
$$
For such a matrix $R$ set
$$
   \nu(R)=n^{-2}\max_{\alpha,\beta}\sum_{p,s}\alpha(p)\beta(s)R(p,s)
$$
over real weights of magnitude at most one. Let $m_i(p)=(2/n)\sum_b U_i(p,b)$ and $m'_t(z)=(2/n)\sum_s U'_t(z,s)$. These are the overlay biases at the two input parts. Put
$$
    B=\mathbb E_i\nu(U_i)+\mathbb E_t\nu(U'_t),\qquad
    A=\mathbb E_{i,p}|m_i(p)|+\mathbb E_{t,z}|m'_t(z)|.
$$
Then
$$
 \boxed{\quad A\le 16 Q_*+256K_-+o(1),\qquad
          B\le 16Q_*+256 K_-+o(1).\quad}                           \tag{1}
$$
In particular at $D_4M=o(1)$ any positive lower limit of $B$ suffices for positive probability at **both** centre signs. Indeed $Q_*\le2\sqrt{D_4M}$ and $K_+\ge1/192-o(1)$ there by [centre split (1)](centre-split.md). A positive lower limit of the sum of the mean squares of the two input biases suffices as well, since these biases are bounded by one up to vanishing mean excess. The earlier criterion in centre split (10) uses the **output** bias.

## 2. Two disjoint error budgets

Use triangles
$$
              (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
with all three outer pairs missing, and test at $p\in A_b$ with $z=P_b p$. Set $W=g(p,c)g(a,z)$. Define $E_Z$ to be the number of records with $G(p,t)=1$ and $W\ne h(s,z)$, divided by $n^4$. Define $E_X$ by interchanging $X,Z$. Thus its records satisfy $G(r,z)=1$ and $W\ne f(p,s)$.

By the angle flip at $b$, these two tests partition the records up to $o(n^4)$ errors. Their combined error is exactly the symmetric difference between the positive $W$ set and the union of the two baseline sets for the negative centre sign, at this same accuracy. In the normalizations here this says
$$
                    E_X+E_Z=Q_*/4+4K_-+o(1).                     \tag{2}
$$
For clarity the positive set has size $1/32+Q_*/4+o(1)$, the baseline has size $1/32+o(1)$ and the baseline outside the positive set has size $2K_-+o(1)$ by [centre split (3)](centre-split.md). This proves (2), even if some individual $Q_\tau$ are negative.

## 3. Remove a varying path rectangle

Fix $t,b$ with $H(b,t)=1$ and $r=T_b t$. In $U'_t$ take the rectangle
$$
       z\in B_b,\ G(r,z)=0,\qquad
       s\ \text{with}\ H(s,t)F(r,s)=1.
$$
On this rectangle put $p=T_b z,\ a=T_s t,\ c=P_s r$. Up to $o(n^4)$ errors in total, the rectangle gives the records for the $Z$ test before requiring failure. Indeed $G(p,t)=1$ by the flip at $b$. The three missing outer pairs follow from the three angles in the displayed triangle. For each of these angles the completion is determined by the two edges and their specified order. This leaves only the extra test row, costing at most $n$. An error at the test angle at $b$ leaves at most $n$ choices of $s$. Conversely the same test angle suffices to put such a record on the rectangle.

The correct path sign there reads
$$
                       U'_t(z,s)=g(T_b z,P_s r).                   \tag{3}
$$
The right hand side is a submatrix of $g$ on two **injectively** parametrized axes. Its sum against any separated bounded tests is $o(n^2)$ uniformly by cut discrepancy. In particular with any $\alpha_t(z),\beta_t(s)$ of magnitude at most one, the absolute value of
$$
  \mathbb E_{t,b,z,s} H(b,t)H(b,z)(1-G(T_b t,z))F(T_b t,s)
                                  \alpha_t(z)\beta_t(s)U'_t(z,s)
$$
is at most $2E_Z+o(1)$. Undefined entries contribute zero.

First replace $F(T_b t,s)$ by $1/2$. For fixed $t,z$ the $s$ test $\beta_t(s)U'_t(z,s)$ is independent of $b$. The rest is a bounded test on $b$ and $b\mapsto T_b t$ is injective where defined. This costs $o(1)$ uniformly, without a regularity assumption on $U'_t$. Next,
$$
 \mathbb E_b H(b,t)H(b,z)(1-G(T_b t,z))
                  =\tfrac18(1-m'_t(z))+o_{L^1(t,z)}(1).           \tag{4}
$$
Expand $4H(b,z)(1-G(T_b t,z))=1+h(b,z)-g(T_b t,z)-h(b,z)g(T_b t,z)$ on defined indices. The constant uses degree concentration, both linear terms use cut discrepancy at fixed $t$ in mean absolute error over $z$, and the product gives the row mean shown. The factor $1/8$ includes the matching density at $t$.

Taking the maximizing tests at each $t$ and using (4) proves
$$
             \mathbb E_t \nu((1-m'_t)U'_t)\le32 E_Z+o(1),         \tag{5}
$$
where multiplication is on rows. The dual estimate costs $32E_X+o(1)$.

## 4. Remove the row weight

Use $\alpha_t(z)=\operatorname{sign} m'_t(z)$ and $\beta_t=1$ in the left hand side of (5). The resulting value is
$$
          \tfrac12\mathbb E_{t,z}|m'_t(z)|
                     -\tfrac12\mathbb E_{t,z}m'_t(z)|m'_t(z)|
               =\tfrac12\mathbb E_{t,z}|m'_t(z)|+o(1).
$$
The second term cancels under exchange of $t,z$ by [reverse words (7)](reverse-words.md), since the odd function $x|x|$ is Lipschitz on $[-2,2]$. Thus the absolute mean costs at most $64E_Z+o(1)$. Also
$$
       \mathbb E_t\nu(m'_t U'_t)
           \le\mathbb E_{t,z}|m'_t(z)|\frac{\#\{s:H(s,t)=1\}}{n}
           \le32E_Z+o(1)
$$
by the same bound and degree concentration. Add (5) to obtain the unweighted norm bound. Sum with the dual and use (2), proving (1).

This argument has no assertion about the sizes of the individual representation sets. In particular at small $D_4M$ it leaves open the case of two vanishing product norms and small output bias. Even positivity at both centre signs would not imply a strict half gap by itself.


[DATA] [check_codex_missing_paths.py](code/check_codex_missing_paths.py) verified the partition on 16,552 tests, the correspondence for 8,315 path records including 4,206 failed comparisons, and 135,766 weight expansions on 12,073 partial squares. The finite code keeps the angle exceptions separate. It does not estimate the asymptotic cut errors.

