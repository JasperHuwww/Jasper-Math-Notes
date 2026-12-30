# Independent label tests on a common row, including the full additive tensor space

[PROOF, provisional hand proof] Use [marked sign arrays §§1,5](../marked-sign-arrays.md) of p1157. The result below extends §6 there to the tensor power of its hyperplane (5), and allows the permitted subspaces to vary with the entire label tuple. The inputs are a rectangle lower bound for each corner with **one** mark and small-rank approximations to four one-sign tests. We do not assume the simultaneous two-mark assertion.

## 1. Statement

Use the half regime, $N=o(n^3)$ and $K(S)=o(1)$ on a fixed-positive-density label square. On the subsequence of [angular rectangles §6](../angular-rectangles.md), let $R=1+N/n^2\to\infty$ and take $L,L'$ as there. Fix $h\ge1$. At a label $b$ write $A_b$ for the active rows. For $p\in A_b$ let $e=(p,b,P_b p)$ and
$$
      v(p,s)=(f(p,s),2H(s,P_b p)-1)\in\mathcal V=\{++,+-,-+,--\}.
$$
With $b$ suppressed, let $X_v(p,s)$ be the indicator of this value, zero on inactive rows. Denote the four sides of this square by $a$. Write
$$
 M_a(p,s)=1_{\{v(p,s)\in a\}}
  \begin{cases}
     L(p,s)&\text{if }a\text{ fixes the first bit},\\
     L'(P_b p,s)&\text{if }a\text{ fixes the second bit},
  \end{cases}
$$
also zero off the matching.

A vector indexed by $\mathcal V$ is **strictly alternating** if its four signs in the displayed order are $+,-,-,+$ or $-,+,+,-$, with no zero entry. For a real array $\alpha$ indexed by $\mathcal V^h$ impose this condition:

* For each coordinate $j$, the **linear span** of its four-entry lines parallel to $j$ contains no strictly alternating vector.

In particular $\alpha$ may be any vector of the tensor product of $h$ subspaces each avoiding strict alternation. They may depend on $b$ and **all** the labels. For instance one can use the full tensor power of
$$
      \mathcal H=\{\lambda:\lambda_{++}-\lambda_{+-}-\lambda_{-+}
                                    +\lambda_{--}=0\}.             \tag{1}
$$
On the actual signs this is the $3^h$-dimensional coefficient space with basis choosing $1,f,2H-1$ separately in each factor. One may also use coordinate hyperplanes with any one corner omitted. The condition on arrays is closed, since a fixed finite linear combination witnessing a strict alternating vector continues to do so under a small perturbation.

There are orthogonal projections $\Pi_{b,h}$ on rows with maximum rank $R^{o(1)}$, chosen before the edge mark $0\le U(e)\le1$. For independent uniform labels $s_1,\ldots,s_h$ put
$$
 T_\alpha(p,\mathbf s)=\sum_{\mathbf v}\alpha_{\mathbf v}
                 \prod_{i=1}^h X_{v_i}(p,s_i),\qquad
                  u_b=n^{-1}\sum_{p\in A_b}U(e).
$$
All norms on rows use the full probability measure and $U$ is padded by zero. Then for every fixed $\rho>0$,
$$
 \boxed{\quad\lim_{\delta\downarrow0}\limsup_n
  \Pr_{b,\mathbf s}\left\{u_b\ge\rho,\quad
      \min_{\alpha}\|\Pi_{b,h} (U T_\alpha)(\cdot,\mathbf s)\|_2
            \le\delta\right\}=0 .\quad}                          \tag{2}
$$
The minimum runs over Euclidean unit arrays satisfying the stated condition. It is taken at each tuple separately. The bound holds for every sequence of edge marks, with no choice depending on the fresh labels. In particular this gives the least singular value assertion on (1) to the full tensor power.

Consequently take any uniformly bounded arrays $\alpha(b,\mathbf s)$ as above, allowing zero, and set $Y_b(p,\mathbf s)=U(e)T_{\alpha(b,\mathbf s)}(p,\mathbf s)$. If $\liminf\mathbb E_{b,\mathbf s}u_b\|\alpha\|_2^2>0$, then for each $\xi>0$,
$$
        \liminf_n\mathbb E_b\sum_{j\le\lceil R^\xi\rceil}
              \sigma_j(Y_b/n^{(h+1)/2})^2>0 .                    \tag{3}
