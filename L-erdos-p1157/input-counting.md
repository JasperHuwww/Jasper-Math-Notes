# Tag counting on partial Latin squares

[PROOF, provisional hand proof] A deterministic version of [one-part counting](one-part-counting.md) for a bounded set of tags. This covers the failure of ordinary (H) in [input spectrum §4](input-spectrum.md).

## 1. A criterion at one pivot

On parts of size $n$, let $M_a$ be the partial matching from rows to columns at pivot $a$. Write $D_a$ for its domain. Let $\mathcal N(f,g,h,k)$ average
$$
          f(y,M_a z)\,g(z,M_a z)\,h(y,M_a y)\,k(z,M_a y)
$$
over $y,z,a$, with the summand zero unless $y,z\in D_a$. Crossed tests $f,k$ may be evaluated on holes. To count actual boxes use tests zero off the host. Give the **whole** board a tag $T$ in an alphabet of bounded size $d$. Assume the following conditions as $n\to\infty$.

1. For unit-bounded real tests,
   $|\mathcal N(f,g,h,k)|\le\omega(\delta_T(f))+o(1)$, with $\omega(t)\to0$ at zero, increasing, where $\delta_T$ tests a rectangle intersected with any one tag as in [input spectrum §4](input-spectrum.md). The same holds for $k$ by symmetry.
2. There is $\rho>0$ such that for each tag $e$ and any $0\le w_a\le1$ supported on $D_a$,
$$
 \mathbb E_{a,y,z} w_a(y)w_a(z)
  1_{\{T(y,M_a z)=T(z,M_a y)=e\}}
       \ \ge\ \rho\,\mathbb E_a(\mathbb E_y w_a(y))^2-o(1).        \tag{1}
$$
   On the left use the same domain convention. All errors are uniform.

Then for any fixed $\kappa>0$ marks of size at least $\kappa n^2$ on the host have normalized box count bounded below by a positive constant. When the tags on the two crosses always agree, (1) follows if each tag indicator dominates $\rho$ against all rectangles up to $o(1)$ in normalized units. Indeed $M_a$ is injective, so for each $a$ the weights form a row test times a column test. This sufficient condition needs no lower bound on $|D_a|$.

## 2. Proof

Take a tag $e$ carrying marked mass at least $\alpha=\kappa/d$, and let $F$ be just these marked cells. For any row partition use the projection
$$
 P(y,v)=1_{\{T(y,v)=e\}}p_X(v)\quad (y\in X),
 \qquad
 p_X(v)=\frac{\sum_{y\in X} F(y,v)}{\sum_{y\in X}1_{\{T(y,v)=e\}}},
$$
with zero on empty denominators. This is conditional expectation given the row part, column and tag on the full board. Put $b=\alpha/2$ and $0<\rho\le1$ by decreasing it if needed. Choose $\delta=\alpha\rho b^4/64$ and $\epsilon(m)>0$ with
$$
            2\omega(\epsilon(m))\le(\rho b^4/8)(\alpha/(4m))^2.
$$
Starting from the trivial partition, at each stage with $m$ starting parts refine until $\delta_T(F-P')\le\epsilon(m)$. Whenever the test fails, split by its row set. The test is measurable after that split, so the normalized energy increases by at least $\epsilon(m)^2$. After at most $\lceil\epsilon(m)^{-2}\rceil$ splits this stage ends. Within $\lfloor\delta^{-2}\rfloor+1$ stages there is a starting and ending pair $P,P'$ with $\|P'-P\|_2\le\delta$ in probability units. Both numbers of parts are bounded independently of $n$.

Some starting part $X$ has mass $\xi=|X|/n\ge\alpha/(4m)$, carries marked mass at least $b\xi$ and satisfies
$$
            \mathbb E_{y,v}1_X(y)|P'-P|(y,v)\le \rho b^4\xi/8 .
$$
Indeed parts failing these three tests together account for at most $\alpha/4+b+8\delta/(\rho b^4)<\alpha$ marked mass.

Restrict all slots to $F$ and both rows to $X$. Replacing the two crosses by $P'$ there costs at most $2\omega(\epsilon(m))+o(1)$ by condition 1. Replacing these by $P$ costs at most $\rho b^4\xi^2/4$, since for a specified crossed cell there are at most $|X|$ choices of the other row and the common pivot is then determined. This uses only partial Latin uniqueness.

For the resulting expression (1) applies with
$$
              w_a(y)=1_X(y) F(y,M_a y)\,p_X(M_a y)
$$
on the domain, zero elsewhere. Indeed the column factors can be reassigned to the matched position in the same column. The mean of $w$ is $\mathbb E_{y,v}1_X F p_X=\mathbb E_{y,v}1_X P^2\ge b^2\xi$ by conditional expectation and Cauchy. Thus the original count is at least $\rho b^4\xi^2/2$ for all sufficiently large $n$. Trivial choices cost at most $1/n$.

## 3. Application to all three pivots of twisted fields

For either input pivot of [input spectrum](input-spectrum.md) condition 1 is its (4). In the only nonconstant case the pairing is nondegenerate and its tags coincide on crosses by the trace identity there. For each nontrivial character of $E$, orthogonality on the full field gives operator norm $|F|^{-1/2}$ in probability units for the character of the pairing. Removing the zero row and column costs $O(1/n)$ in rectangular averages. Fourier expansion gives (1) with $\rho=1/|E|$. For the constant tag it holds with $\rho=1$. The output pivot uses [fixed exponents](fixed-exponents.md), with the constant tag.

Consequently, for fixed $p,i,j$ as there, every mark of size $\kappa n^2$ has $\Omega_{\kappa,p,i,j}(n^3)$ ordered boxes **in each prescribed orientation**, even when one fails ordinary (H). Every six-point box is an intercalate in the original coordinates. Writing $L(x,y)=xy-cx^P y^Q$, the two opposite equalities imply
$$
             L(x-x',y+y')=L(x+x',y-y')=0 .
$$
For distinct rows and columns the no-zero-divisor condition forces $y'=-y,\ x'=-x$. Thus there are only $O(n^2)$ such boxes, including none nontrivial in characteristic two. The lower bounds hold on exactly seven vertices. In a seven-point box the pivot is the unique part having three distinct vertices, so these give three disjoint families of unordered witnesses. Relabellings on the parts preserve the assertions.

The general criterion is sufficient. It does not show that an arbitrary dense partial Latin square admits any bounded tag partition with the two stated properties.
