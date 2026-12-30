# A strict one-third gap on single-set products of binary projective systems

[PROOF, provisional hand proof, high-priority independent audit requested] This is a separate argument from the tripartite gap of [ternary gap](ternary-gap.md). It uses that result on an actual subtable only after the vertex classes have been located. It relies on the trilinear estimate of [binary inverse §§1–4](binary-inverse.md) and [half cap §6](../half-cap.md). No quantitative constant or priority claim.

## 1. Statement and extremal sequence

Let $S$ be the single Steiner triple system given by the coordinatewise Steiner operation $B$ of arbitrary binary projective factors. There is no bound on the number, dimensions or multiplicities of the factors. There exist absolute $\epsilon,c>0$ such that at sufficiently large order $n$, any family of at least a $1/3-\epsilon$ fraction of its unordered blocks contains at least $cn^3$ different four-block sets on at most seven points.

Suppose otherwise. There is a sequence with proportion at least $1/3-o(1)$ and count $o(n^3)$. By [half cap §§3,6](../half-cap.md), its proportion tends to $1/3$ and there is a partition of the points into classes $1,2,3$ of proportions $1/3+o(1)$ such that after keeping only transversal blocks, the shadow on each pair of distinct classes is within $o(n^2)$ in cut norm of half the complete bipartite graph. Write $a_i$ for the vertex indicator of class $i$. Use the uniform **ambient** triple
$$
                          X,Y,\quad Z=B(X,Y),
$$
with independent uniform $X,Y$. The three variables are pairwise independent, and the law is symmetric in the three roles.

Here are two consequences of the shadow assumption.

1. For distinct $i,j,k$ and arbitrary functions $u,v$ on the vertices taking values in $[0,1]$,
$$
  \mathbb E[a_i(X)u(X)a_j(Y)v(Y)a_k(Z)]
           \ \ge\ \tfrac12\mathbb E[a_i u]\,\mathbb E[a_j v]-o(1).
                                                                    \tag{1}
$$
Indeed each retained shadow edge between those classes has its unique ambient completion in the remaining class. The error is uniform by the cut norm and averaging level sets.
2. On the retained triples themselves, oriented in class order $i,j,k$ and counted with denominator $n^2$, the projection onto each pair of axes is within cut error $o(1)$ of half the product of the corresponding class measures. In particular if a common vertex label is given on each axis, the three pairwise projected measures have the same total mass and come from a single submeasure of the ambient triple law. This consistency applies after taking limits on any countable system of finite labels by extraction on cylinder sets.

We first describe the limits required for (1) and then apply both consequences.

## 2. Selecting labels

Pass to subsequences throughout. Use as labels the three kinds in [binary inverse §1](binary-inverse.md). In particular a binary sign is the restriction of a character on the product of the full binary vector spaces, with bounded total weight $\sum_{\xi_i\ne0}1/b_i$ along the sequence. Each sign has its own bound. At each finite stage only a bounded number of labels of bounded alphabet size are used. Their definitions can depend on the index of the sequence.

There is an increasing sequence of finite label lists with the following property. For each fixed indicator $u$ of a cylinder of the lists and each $a_i$, the residual of $a_i u$ after conditional expectation on list $j$ has ambient operator norm $\|T_{\rm residual}\|_{\rm op}$ tending to zero, in the order of limits first upper limit in the original sequence then $j\to\infty$.

Here are the details. At stage $j$ include in the list all raw coordinates of orders at most $j$ occurring in the supports of earlier binary signs. Their number is bounded by the fixed weight bounds times $j$. For all classes and indicators of atoms of all the earlier lists (including the trivial list), require residual norm at most $1/j$ at the end of the stage. Whenever the requirement fails, apply binary inverse to the residual, whose $L^2$ norm is at most one. Adjoining the resulting labels raises the squared norm of the conditional mean of that test by at least $\kappa(1/j)^2$ by orthogonal projection. The sum of the energies over the fixed finite test list is bounded by its length, so the number of additions is bounded. Refinement can change a previously small operator norm, which is why the check uses all tests at the stop. Each fixed earlier cylinder is a union of a fixed finite number of atoms at its own stage. This proves the claimed property. It is important to include **products with earlier labels**, not just the three unweighted class indicators.

