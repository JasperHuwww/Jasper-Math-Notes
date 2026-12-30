# Weighted columns in one linear triple system

[PROOF, provisional hand proof] The lost pairs in the first moment have a structural meaning for a single ground set. Even a very sparse graph of covered column pairs must satisfy a near-bipartition test at small moment loss. All estimates below are finite. The graph conclusion is stronger than a vanishing edge density, as the same random cut works on **each** retained edge in probability.

## 1. The two pair equations

Use the weighted setting of [triangle coupling](triangle-coupling.md) with arbitrary matchings, independent indices $i,j$ of law $\pi$, and the two large parts $X,Z$. Use $F_i(x),H_i(z)$ for the activity indicators of matching $i$ and $d_i$ for their common mean. On either side put $r(v)=\Pr_i[i\text{ active at }v]$. As there, let $d,a,b$ be its first three moments averaged over the two sides, and $P$ the average reciprocal success probability, **including** repetitions. Put
$$
 \kappa=d-\tfrac32a+\tfrac12P,\qquad
 \delta=d-a-\tfrac23 b+P,\qquad
 \Gamma=\tfrac32\delta+3\kappa+P=\tfrac92d-6a-b+4P .
$$
All three are nonnegative. Let $c_X(i,j)=\mathbb E_x F_i(x)F_j(x)$ and similarly for $c_Z$. On side $X$ let $B_X,Q_X$ be the fractions of all vertices at which both indices are active and respectively neither or both opposite crosses are present. Define $B_Z,Q_Z$ likewise. Let $U=U(i,j)$ be the sum of the sizes of the following two lists divided by the common side size $n$.

* Matching-$i$ edges with $j$ missing at both ends.
* Matching-$j$ edges with $i$ missing at both ends.

Then, as in [thin deficit (4)](thin-deficit.md), for **every** $i,j$,
$$
 c_X+2c_Z=d_i+d_j-U-B_X+Q_X,\qquad
 c_Z+2c_X=d_i+d_j-U-B_Z+Q_Z .                                    \tag{1}
$$
Indeed, the sum of the two cross indicators at common active $x$, integrated over all $x$, is $c_X-B_X+Q_X$. Counting instead along the two matchings by inclusion-exclusion gives $2(c_X+c_Z)-d_i-d_j+U$. This also works for $i=j$, when $Q_X=Q_Z=d_i$. Thus
$$
 \mathbb E_{ij}(U+(B_X+B_Z)/2)=2\kappa,\qquad
 \mathbb E_{ij}|3c_X-d_i-d_j|\le4(2\kappa+P).                     \tag{2}
$$
For the second inequality subtract the first equation of (1) from twice the second. The bound also holds with the sides exchanged.

This controls arbitrary bounded row tests. If $|g|\le1$ on $X$ then
$$
 \mathbb E_i|\mathbb E_x g(x)(F_i(x)-r(x))|
                \le 2\sqrt{\mathbb E_{ij}|c_X-(d_i+d_j)/3|}.      \tag{3}
$$
Take the sign of the inner mean as a weight $u_i$ and put $\bar u=\mathbb E_i u_i$. Apply Cauchy to $g$ and $\mathbb E_i(u_i-\bar u)F_i$. In the square of the latter the additive part $(d_i+d_j)/3$ cancels and the product of the two centred weights costs at most four. The $g$ in (3) can be selected after seeing the entire system.

## 2. A finite inequality for one ground set

Now let $\mathcal H$ be any linear triple system on $n$ points with symmetric shadow $S$, with $S_{xx}=0$. At each $i$ match $x$ to $z$ if $\{i,x,z\}$ is a block, using two copies of the ground set. Thus $F_i=H_i=S_{i\cdot}$, $c_X=c_Z=c$, $B_X=B_Z=B$ and $Q_X=Q_Z=Q$. Let $N$ count unordered four-block sets on at most seven points. The indices can be sampled from any distribution $\pi$ on the points. In this case
$$
 \mathbb E_{ij}|3c-d_i-d_j|\le 2\kappa+P=:D,\qquad
 d\,\mathbb E_{ij}S_{ij}\ \le\ 10\kappa+3\mathbb E_{ij} S_{ij}L_{ij},
 \qquad L_{ij}:=c-B+Q .                                          \tag{4}
