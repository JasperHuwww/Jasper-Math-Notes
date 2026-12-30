# Shifted-square obstruction for a growing number of groups

Local extension arising in the independent audit of [Theorem B](orientation-width.md), §9. This extension has not itself received independent review or Lean verification.

**Claim B′.** Keep the integer vertex set $W=\{i\le N:i\equiv1\bmod4,\ i\ \text{squarefree}\}$, orientations of nonzero antipodal pairs modulo $p^2$ for all odd primes $p\le y=(\log N)^k$, and fixed $k>1$. For each vertex, split any subset of the primes into at most $b$ disjoint groups, chosen before seeing the orientation. Let $Q_i$ be a polynomial of **total** degree at most $t$ in the match counts of the groups, nonnegative on the product grid of counts, with value at least one at the all-match endpoint. If
$$
b+t=o(\log N),
$$
then
$$
\max_u\sum_{i\in W} Q_i(\text{counts at }i,u)\ \ge\ N^{1/2-o(1)}.
$$
This remains true for any finite sum of such nonnegative scores at a vertex, allowing a separate grouping for every summand, with only the sum required to be at least one at the endpoint. The bounds $b,t$ must be uniform. The original Theorem B for fixed $b$ and degree $t_0$ in each variable follows by using $t=bt_0$.

## 1. One common experiment

Draw $C$ uniformly from $1,\ldots,N$. Orient each pair toward the unique side, if any, for which the residue modulo $p$ minus $C$ is a nonzero square. Toss independent fair coins on ties. Finally draw $v$ uniformly among $t+1$ equally spaced nodes of $[0.55,0.65]$ (the midpoint for $t=0$), and flip each orientation bit independently with probability $p'=2(0.75-v)\in[0.2,0.4]$. The experiment depends on the uniform degree bound, and is shared by all vertices and all summands.

Fix $i\in W\cap[N/2,N]$ and one grouping. Condition on $C=i-z^2$ for $1\le z\le Z=\lfloor\sqrt N/2\rfloor$. This event has probability $Z/N$, with $z$ uniform. Temporarily remove all primes dividing $i$ and remove empty groups. Write $n_g$ for remaining group sizes, $l_g$ for matches before the flips, and $\Delta_g=l_g-3n_g/4$.

For $p\nmid i$, the two compared residues after shifting are $z^2$ and $z^2-2i$. Uniformly for $z\bmod p$ the probability of agreement is $3/4+O(1/p)$, since $\sum_z\chi(z^2-2i)=-1$ by $(z-a)(z+a)=2i$, and zero values of either side cost $O(1/p)$. Distinct primes are independent under a uniform residue modulo their product, including the independent tie coins. On the interval $[1,Z]$ the single and pair errors are $O(y/Z)$ and $O(y^2/Z)$. Thus
$$
\mathbb E\Delta_g=O(\log(2n_g)+n_g y/Z),\qquad
\operatorname{Var}(\Delta_g)=O(n_g+n_g^2 y^2/Z).
$$
Since $n_g\le y$, $\mathbb E(\Delta_g^2/n_g)=O(1)$ uniformly, even for small groups. By Markov, with probability at least $1/2$ in this conditional experiment,
$$
\sum_g \Delta_g^2/n_g\le C_0 b. \tag{1}
$$
This step avoids any simultaneous pointwise tail bound on the $b$ counts.

## 2. Interpolation dominated by the noise law

Fix a good configuration and a value of $v$. Consider one remaining group with $n=n_g\ge1$, $l=l_g$, $\Delta=\Delta_g$. Its post-flip count is $X=l-U+V$ with independent binomials $U,V$ of sizes $l,n-l$ and parameter $p'$. Write $\mu$ for the law of $X$. Its mean is $vn+(1-2p')\Delta$.

For each integer $0\le j\le n$, we construct a signed functional $L_j$ on the count grid reproducing evaluation of every univariate polynomial of degree at most $j$ at $vn$. Its coefficients satisfy the pointwise bound
$$
|L_j(a)|\le \exp\{A(1+j+\Delta^2/n)\}\,\mu(a),\quad 0\le a\le n, \tag{2}
$$
where $A$ is absolute. Here $L_j(a)$ means the coefficient at the grid point $a$.

If $j+1\ge n/1000$, take $j+1$ consecutive integers in $[0,n]$ containing $\lfloor vn\rfloor$ and use Lagrange interpolation. Each coefficient is bounded by $(j+1)^j 2^j/j!\le\exp(O(j+1))$. Every count has mass at least $0.2^n$ by specifying just one outcome of the flips. This proves (2) in this range.