Use successive extractions and a diagonal subsequence to stabilize the finite list sizes, raw coordinate orders and coincidences, all finite linear relations among ternary functionals, and the local frequencies of earlier binary signs at named raw coordinates. Also extract limits of the weights of each finite binary combination, all finite distributions involving the labels and classes, and the retained triple measures of §1. All choices involve countably many bounded scalars or finite data. Each raw position of a fixed bounded order used in the signs is included by the preceding rule. More explicitly, for any fixed bound and sign, retain its entire list of positions up to that bound, passing to a subsequence to fix its size. This includes positions which move with the original sequence index. No stable labelling of the original coordinates is assumed.

Write $\mathcal D$ for the product of the named raw alphabets, with duplicates identified, and independent ternary digits corresponding to a basis of the ternary functionals. Use product probability on $\mathcal D$. Each finite projection to these labels is uniform and takes ambient triples to triples for the corresponding coordinatewise operation, denoted by $p*q$ on the limit. In the ternary part a finite independent collection of linear functionals can be extended to linear coordinates, which preserve the operation $-x-y$. Every finite projection is therefore an actual table quotient, with all fibres of the same size, and the remaining coordinates are again of the allowed product kind.

Take a basis of the binary sign span **modulo the signs supported on finitely many named raw positions**. To make this precise, take finite products of the countably many selected signs, identify sequences eventually equal, and quotient by those eventually given by a fixed product of characters of finitely many named positions. For each combination either its maximum supported order is bounded, in which case all its positions and coefficients are named and stabilize, or pass so that its maximum supported order tends to infinity. Do this for every combination in the diagonal selection. Pick representatives of a basis from finite products. Each has bounded total weight. Any original sign is recovered from a finite product of these representatives and finitely many raw coordinates. Write $H$ for the finite or countable product of binary digit groups indexed by the basis, in additive notation, and $H^*$ for the finite-support characters. The sign of $\gamma\in H^*$ on the vertices is denoted by $\chi_\gamma$.

A uniform point has limiting label $(p,x)$ of law product probability on $\mathcal D\times H$. Indeed every nonzero $\gamma$ uses some coordinate of order tending to infinity outside any fixed raw list, whose sign has mean $-1/b_i$. This gives the uniform independent bit law by the character criterion on finite lists. Conversely the labels on $\mathcal D\times H$ and the selected lists generate the same cylinder algebra in the limit, up to finite linear changes of variables.

## 3. The law of three labels

The limiting joint labels of the uniform ambient triple are
$$
         (p,x),\quad (q,y),\quad
         (p*q,\ x+y+c(p,q)+U),                                    \tag{2}
$$
where the first two labels are independent with the stated product law. Here $c$ is a measurable deterministic function on the raw tags, and $U$ is independent noise on $H$. Its character values are
$$
 \mathbb E\gamma(U)=e^{-w(\gamma)},\qquad
 w(\gamma)=\lim_{M\to\infty}\lim_n
      \sum_{\substack{i:\xi_i(\gamma)\ne0\\ b_i>M}}1/b_i .          \tag{3}
$$
In (3), $n$ indexes the extracted sequence. The limit at fixed $M$ exists by §2 and the total is bounded for each $\gamma$.

To check the formula, a binary character at a local nonzero frequency satisfies
$$
          \chi(x)\chi(y)\chi(B_i(x,y))
                       =\begin{cases}
                           1&x\ne y,\\
                           \chi(x)&x=y.
                         \end{cases}
$$
At a named raw position use this correction with its actual input labels $p_i,q_i$. For each basis representative the sum of $1/b_i$ over its named positions is finite. Thus for independent $p,q$ only finitely many of the relevant equalities occur almost surely, by the union bound on the tails. These sign corrections define the corresponding bit of $c(p,q)$. They multiply exactly under a finite combination. Also, holding any two of $p,q,p*q$ determines the third. The same holds for any two binary labels and the third when $U=0$, since the correction depends only on the raw tags.