$$
Indeed use (2) on a set with both $u_b$ and the coefficient norm bounded below, then the variational principle. For (3) the initial support extraction can be made on any contrary subsequence.

## 2. Inputs and choice of ranks

On each $b$ use probability norms on the full spaces. The normalized operator for a two-axis matrix is represented in Euclidean coordinates by the matrix divided by $n$. We need the following two facts.

* For any fixed $\gamma>0$, the minimum of $\int_{P\times C} M_a X_v$, over sides $a$, corners $v\in a$, $P\subseteq A_b,C\subseteq Y$ of sizes at least $\gamma n$, stays away from zero in probability over $b$. Assign value one to an empty minimum. This is [marked sign arrays (1)](../marked-sign-arrays.md), by selecting the bad rectangles as edge and label-pair marks.
* For some integer $r=R^{o(1)}$, each $M_a$ has rank-$r$ approximations with vanishing mean squared error over $b,p,s$. Indeed these are the sums or differences, divided by two, of the marked and signed marked matrices of [angular support §§1–3](angular-support.md), restricted or reindexed by the matching. Use the same $r$ for all four.

Choose $k=R^{o(1)}$, $k\ge\max(r,2)$, tending to infinity so that for $K=k^{2h+2}$ the total squared singular mass of $X_v$ in $(k,K]$, averaged over $b$ and summed over $v$, is $o(1)$. Start at $k_0=\max(r,2,\lceil\log R\rceil)$ and take successive powers $k_{i+1}=k_i^{2h+2}$. The number of disjoint bands can tend to infinity slowly with the last endpoint still $R^{o(1)}$. Their total mass is bounded by one. Choose a band of least mass. We use $K$ here as a rank, separately from the count $K(S)$.

Write $X_v=D_v+B_v+E_v$ in these three spectral intervals. Thus $D_v$ has rank at most $k$, $\|E_v\|_{\rm op}\le K^{-1/2}$ and $\mathbb E_b\sum_v\|B_v\|_2^2=o(1)$, with the last norms on entries. The row and column probability $L^2$ norms of every individual part are at most one by orthogonal projection in the other variable. Let $\Pi_{b,h}$ project onto the span of all column products
$$
              \prod_{i=1}^h D_{v_i}(\cdot,s_i).
$$
Its rank is at most $(4k)^h$. No boundedness of individual entries of the heads is assumed.

## 3. Replacing the product inside the projection

With $T_\alpha^D$ defined by using the heads instead, for arbitrary coefficients of norm at most one depending on $b,\mathbf s$,
$$
      \mathbb E_{b,\mathbf s}
        \|\Pi_{b,h}U(T_\alpha-T_\alpha^D)(\cdot,\mathbf s)\|_2^2=o(1).
                                                                    \tag{4}
$$
It suffices to prove this on each of the fixed $4^h$ products without coefficients. Telescope over one changed index $i$. With all other labels fixed let $J(p)$ be the product of $U$ and the other factors, either original indicators or heads. By label independence $\mathbb E_{\mathbf s_{-i}}J(p)^2\le1$ for each row. The middle-band contribution costs at most $\|B_v\|_2^2$ in mean square at that $b$, by discarding the projection. For $E_v$, write $D_J$ for diagonal multiplication by $J$. Then
$$
 \mathbb E_{\mathbf s_{-i}}\|\Pi_{b,h}D_J E_v\|_{\rm HS}^2
  \le K^{-1}\mathbb E_{\mathbf s_{-i}}\|\Pi_{b,h}D_J\|_{\rm HS}^2
  \le (4k)^h/K=o(1).
$$
The first norm uses $E_v$ as the normalized operator, so it is exactly the mean projected square over the remaining label $s_i$. The last bound is the trace against the projection's diagonal. This establishes (4) without multiplying two uncontrolled errors.