$$
Moreover
$$
 \mathbb E_{ij} S_{ij}L_{ij}\le 686\|\pi\|_\infty^2 N/n.           \tag{5}
$$
In particular, in a zero-count system a list of density $d$ whose own internal shadow has weighted density $\sigma$ must pay $\kappa\ge d\sigma/10$. The underlying single-system density uses the denominator $n$ for $d_i$, so $\pi$ uniform gives $d=\sigma=6|\mathcal H|/n^2$.

To prove (5), take $S_{ij}=1$ with completing point $k$. At a common neighbour $x$ let $u,v$ be the other ends of its $i,j$ edges. If $x=k$, then $u=j,v=i$ and both cross tests vanish. Otherwise the three blocks on the pairs $ij,ix,jx$ are distinct. Their six points $i,j,k,x,u,v$ are distinct by linearity. A positive cross $S_{ju}$ or $S_{iv}$ completes a fourth distinct block, using at most one new point. The sum of both tests over common $x$, divided by $n$, is exactly $L_{ij}$. A fixed four-set permits at most $7^3$ ordered triples $(i,j,x)$ and two choices of test, each with weight at most $\|\pi\|_\infty^2/n$. This proves (5).

For (4) use (1), which now reads
$$
     3c=d_i+d_j-U-B+Q,\qquad 4c=d_i+d_j-U+L_{ij}.                 \tag{6}
$$
The first bound follows from (2) with the exact coefficient one. Also $d_i+d_j=U+4B+3L_{ij}-4Q$. Hence the mean of $S_{ij}(d_i+d_j)$ is at most $8\kappa+3\mathbb E S_{ij}L_{ij}$. Finally $c\le d_i$ gives $d\le 2d_i+\mathbb E_j(U+B-Q)$ for each $i$. Multiply by $\mathbb E_j S_{ij}$ and integrate over $i$. Symmetry gives (4), paying at most $2\kappa$ for the remaining error.

No term from $i=j$ is charged to a genuine witness in (5). In particular $P$ need not vanish in a zero-count system.

## 3. Short odd cycles on the columns

Take any integer $\ell\ge3$, $d>0$, and suppose
$$
                  \delta/d\le (640\ell^2)^{-2}.                    \tag{7}
$$
Remove columns of total $\pi$-mass at most
$$
                        128\ell^2\sqrt{3D}/d .                     \tag{8}
$$
From the induced shadow keep all edges $ij$ with
$$
                         L_{ij}\le d/(64\ell^2).                   \tag{9}
$$
Then the remaining graph has **no odd cycle of length at most $\ell$**. In fact there is one distribution of cuts for which **each** remaining edge fails to cross with probability less than $1/\ell$. For $N=0$ condition (9) is automatic. More generally the discarded edges have total ordered $\pi\times\pi$ weight bounded by (5) times $64\ell^2/d$. One may also work with the exact edge costs instead of their sum.

Here is the proof. Set $h=1/(4\ell)$, let $J=1_{\{r\ge1/2\}}$ and $I=1_{\{|r-1/2|\le h\}}$ on the vertices, and put $m=\mathbb E_x I(x)$. By [triangle coupling (2)](triangle-coupling.md) the probability law $\nu$ of $r$ biased by $r/d$ is within $\sqrt{6\delta/d}$ in $W_2$ of the probability law $2t\,dt$ on $[0,1]$. Consequently
$$
             m\ge dh/2,\qquad
             H:=d/2-\mathbb E_x(2r-1)_+\le10\sqrt{d\delta}.         \tag{10}