For finite character tests at the three points, if their indices are not all the same there is a coordinate of unbounded order where the three local frequencies are not all the same. In the full additive space the expectation of the three signs would then be zero by orthogonality. Excluding zero vectors and changing the diagonal rule costs $O(1/b_i)$ there. Thus the product expectation vanishes, also with any fixed cylinder tests in the raw and ternary tags. For the common index $\gamma$, at any as yet unconditioned local frequency the expected correction is $1-1/b_i-1/b_i^2$. Condition first on the finitely many relevant raw positions through order $M$ as well as the cylinder tests. For the rest the product of the correction means differs from the exponential of minus the sum of $1/b_i$ by $O_\gamma(1/M)$, since the total weight is bounded. Let $n$ and then $M$ tend to infinity. This gives (2)–(3) by finite character inversion.

For clarity, $e^{-t w(\gamma)}$ is a probability transform for **every** $t>0$. On a finite set of basis bits and for each position above the cutoff, take a Poisson number of jumps with mean $t/b_i$. Each jump is the vector of their binary linear forms on a uniform vector in the **full** local binary space. Its character mean is zero at a nonzero combined frequency and one otherwise. The transform of the sum of these independent jumps is precisely the exponential with the finite tail sum in (3), multiplied by $-t$ in the exponent. Taking the two limits gives probabilities on every finite list, consistent by construction. These define the noise law $\mu_t$ on the product. We use $U$ of law $\mu_1$. This construction also accounts for possible cancellations between supports.

## 4. Class densities and the two shadow consequences

Let $\rho_i(p,x)$ be the conditional probability of class $i$ given the limit labels, using the limiting class and label distributions. Thus $0\le \rho_i\le1$ and $\sum\rho_i=1$. The conditional means on the stage lists converge in $L^2$ to these functions by approximation by cylinders.

In (1) first take $u,v$ nonnegative cylinder indicators of the first and second labels. Replace the three tests $a_i u,a_j v,a_k$ by conditional means on list $j'$ with $j'$ large. In each replacement the error in the trilinear average is at most the operator norm of that residual by testing against the two other functions of norm at most one. Symmetry of the ambient law permits all three replacements, using §2. For each fixed list, expectations of the replaced terms converge to the corresponding means on the limiting cylinders, with vanishing-probability atoms contributing negligibly. Now take $j'\to\infty$ using $L^2$ convergence and the uniform one-point marginal laws. We obtain from (1), by testing all rectangles of cylinders, that for almost every pair of labels and each three different $i,j,k$,
$$
 \rho_i(p,x)\rho_j(q,y)>0
 \quad\Longrightarrow\quad
 \mathbb E_U\rho_k(p*q,x+y+c(p,q)+U)\ \ge\ 1/2.                    \tag{4}
$$
Indeed before division the difference multiplied by $\rho_i\rho_j$ has nonnegative integral over every such rectangle. The union of the finite product partitions generates the full sigma algebra.

The second shadow consequence works on any deterministic projection of (2) in which two of the projected labels determine the third in every direction. For a finite projection onto raw and ternary coordinates let $a_i(p)$ denote the class proportions conditional on it. For each $p,q,r=p*q$ and each ordering of different classes,
$$
             a_i(p)a_j(q)=a_i(p)a_k(r)=a_j(q)a_k(r).               \tag{5}
$$
In fact the limiting oriented retained measure on each labelled pair is half the product of the two indicated class densities against uniform product measure. This follows by the cut estimate on arbitrary label tests of the endpoints. Each pair determines the same labelled triple, and each pair of labels has uniform product law. Thus their three densities must agree. This reasoning also applies on a countable deterministic projection in the almost-everywhere sense, by equality of the measures on cylinder pairs and absolute continuity of the retained triple measure with respect to the ambient one. The pointwise restriction $p=q$ below will only be used on **finite** projections.

## 5. Deterministic labels

On any finite projection of $\mathcal D$, each tag is either pure or uniformly split between the three classes. Indeed $p*p=p$ and the three pairwise products at $p,p,p$ coincide by (5). Two positive proportions require all three and force equality. Moreover a pure tag $p$ of class $i$ cannot coexist with a uniform tag $q$. Taking $j\ne i$ gives a product $1/3$, whereas equality of all three nonzero products would require all three factors to be equal.