Otherwise let $d=\lfloor\sqrt{n/(j+1)}\rfloor$. Average the interpolation rules over $d$ disjoint grids
$$
\lfloor vn\rfloor+r+hd,\qquad 0\le r<d,\quad h=0,\ldots,j,
$$
one rule for each $r$. All nodes are in $[0,n]$ and within $\sqrt{n(j+1)}$ of $vn$. At index $h$ the absolute coefficient before averaging is at most $(j+1)^j/(h!(j-h)!)$, and the averaged coefficient is at most $\exp(O(j+1))/d$ since each grid point appears only once.

On these nodes we have
$$
\mu(a)\ge c n^{-1/2}\exp(-C(1+j+\Delta^2/n)).
$$
If $|\Delta|\ge n/40$, the crude $0.2^n$ bound suffices after increasing $C$. Otherwise $0.725n<l<0.775n$. Restrict $V$ to $|V-\mathbb EV|\le\sqrt n$ (probability at least $3/4$). For each such value the required $U=l+V-a$ is within $\sqrt n+\sqrt{n(j+1)}+|\Delta|$ of its mean. Since $n>1000$, the displacement is at most $0.09n$, and both endpoints of the segment from this integer to the mode are at distance $\gg n$ from $0,l$. The mode has mass $\gg1/\sqrt n$ by Chebyshev on an interval of length $O(\sqrt n)$. From the binomial mass ratios $(l-u)p'/((u+1)(1-p'))$, moving $w$ steps from the mode loses at most $O((w+1)^2/n)$ in logarithmic mass throughout this segment. Summing over the indicated values of $V$ gives the bound. Finally $\sqrt n/d\le 2\sqrt{j+1}$, proving (2) with absolute constants.

## 3. Total degree controls the product of interpolation rules

Fix the temporarily removed bits at matches. The probability of this event under the flips is at least $0.2^{\omega(i)}=N^{-o(1)}$ uniformly by $\omega(i)!\le i$. It leaves the remaining independent group counts unchanged. Include the forced matches as constant shifts in the polynomial. Reduce it modulo $\prod_{a=0}^{n_g}(X_g-a)$ separately in each remaining variable by monic division. This preserves grid values and total degree at most $t$, and gives individual degrees at most $n_g$. Call the result $Q$. The reduction is performed before using any real argument.

Write $L_{g,-1}=0$ and $D_{g,j}=L_{g,j}-L_{g,j-1}$, so $D_{g,j}$ annihilates degrees below $j$. For any fixed node $v$,
$$
Q((v n_g)_g)=
\sum_{\substack{0\le j_g\le n_g\\ \sum_g j_g\le t}}
   \left(\bigotimes_g D_{g,j_g}\right)Q .
$$
Indeed the unrestricted product telescopes to the evaluation functional because all individual degrees were reduced. Terms with $\sum_g j_g>t$ annihilate every monomial of $Q$. The coefficient of each remaining tensor functional is bounded pointwise by $\exp(O(b+t))$ times the product law, by (1), (2) and the triangle inequality. There are at most $\binom{b+t}{t}\le 2^{b+t}$ terms. Nonnegativity on the grid now yields
$$
|Q((vn_g)_g)|\le \exp(O(b+t))\mathbb E[Q((X_g)_g)\mid v].
$$
The empty group collection uses the constant polynomial and the unit mass on an empty tuple.

The diagonal polynomial in $v$ has degree at most $t$. Lagrange extrapolation to $v=1$ costs $\exp(O(t+1))$ in absolute coefficient sum, since the mesh for $t>0$ is $1/(10t)$ and the sum is at most $(10t)^t 2^t/t!$. The all-match value is preserved by reduction. Taking expectations over $v$ and using nonnegativity for all configurations therefore gives, for the single common experiment,
$$
\mathbb E Q_i(\text{counts})\ \ge\
\frac{Z}{2N}\,\exp(-O(b+t+1+\omega(i)))\, Q_i(\text{all matches}).
$$
This argument applies summand by summand and includes zero endpoints. Summing over the $\gg N$ vertices of $W$ in the upper half of the interval proves B′.

**Scope.** The claim allows many more than a fixed number of groups, but it does not cover scores with unrestricted dependence on every individual bit or arbitrary signed combinations of group scores. It provides no lower bound for the full asymmetric orientation dual.