If (2) fails, pass to a subsequence and select a set of tuples of probability bounded below with $u_b\ge\rho$ and unit minimizing coefficients making the projected norm tend to zero. Extend the coefficient function by zero. Equation (4) and $T_\alpha^D(\cdot,\mathbf s)\in\operatorname{im}\Pi_{b,h}$ imply
$$
                 \mathbb E_{b,p,\mathbf s} U |T_\alpha^D|^2=o(1).
                                                                    \tag{5}
$$
Indeed test the projected expression against $T_\alpha^D$ itself. Its mean squared norm is bounded by $4^h$ from the row bounds and independence. The use of $U\ge0$ is essential here.

## 4. A single fresh label with finitely many row features

First select from the contrary sequence a sequence of labels $b$ with the following properties. The set of selected tuples at that $b$ has density bounded below, $u_b\ge\rho$, and (5) tends to zero at that $b$. The four side approximation errors and all four middle-band norms tend to zero. For every fixed $\gamma>0$ the rectangle minima of §2 on this sequence have positive lower limit. To justify the last requirement, a positive fraction $\lambda$ of $b$ have the first density condition by averaging. At $\gamma=1/j$ choose fixed positive minimum thresholds with limiting exceptional fractions less than $\lambda 2^{-j-3}$. Enforce the first $j$ thresholds for sufficiently large orders, increasing $j$ slowly. Their union discards less than half the eligible fraction, and the vanishing mean errors permit the remaining choices by Markov. We work on these $b$ for the rest of the proof.

Here is the single-label implication used on such a sequence. Let $P\subseteq A_b$ be any moving row set. Use row features $a(p)$ and label features $c(s)$ ranging over fixed compact boxes of finite dimension. Suppose the coefficients $\beta_v(p,s)$ are fixed polynomials in $a(p),c(s)$, and each pointwise vector on $P\times Y$ avoids strict alternation. Then
$$
 \sum_v\beta_v(p,s) D_v(p,s)\longrightarrow0
            \ \text{in measure on }P\times Y
 \quad\Longrightarrow\quad
 \max_v|\beta_v(p,s)|\longrightarrow0
            \ \text{in measure there}.                            \tag{6}
$$
This uses the full denominator, including when $P$ is small.