If some finite projection is pure, choose tags $p,q$ of different classes $i,j$, available since all classes have positive measure. Then $r=p*q$ is pure of the remaining class $k$ by (5). The three distinct fibres have equal sizes tending to infinity. Between the first two, the retained shadow on their prescribed classes has density $1/2+o(1)$ relative to the product of the fibre sizes by cut convergence. Every such triple has its third vertex in the third fibre. The table on the fibres is precisely a product of the remaining allowed tables, using the ternary coordinate extension of §2. The fibres are disjoint, so the [strict tripartite gap](ternary-gap.md) gives $\Omega(n^3)$ four-sets on at most seven actual points. This is impossible. All finite projections must therefore be uniformly split, and
$$
                        \int_H \rho_i(p,x)\,dx=1/3                \tag{6}
$$
for almost all $p$ by cylinder approximation.

There may be deterministic binary labels not named in $\mathcal D$. Put $\Gamma_0=\{\gamma:w(\gamma)=0\}$. This is a linear subspace by subadditivity of the support weights. Choose a basis of $H^*$ extending a basis of $\Gamma_0$, and write $H=H_0\times H_1$ in the resulting coordinates, with the $H_0$ bits corresponding to $\Gamma_0$. This change and its inverse are measurable group isomorphisms since each individual character uses a finite list. The $H_0$ projection of $U$ is zero almost surely. Thus $D=\mathcal D\times H_0$ is deterministic in (2), with operation
$$
              (p,s)*(q,t)=(p*q,s+t+c_0(p,q)).
$$
The three maps from pairs to triples recover all three labels from any two, preserving the respective product probability laws. Apply (5) in its measure form. We show that
$$
            \int_{H_1}\rho_i(d,x)\,dx=1/3
                                      \quad\text{for a.e. } d\in D.   \tag{7}
$$

Fix typical raw and ternary tags $p,q,r=p*q$. For one ordering of the classes let $a(s),b(t),c(v)$ be their respective conditional proportions given the additional $H_0$ tag on the respective rows, columns and entries. Absorb the fixed shift $c_0(p,q)$ into the argument of the last function. Each has mean $1/3$ by (6), and
$$
                 a(s)b(t)=a(s)c(s+t)=b(t)c(s+t)
                                               \quad\text{a.e.}      \tag{8}
$$
Where both $a,b$ are positive they must equal one another. Independence thus forces both to have a single common nonzero value $\lambda$ wherever positive. For almost every $s$ in the support of $a$, $b(t)=c(s+t)$ almost everywhere in $t$, and likewise with the roles interchanged. All three are indicators times $\lambda$, with supports of measure $r_0=1/(3\lambda)\ge1/3$. Translations by differences of typical points of the support of $a$ preserve $c$ in $L^2$. The period subgroup of $c$ is closed by continuity of translations, and contains a translate of a set of measure $r_0$. It therefore has index at most three. A finite quotient of a Boolean group has order a power of two, so this index is one or two. Since $c$ is constant almost everywhere on each period coset (average over the subgroup), $r_0$ is one or $1/2$.

For a fixed $p$ the nonzero values of its three class functions coincide. Indeed use any typical $q$ and one class there different from either of two prescribed classes at $p$, and apply (8) twice. Thus all three at $p$ have the same $\lambda$, which is $1/3$ or $2/3$. They sum to one almost everywhere, excluding $2/3$. This proves (7). In particular zero weight is not being identified with literal finite support.

## 6. Positive noise on the remaining binary group

On $H_1$ the laws of §3 act by convolution operators $K_t$ with transform $e^{-t w(\gamma)}$. All $w$ are finite, and are strictly positive on nonconstant characters there. The operators are self-adjoint, nonnegativity preserving and satisfy $K_{t+s}=K_tK_s$. We claim that if $f\ge0$ is bounded with positive integral then $K_1 f>0$ almost everywhere. The conclusion is about functions up to null sets. The law of $U$ need not have a density.

For any $s>0$ and nonnegative bounded $g$, the positivity set of $K_sg$ contains that of $g$ up to null sets. Otherwise there is a positive-measure set $A$ where $g\ge\eta>0$ but $K_sg=0$. This contradicts
$$
     \langle 1_A,K_sg\rangle\ge\eta\langle1_A,K_s1_A\rangle
                                           \ge\eta |A|^2