$$
Indeed, the reference interval $|t-1/2|\le h/2$ has probability $h$. Under the coupling at most $24\delta/(dh^2)\le h/2$ can move out of the larger interval, using (7). The ambient measure of the latter is at least $d$ times its biased measure. Also the function $(2-1/t)_+$ with value zero at zero is $4$-Lipschitz and has reference mean $1/2$. Multiply its mean under $\nu$ by $d$ to get the second term defining $H$.

Use the single vertex test
$$
      g=2(J-1/4)-(2J-1)I,\qquad e_i=|\mathbb E_x g(F_i-r)|.
$$
It satisfies $|g|\le3/2$. Thus (3) and (4) give $\mathbb E_i e_i\le\sqrt{3D}$. Discard each column with $e_i>d/(128\ell^2)$, proving the budget (8).

For any two columns define the nonnegative cost
$$
 A_{ij}=\mathbb E_x\left[(1-J)F_i F_j+J(1-F_i)(1-F_j)\right]
       =c-\mathbb E_x J(F_i+F_j-1).
$$
By the second identity of (6), $2c\le(d_i+d_j+L_{ij})/2$. The probability that the two columns agree on the middle band, in whole-space units, satisfies
$$
 \begin{split}
 \mathbb E_x I\,1_{\{F_i=F_j\}}
 &\le 2A_{ij}+\mathbb E_x I(2J-1)(F_i+F_j-1)\\
 &\le 2hm+2H+e_i+e_j+L_{ij}/2 .                                \tag{11}
 \end{split}
$$
For the first line the pointwise identity on the band uses twice the minority agreement and the signed sum of the two bits minus one. Off the band the remaining charge is nonnegative. For the second line insert the bound on $2c$, replace each $F_i,F_j$ by $r$ at the cost of the two test errors, and use $I|2r-1|\le2hI$.

Choose $x$ uniformly on the band and cut the columns by $F_i(x)$. By (7)–(10) the last four terms of (11) together cost at most
$$
        \left(\tfrac1{32}+\tfrac1{64}+\tfrac1{128}\right)d/\ell^2
                         <m/(2\ell).
$$
The first term costs $m/(2\ell)$. This proves the claimed per-edge bound. On any odd cycle at least one edge fails every cut, contrary to the sum of the failure probabilities for a cycle of length at most $\ell$.

## 4. Quantifiers and a forcing criterion

Thus if $d$ stays bounded below and $\Gamma\to0$, then for each fixed $\ell$ the shadow of a zero-count system on the sampled columns has odd girth greater than $\ell$ after removing $o(1)$ column mass. We may even let $\ell$ grow with $\ell^2\sqrt{\Gamma}/d\to0$. This last assertion follows from $\delta\le2\Gamma/3$, $D\le\Gamma$ and $d\le1$. For each such $\ell$, a collection of odd cycles of length at most $\ell$ with vertex marginals dominated by $C\pi$ gives a direct test. More precisely, if a random cycle satisfies $\Pr[i\text{ belongs to it}]\le C\pi_i$, then (7) and $128 C\ell^2\sqrt{3D}<d$ force a witness. Indeed a cycle then survives the vertex deletion with positive probability, and (9) is automatic if there is no witness. The edges of the cycles do not have to occur at positive product density.

For a zero-count system all reciprocal successes in $P$ come from equal indices. If $i\ne j$ and their edges at $x$ are the same block, the two crosses are loops. Otherwise the two blocks through $x$ have four distinct other vertices and two occupied disjoint crosses complete two further distinct blocks. Thus a test for existence can compute (7) and (8) using only the shadow, replacing $P$ by $\sum_i\pi_i^2d_i$ under the zero-count hypothesis.

These criteria use an additional small moment loss. They do not prove that a dense zero-count system must admit such a distribution on its vertices.

[DATA] [Local checker](code/check_codex_weighted_shadow.py) verified (1) on 33234 general matching pairs. It also checked the symmetric identities, witness charges, column-test estimate and middle-band inequality (11) on 284713 weighted pairs in all 5902 labelled linear triple systems of orders one through seven, with one seeded weight vector per system. Of these systems 2272 were free of witnesses. These checks cover finite steps only. The small-defect asymptotic regime is outside this enumeration.