To prove it, the left side also tends to zero in $L^1$ on this set by boundedness of the coefficients and the $L^2$ bounds for the heads. For each side $a_0$ and all $P'\subseteq P,C\subseteq Y$ it follows that
$$
       \int_{P'\times C} M_{a_0}\sum_v\beta_v X_v=o(1).             \tag{7}
$$
Indeed the replacement of $D_v$ by $X_v$ against the indicated test costs $o(1)$ uniformly. The middle band has small norm. For the residual, approximate $M_{a_0}$ by its rank-$r$ approximant. After restriction and multiplication by $\beta_v$ the approximant has bounded entry $L^2$ norm and rank $O(r)$, since each polynomial is a fixed sum of separated terms. Pairing with $E_v$ costs $O(\sqrt{r/K})$ by nuclear norm duality. The approximation error costs $o(1)$ by Cauchy. These bounds are on the selected $b$.

Pass to weak limits of the row feature submeasure on $P$ and the label feature probability on $Y$. The joint law is their product. On its compact support the polynomial vector is everywhere outside the open strictly alternating orthants, by continuity. Suppose it is nonzero somewhere. At every such point there is an oriented side $(v,w)$ and sign $\sigma$ with $\sigma\beta_v>0$, $\sigma\beta_w\ge0$. Indeed a nonzero vector without such a side would have only nonzero entries and would strictly alternate around the connected square.

There is a relatively open product neighbourhood of positive measure on which one fixed choice has $\sigma\beta_v\ge\eta>0$ and $\sigma\beta_w\ge0$. For example take a nonempty open subset where the vector is nonzero. The countably many relatively closed conditions for the two inequalities with $\eta=1/j$ and all sides and signs cover it. By the Baire theorem for an open subset of a compact metric space, one has nonempty relative interior. Equivalently, one can first shrink to an open set on which each of the four polynomial coordinates is either identically zero or of fixed strict sign, deciding them one at a time, and then shrink around a point.

Choose a smaller open product with closure inside this neighbourhood relative to the supports and with null marginal boundaries. Take its inverse images as $P',C$. Their masses stay bounded below. In the finite laws the integrals of the deficits from the two inequalities on $P'\times C$ tend to zero by weak convergence, since the functions are bounded and continuous there except for the null boundaries. The test in (7), with sign $\sigma$, is therefore at least
$$
               \eta\int_{P'\times C} M_{a_0} X_v-o(1)
$$
for the side $a_0=\{v,w\}$. This contradicts the rectangle bound at the selected matching. Thus the limiting vector vanishes on the support. Every contrary subsequence with a positive mass of nonvanishing coefficients would have such a limit, proving (6).

## 5. Removing the labels successively

Restrict to the rows $P_0=\{p\in A_b:U(e)\ge\rho/2\}$, of density at least $\rho/2$. By (5) the head contraction tends to zero in measure there. We claim one may remove the last head from this assertion. More generally, if some terminal indices $v_{j+1},\ldots,v_h$ have already been fixed and
$$
    \sum_{v_1,\ldots,v_j}
      \alpha_{v_1,\ldots,v_h}(\mathbf s)
                    \prod_{i\le j}D_{v_i}(p,s_i)
             \longrightarrow0                                    \tag{8}
$$
in measure on $P_0\times Y^h$, then the same holds with $j-1$ in place of $j$ for every fixed $v_j$. All $h$ label variables remain in the coefficients.

Write the four proposed shorter expressions as $\beta_{v_j}$. If one has nonvanishing mass, restrict to rows and labels where $|D_{v_i}(p,s_i)|\le T$ for every $i<j$ and every possible $v_i$. The lost mass is at most $4(j-1)/T^2$ by the entry bounds, so a sufficiently large **fixed** $T$ retains positive mass. Freeze all labels other than $s_j$ while keeping the latter mass bounded below and (8) tending to zero in measure on the fibre. This selection follows by averaging the indicator of the nonvanishing event and the bounded function $\min(1,|\text{left side of (8)}|)$. After freezing, the row restriction is independent of $s_j$. The retained head entries are the bounded row features and the entries of $\alpha(\mathbf s)$ the bounded label features for (6). Each $\beta$ is a fixed polynomial in them. At each point its vector is a linear combination of the lines parallel to $j$ in the array at this tuple. This is precisely where the span condition is used. Equation (6) contradicts the retained mass and proves the claim.

After $h$ applications every entry of $\alpha(\mathbf s)$ tends to zero in measure on $P_0\times Y^h$. This contradicts unit norm on a set of label tuples of positive density independent of the row. This proves (2).

The proof also permits the line-span condition at stage $j$ to be checked **separately for each fixed terminal string** $v_{j+1},\ldots,v_h$, since the shorter coefficients use only those lines. In particular a choice of one omitted corner can depend on the terminal string. An arbitrary array without any such restrictions is outside this proof. We have used a fresh label law at each stage. The assertion tolerates a positive-mass restriction on the full tuple through the coefficients, but does not permit identifying two of the fresh labels at their original normalization.

## 6. A check on the need to use fresh labels

A single numerical response table with positive consistent entries need not suffice for the additive tensor conclusion. At $h=2$ consider
$$
     \alpha=\begin{pmatrix}
        1&1&-1&-1\\1&-1&1&-1\\-1&1&-1&1\\-1&-1&1&1
     \end{pmatrix}.
$$
Every row and column belongs to (1). Every product of two sides contains both signs. For each such product give every entry the weight equal to the number of opposite entries in that product, giving zero weighted sum. These are positive responses on all consistent positions, zero off the product. They can also be interpreted as a distribution on a corner pair with exactly one incident side chosen in each coordinate, by normalizing the total weight over all 16 products. This example concerns a single abstract response table. The proof of (2) uses the ability to restrict rows and to expose independent label axes.

[DATA] [Integer checks](check_tensor_responses.py), seed 1157347, verified 6,561 single-coordinate side tests, the 16 cancelling products and 384 telescoping tests through length three. On exact Walsh decompositions there were 3,468 head support tests and 768 residual trace comparisons including 483 nonzero left sides. The interval sizes here test the trace identity with an arbitrary finite residual, not the limiting band selection. See also [escaping bands §5](escaping-bands.md) for a sufficient condition for all $4^h$ directions.