$$
by the nonnegative Fourier multipliers. If $K_1f$ vanished on a positive-measure set $A$, it follows that $\langle1_A,K_t f\rangle=0$ for every $0<t<1$. This scalar is analytic on $\Re t>0$, since its Fourier series of exponentials is absolutely and locally uniformly convergent by Cauchy–Schwarz. Characters are complete by the finite product partitions. The identity theorem implies vanishing for all $t>0$. As $t\to\infty$ the scalar tends to $|A|\int f>0$ by dominated convergence, a contradiction. This proves the claim, including the trivial group case.

## 7. Translation obstruction

Fix typical deterministic labels $d,e,f=d*e$ in $D$ and absorb the residual shift $c_1$ of (2) into an output translation. Now the three smoothed class functions on the output space $H_1$ have means $1/3$ by (7), sum to one and are strictly positive almost everywhere by §6. Hence their sets $S_k$ of values at least $1/2$ are pairwise disjoint modulo null sets.

Let $A_i,B_j$ be the positivity sets of $\rho_i(d,\cdot),\rho_j(e,\cdot)$. They have measures at least $1/3$. For distinct $i,j,k$, (4) gives
$$
                     x+y\in S_k
           \qquad\text{for a.e. }(x,y)\in A_i\times B_j.           \tag{9}
$$
For almost every $x$ in $A_i$ this forces $|S_k|\ge |B_j|$. Likewise $|S_k|\ge |A_i|$. Each of the three disjoint sets must therefore have measure exactly $1/3$, and likewise each $A_i,B_j$. Thus $x+B_j=S_k$ modulo null sets for almost every $x\in A_i$. The period subgroup of $1_{S_k}$ has index at most three just as in §5, and its index must divide a power of two. A union of its cosets cannot have measure $1/3$. This contradiction proves §1.

## 8. Scope and audit points

* The trilinear inverse controls the **full** ambient distribution. No four-cell inverse or expansion for the retained hypergraph was assumed. The operator approximation is used for (4). The sharper equations (5) use the actual half-cut shadows of the retained transversal system.
* A quotient made from a finite set of raw coordinates and ternary functionals has equal finite fibres at each sufficiently late stage. It is the only place that the strict gap for a tripartite full ambient product is applied. Restricting to an arbitrary dense set of rows, columns and symbols would not have justified that step.
* On the other hand the deterministic correction in (2) may involve infinitely many named coordinates. Equality of means on a singleton of a nonatomic space is never inferred from convergence of the cuts. Equations (6) and (8) have different derivations.
* Priority checks for independent review are the contraction on centred tensor supports in binary inverse (4)–(5), the inclusion of multiplied class tests in §2, the split of the binary corrections in §3, and the passage to the deterministic measure equation in §§4–5. The proof does not give a strict one-third gap for arbitrary Steiner triple systems or a fourth colour in the Ramsey result.

## 9. Checks and a bounded extra table

[DATA] [Finite checker](check_binary_inverse.py) tests the three-product diagonal identity up to denominator 99 and checks the translate multiplicities in (8) on Boolean groups of orders $1,2,4,8,16$. On those groups it also tests 160 seeded jump mixtures with rational weights. At each mixture the support is exactly the annihilator of the characters of multiplier one. These finite checks do not certify the limiting extraction, the analytic argument or any uniform constant.

[PROOF] For a fixed bound on the **total order** of an additional arbitrary Steiner table, the same single-set gap holds with constants allowed to depend on this bound. Pass to a subsequence fixing that table and include it as a raw coordinate from the start. In the operator approximation a residual of operator norm at least $\eta$ has some fixed-extra-symbol slice of operator norm at least $\eta$ by averaging the bilinear test over the extra input pair and applying Cauchy. If its $L^2$ norm exceeds one, divide the slice by the square root of the order bound, which suffices by the global $L^2$ bound. Use that same divisor for any slice and apply binary inverse at the resulting smaller threshold. Keeping the slice in the conditional expectation costs at most another square root of the order bound. All deterministic arguments apply since the extra coordinate is idempotent and symmetric. A pure finite projection containing that coordinate has residual fibres of exactly the type used in §5.
