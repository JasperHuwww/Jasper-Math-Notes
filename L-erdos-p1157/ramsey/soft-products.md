# Vanishing pair counts on products of transitive Markov kernels

[PROOF, provisional hand proof.] The exact independent-set precedent is [H. Zhang, Independent Sets in Direct Products of Vertex-transitive Graphs, pp. 6–7](https://arxiv.org/pdf/1007.0797#page=6). We use a penalty for the actual pair count and a pointwise comparison of the two one-coordinate degrees. The bounds allow loops, small edge weights and growing underlying spaces. No novelty claim.

## 1. A finite inequality

Let $A,B$ be finite symmetric Markov matrices, each invariant under a transitive permutation group on its space. Use uniform probability measures, and write $e_A(f)=\langle f,Af\rangle$. Put
$$
          P_A(t)=\max_{0\le f\le1}\big(\mathbb E f-t e_A(f)\big),
                       \qquad t>0 .
$$
For $0\le F\le1$ on the product, we have
$$
       \boxed{\quad\mathbb E F\le
          \max\{P_A(t),P_B(t)\}+2t\sqrt{e_{A\otimes B}(F)}.\quad}     \tag{1}
$$
In particular $P_{A\otimes B}(T)\le\max(P_A(t),P_B(t))+t^2/T$ for $T>0$.

First on one space take $0\le w\le 1$ and $0\le X\le w$. Let $O$ be a uniformly translated maximizer for $P_A(t)$. Test $X+(1-w)O$ and average over translates. The expected linear term from $(1-w)O$ is $\mathbb E(1-w)\,\mathbb E O$. Its expected internal edge count is at most $\mathbb E(1-w)e_A(O)$ by dropping $1-w$ at one end and using transitivity of the rooted statistic $O\cdot AO$ after translation. The two cross terms are at most $2\langle AX,1-w\rangle$. Rearrangement gives
$$
      \mathbb E X\le P_A(t)\mathbb E w+
                    t\{e_A(X)+2\langle AX,1-w\rangle\}.             \tag{2}
$$

Now let $A,B$ act on the two separate coordinates and put
$$
     a=AF,\quad b=BF,\quad z=1_{\{a\le b\}},\quad X=zF,\quad Y=(1-z)F,\quad w=X+(1-z)(1-F).
$$
Thus $1-w=Y+z(1-F)$. Apply (2) on every first-coordinate slice to $X,w$ and on every second-coordinate slice to $Y,1-w$. In the first cost use
$$
      e_A(X)+2\langle AX,Y\rangle
                   =2\langle X,a\rangle-e_A(X)\le2\langle X,a\rangle.
$$
The corresponding second cost is bounded by $2\langle Y,b\rangle$. Their sum is at most $2\mathbb E F\min(a,b)$. Outside the mark the assignment is reversed. The remaining costs are
$$
     2\mathbb E(1-F)\big[z AX+(1-z)BY\big]\le2\mathbb E(1-F)\min(a,b)
$$
by $AX\le a,BY\le b$. Thus the total cost is at most $2\mathbb E\min(a,b)$, bounded by $2\sqrt{\mathbb E ab}=2\sqrt{e_{A\otimes B}(F)}$ by Cauchy, symmetry and commutation of the two coordinate operators. This proves (1). Maximizing $2t\sqrt e-Te$ gives the other assertion. Choosing $w=z$ everywhere would charge the larger degree off the mark.

## 2. Product rule

For a nonempty family $\mathcal A$ define $\rho(\mathcal A)$ as the supremum of limiting means on sequences from the family with $e_A(f)\to0$. Then
$$
               \rho(\mathcal A)=\lim_{t\to\infty}
                                   \sup_{A\in\mathcal A} P_A(t).
$$
The limit exists by monotonicity. A vanishing sequence gives one direction with $t$ fixed. For the other, near maximizers as $t\to\infty$ have edge counts $O(1/t)$ and means at least their scores. Fractional marks can be replaced by indicators by thresholding at a slowly decreasing positive level. Consequently
$$
          \rho(\mathcal A\otimes\mathcal B)=
                         \max(\rho(\mathcal A),\rho(\mathcal B)).    \tag{3}
$$
Indeed (1) gives the upper bound. Pull back marks from either coordinate for the lower bound. This iterates over any fixed number of families. The proof does not give a dimension-free rate for arbitrary growing numbers of factors. At zero edge count on fixed loopless vertex-transitive graphs it recovers the independent fraction in Zhang's theorem.

## 3. Odd-order groups of class at most two

For a finite group $G$ use the crossed walk on $G^2$ given by $(x,y)\mapsto(xg,yg^{-1})$ for independent uniform step $g$. It is symmetric by inversion and transitive by independent left translations. On group products it is the tensor walk. For every fixed odd prime $p$ its threshold on class-at-most-two $p$-groups is $\chi_p$ in [horizontal rings](horizontal-rings.md), without an exponent bound.

The least eigenvalue is at least $-1/p$ on each such group. Indeed pull back to the abelian-by-central cover there, preserving means and quadratic forms for arbitrary real functions. Slice by the fixed coordinate $q$ and condition each endpoint on its central sum. The two lifts are independent given their sum readings. The result is a horizontal average for an alternating biadditive pairing. On each central character the nontrivial alternating quotient has size at least $p^2$ as in horizontal rings §3. Trivial pairings give nonnegative averaging projections. Conditional averaging contracts the squared norm. Hence the lower bound holds on the original group as well.

For a nonempty set $\mathcal P$ of odd primes allow all finite groups of class at most two with prime divisors in $\mathcal P$. The exact vanishing threshold of the crossed count on this class is
$$
                   \boxed{\quad\sup_{p\in\mathcal P}\chi_p .\quad}   \tag{4}
$$
Such a group is the direct product of its Sylow subgroups by nilpotency. Fix $M$. The product of **all** factors with $p>M$ has least walk eigenvalue at least $-1/M$, since every eigenvalue is a product of eigenvalues of modulus at most one and a negative product needs at least one negative factor. For a mark of mean $d$, the crossed count is at least $d^2-d(1-d)/M$ by removing the constant. Thus the whole tail is one family with threshold at most $1/(M+1)$. Apply (3) to that family and the finitely many smaller primes, allowing trivial factors. Let $M$ increase. For the reverse inclusion take any single-prime examples.

Since $\chi_p\to0$ as $p\to\infty$ by the same spectral bound, the supremum is attained if positive. By [horizontal rings (1)](horizontal-rings.md), the threshold is strictly below $1/(2p_0-1)-1/(80p_0^3)$ for $p_0=\min\mathcal P$. In particular it is below $.19818$ on all odd-order groups of class at most two, and below $.11101$ when three is absent. Unrestricted abelian factors of any order can be included since the crossed walk on an abelian group averages over cosets of the antidiagonal subgroup and is positive semidefinite. This gives **two** marked positions. A positive count does not force both matched positions to be marked.

## 4. A stability consequence with unequal thresholds

If $\rho(\mathcal A)>\rho(\mathcal B)$, a vanishing-count sequence with product means tending to $\rho(\mathcal A)$ satisfies $\mathbb E(1-w)\to0$ for the particular assignment in §1. Indeed keep the weighted average of $P_A,P_B$ in (1), take the sequence limit first and then let $t\to\infty$. In particular $\mathbb E Y\to0$ and $\mathbb E z(1-F)\to0$. From $e_A(X)\le\mathbb E F\min(a,b)$ we get $e_A(F)=o(1)$ as well, so the first-coordinate slices have vanishing counts on average. Their means converge in $L^1$ to the first threshold by its definition and the global mean. This does not prove that the slices have a common extremizer.
## 5. Checks

[Exact checker](check_soft_products.py), seed 11571152. It passed 29,779 masks and 107,116 score comparisons with exact optimizers on loopless kernels. Substituting $w=z$ in the cost estimate failed 10,141 comparisons. The computations test the finite allocation and inequalities only.
