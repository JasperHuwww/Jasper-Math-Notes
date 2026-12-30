# Keeping the internal label in the endpoint

[PROOF, provisional hand proof] In this note a triangle keeps both its labels as vertex coordinates. Two consecutive steps can then be compared on the intersection of two known strips with exactly one unknown activation. The power bound for the multiplicity at length two below applies to arbitrary lists of paths with their own counts. For greater lengths the relative prediction argument gives a positive fraction. These are different conclusions from those of [averaged powers](averaged-powers.md).

## 1. The bipartite graph

Use the half regime, $N=o(n^3)$, $R=1+N/n^2$, $v=n/R$. The actual matching on label $s$ is $P_s$ from $X$ to $Z$ with inverse $T_s$, range $B_s$, domain $A_s$. Use shadows $F,G,H$ and $g=2G-1$. Consider a list of records $(a,s,b,c)$ with keys $(a,b,s)$ and $(b,c,s)$. The list has at most $n^3$ records and satisfies
$$
     n^{-4}\sum_{a,s,b,c\ {\rm listed}}\sum_{z\in B_s\cap B_b}
           1_{\{g(a,z)\ne g(T_b z,c)\}}=o(1).                      \tag{1}
$$
This is the single $H$ test. All occurrences are counted in their original full denominator. Write
$$
       \Lambda((s,a),(b,c))=n\,1_{\{(a,s,b,c)\ {\rm listed}\}}.
$$
This is the probability kernel of a bipartite graph of maximum degree $n$ on parts $Y\times X$ and $Y\times Z$, with ordinary matrix entries $1/n$ on the edges. At any vertex the other endpoint's label determines the edge by the keys. Attach the following signs to its vertices on the indicated domains:
$$
       U_{s,a}(z)=g(a,z)\quad(z\in B_s),
       \qquad V_{b,c}(z)=g(T_b z,c)\quad(z\in B_b).
$$
They agree on the overlap up to (1). For a real triangle $(a,s,t),(x,b,t),(x,s,c)$ with the three holes, replacing $(s,a)$ by $(s,t)$ gives a move from an occupied $YZ$ cell to a missing one using the real row $x$. This relabelling is injective on the nonisolated left vertices.

A list of paths may be any subset of the ordered paths of a given length. The lists used on consecutive edges may be different, each satisfying (1). A path of length $l$ has denominator $n^{l+2}$, by fixing the first vertex and then the $l$ new labels. With one list the endpoint densities are the alternating products starting with $\Lambda$ or $\Lambda^*$. At length two these densities are exactly the integer counts of intermediate vertices.

## 2. A uniformly positive exponent at length two

For an arbitrary list of length-two paths going in either direction let $m$ be the number on this list with the same endpoints. For some absolute $\gamma>0$ and every fixed $C<\infty$,
$$
         \boxed{\quad n^{-4}\#\{\text{listed paths}:m\le C v^\gamma\}
                                          =o(1).\quad}              \tag{2}
$$
In particular either endpoint can be held fixed in the definition of the count, with both labels included in the endpoints. The exception estimate is averaged over all endpoints.

For left-to-left paths fix the two endpoint labels $s,j$. Let $D=B_s\cap B_j$. Except for $o(n^2)$ choices we have $|D|\ge n/5$ by the cut of $H$ and a second moment. Each fixed pair accounts for at most $n^2$ paths. The middle label $b$ acts by a partial injection $a\mapsto a'$ from first to last row, by the two keys at each step. On $D\cap B_b$ the endpoint signs $g(a,z),g(a',z)$ agree outside negligible full mass. Indeed each edge error has at most $n$ extensions and the middle code cancels. If (2) fails, restrict to its light part, and then choose a pair $s,j$ with a positive fraction of $n^2$ paths, $|D|\ge n/5$ and vanishing normalized error. At most $C v^\gamma$ columns $b$ send any $a$ to any given $a'$.

For right-to-right paths fix the endpoint labels $b,d$, and write $D=B_b\cap B_d$. The variable middle label is $s$, and the compared signs are $g(T_b z,c)$ and $g(T_d z,c')$ on $D\cap B_s$. These are two column families of $g$ on possibly different row strips of the same size, each reindexed by a fixed injection. Again at fixed $s$ the map $c\mapsto c'$ is a partial injection. Thus both directions reduce to the following strip comparison.

### 2.1. Details on the smaller strip

Take any $D$ of size at least $\kappa n$ with $\kappa=1/5$. Let $A_i(z),B_j(z)$ on $D$ be the two sign families just described, with indices in parts of order $n$. For the proof it suffices that each is a row or column family of $g$ reindexed in its test argument by a fixed injection. Write $\phi_r$ for the partial injection in column $r$, and suppose
$$
    n^{-3}\sum_{i,r:\phi_r i=j}\sum_{z\in D}
                   H(r,z)1_{\{A_i(z)B_j(z)=-1\}}=o(1),
$$
where $j$ is the determined output. Suppose the table has density at least $\delta'>0$ and each output is repeated at most $M=o(v)$ times per row. Put $\zeta=(\kappa/4)^4/4$ and $\sigma=\zeta^4/200$.

Apply [uniform tip power §2](../uniform-tip-power.md) as in [one-test powers §5](one-test-powers.md) on the image of the strip for the output family. The sign approximation at position $(i,r)$ is $B_j(z)\simeq A_i(z)(2H(r,z)-1)$. The input factor and the column factor may be arbitrary signs there. If the outputs are rows use the transposed host. For clarity, the first rectangle activation per output is at least $\kappa/4$ off $o(n)$ outputs by cut. After the color selection the fourth-power loss allows restriction with threshold $\zeta$. The second rectangle gives $\zeta^4$ before the comparison errors, greater than $100\sigma$. The only multiplicity-dependent angle errors cost $O(M/v)=o(1)$. Therefore outside $o(n^2)$ positions the approximation fails on more than $\sigma n$ tests. This uses the common strip $D$ before imposing $H(r,z)$.

For explicit constants take independent uniform probes $z_i$ in the full ambient set, $m_0=\lfloor\ln v\rfloor$. Extend the **input** sign family to all coordinates by extending its injection to a bijection. Use the actual uniform table law on occupied positions, with input marginal $\mu$, and define a prediction prior $\pi=(\mu+\mathrm{Unif})/2$. For the input sign $X_\ell$ at probe $\ell$ let $d_\ell$ be the difference from its conditional mean under $\pi$ given the preceding signs at fixed probes. Use observation $Y_\ell=1_D(z_\ell)B_j(z_\ell)$, padded by zero.

The small-uncertainty estimate of [uniform tip power (8)](../uniform-tip-power.md) gives $\Pr[d_\ell X_\ell<2\lambda]\le128\lambda+o(1)$ in the actual law for fixed $\lambda=\sigma/512$. The details are in [one-test powers §4.1](one-test-powers.md). The ambient extension is used here, so no rescaling of $\lambda$ by the strip density is needed. On $D$ use
$$
 A_i B_j=(2H-1)+2\,1_{\{A_i B_j\ne 2H-1\}}-4\,1_{\{H=1,\ A_i B_j=-1\}},
$$
where the indices on the left refer to the table position. Multiply by the current nonnegative prediction weight $d_\ell X_\ell$. The baseline has mean $o(1)$ by cut at fixed input and prefix since there is just one entry per table position. The last term costs $o(1)$ by the hypothesis. Thus $\mathbb E d_\ell Y_\ell\ge\lambda\sigma=:\xi$ for large orders. Log Jensen with $t=\xi/8$ and conditional centering give
$$
        \exp(m_0\xi^2/16)\le
             \mathbb E\prod_\ell(1+t d_\ell Y_\ell)\le 2 M/\delta' .
$$
For the last inequality sum at fixed output and probes over the input under $\pi$ and use the repetition bound. Hence $\gamma=\xi^2/32$ suffices for (2). The proof of (2) never assumes a uniform lower bound on the density in an individual fibre.

### 2.2. Local replacements and actual matchings

On a path of any fixed length sampled from the full product of the given edge lists, almost every path in units $n^{l+2}$ admits more than $C v^\gamma$ alternatives for **each** single interior vertex, fixing the rest of the path. Indeed the exceptional subpaths of length two have at most $n^{l-2}$ extensions each. At any collection of pairwise nonadjacent interior positions these choices may be made independently. For a thinned list of long paths this counts alternatives in the original product of edge lists, with no assertion that the alternatives survive arbitrary joint thinning.

For actual triangle lists a left-to-left path with endpoints $(s,t),(j,t')$ in the occupied coordinates goes through $(b,c)$ precisely when
$$
      x=T_s c,\quad x'=T_j c,\qquad P_b x=t,\quad P_b x'=t'
$$
and the two corresponding triangles are retained. Thus (2) counts simultaneous real transitions from $(s,j)$ to $(x,x')$ by the common symbol $c$, then to $(t,t')$ by the common label $b$. The relabelling keeps the entire two-step denominator. Distinct choices of $(b,c)$ here do not signify distinct endpoints of the operator $T$ of [averaged powers §2](averaged-powers.md).


## 3. Relative powers of the retained-label graph

Assume a single list of mass at least $\delta>0$. Let $d$ be the least rank capturing $1-\epsilon$ of the squared singular mass of $g/n$, with fixed $0<\epsilon<1$, and assume $v/d\to\infty$. Alternatively take $d=1$ with no extra hypothesis. For each fixed $l\ge1$ there are $\eta,c>0$ depending only on the fixed parameters such that for $L$ the alternating $l$-fold product starting at either end,
$$
               \boxed{\quad \int L\,1_{\{L\ge d(v/d)^c\}}
                                       \ge\eta .\quad}              \tag{3}
$$
This part establishes positive mass. Statement (2) gives the separate absolute lower tail at length two.

### 3.1. A pairing with a residual

Here is the input to [return powers §§2–5](../return-powers.md), including the changes needed for this graph. Denote the state on the first side by $w$ and the other state by $y$. For the forward operator $B=\Lambda$ take $w=(s,a)$, $y=(b,c)$ and
$$
      X_w(z)=H(s,z)g(a,z),\qquad Y_y(z)=H(b,z)g(T_b z,c).
$$
For $B=\Lambda^*$ interchange $X,Y$ and use the reversed state names. Use zero padding throughout. In the relative case $d\to\infty$ by cut of $G$. Choose a dyadic $k$ between $d/L_0$ and $d-1$, with $L_0=\min(\sqrt d,\exp(\sqrt{\ln(v/d)}))$, such that $k\sigma_{k+1}^2=o(1)$ for the singular values of $g/n$. This is possible by summing the squared singular masses over disjoint dyadic intervals, and $d/k\le(v/d)^{o(1)}$. Let $D$ be the top $k$ terms of $g$ in entry scale, with residual $J=g-D$. In the absolute case set $k=1$ as norm parameter and take $D=0$, $J=g$. Let $U$ be the input observation $X$ with $g$ replaced by $J$. Then
$$
          \|U\|_{\rm op}\le 1/\sqrt k,\qquad
          \sup_w\|U_w\|_2\le1,\qquad
                      \langle U,BY\rangle\ge\tau>0.                 \tag{4}
$$
For the norm, at fixed state label the test coordinate is restricted to that label's strip and possibly reindexed by a partial injection. Thus use the residual operator or its transpose, with norm at most $1/\sqrt k$, and average the squared actions. The row estimate follows by the row and column norms of the residual.

For the pairing, on a record integrate only over $B_s\cap B_b$. By (1) the output sign can be replaced there by the input sign in the pairing up to $o(1)$ by Cauchy. At fixed $(s,a)$ the possible $b$ form a binary mask. The cut of $H$ removes $H(b,z)$ at cost $o(1)$ against $H(s,z)J(a,z)g(a,z)$ of norm at most one, since the centered probability operator norm is $o(1)$. Next at fixed $a$ average the weights over $b$ and remove $H(s,z)$ the same way. The row mean of $Jg$ is the squared row norm of $J$. For the reverse orientation first fix $b,c$ and remove $H(s,z)$. Reindex $z=P_b p$ on the domain and then remove $F(p,b)$ at fixed $c$ using the averaged weights in $b$. This gives the squared column norm of $J$.

In the relative case the separated-rank spread in [adaptive triangles §2](../adaptive-triangles.md) gives mean absolute error $o(1)$ of the squared row and column norms of $J$ from the total squared energy, at least $\epsilon$. In the absolute case these norms equal one. This proves the claimed pairing with lower bound $\delta\epsilon/4-o(1)$, using $\epsilon=1$ in the absolute case.

### 3.2. The conditional prediction after a return

For clarity suppose that (3) fails and take a diagonal sequence with light threshold $Q=d(v/d)^{o(1)}$ and discarded mass $o(1)$. Extend to a fixed even length $2h\ge l$. By substochasticity,
$$
            A=(BB^*)^h=\lambda+E,\qquad 0\le\lambda\le Q,\quad
                       E\ge0,\quad\int E=o(1).
$$
Using $P=BB^*$ and $f(t)=(\sum_{j=0}^{p-1}(1-t)^j)^h$ with a sufficiently large fixed $p$, set $r=f(P)U/C$ for a fixed sufficiently large $C$. Its row norms are at most one and $\|r\|_{\rm op}\le1/\sqrt k$. Since $\|(I-P^h f(P))B\|\le h/\sqrt{2p+1}$ and $E$ has small mass, (4) gives $\langle \lambda r,BY\rangle\gg1$. By Cauchy, with auxiliary state $i$ on the first side,
$$
        \int \lambda(w,i) B(w,y) C(i,y)\gg1,\qquad
                 C(i,y)=\langle r_i,Y_y\rangle^2\le1 .              \tag{5}
$$
The scalar $C$ in the rescaling is distinct from this kernel.

Draw $m_0=\lfloor\ln(v/d)\rfloor$ independent uniform test symbols. At fixed $i$ and fixed first-state label, predict $X_w(z_j)$ under the law on the free vertex of $w$ proportional to $\lambda(w,i)$. Use the previous signs at the earlier probes and the given probes. Write $b_j(w,i)$ for the current sign minus this conditional mean. On a zero fibre take it to be zero. The observation may be zero off the label's strip, which is known at fixed label, so there are at most $2^{m_0}$ possible histories. We claim
$$
         \mathbb E\lambda(w,i) B(w,y) C(i,y)
                        b_j(w,i)Y_y(z_j)\gg1                        \tag{6}
$$
uniformly in $j$, using the full denominator.

Indeed the intersection of the two label strips has size at least $n/5$ off $o(n^2)$ pairs of labels, costing $o(1)$ in (5) since there are at most $n$ edges per pair and $\mathbb E_i\lambda(w,i)\le1$. Fix the labels and earlier probes. On the intersection use [relative innovations §4](../relative-innovations.md) for weighted packing of predictions on this fixed strip, reindexed by $T_b$ for a reverse input. Explicitly at each $i$ group the free vertices with at most $\omega n$ prediction mistakes, $\omega=(1/5)^2/200$, by predicted string. Give each vertex weight $\lambda(w,i)/n$. Discard vertices with fewer than $n/15$ positive places on the strip by cut and the first marginal. The disjoint-class charge gives a bound $O(Q/v)$ for the average over $i$ of the sum of squared group masses, since $\mathbb E_i\lambda(w,i)\lambda(w',i)\le Q$ and the diagonal is counted. Thus the average covered mass is at most
$$
             o(1)+O(\sqrt{2^{m_0}Q/v})=o(1).
$$
Uniformity in the labels and prefix follows from the uniform cut and the common angle bound. At fixed labels a free input vertex determines the output. Hence the same loss bound applies in (5). On each remaining edge and index the current error times the input sign is nonnegative, and at least one on more than $\omega n$ tests in the intersection. Outside this intersection either the observation or the prediction difference vanishes. The error from replacing the input sign by the output there is $o(1)$ by (1) and the first marginal. This proves (6).

### 3.3. Closing the relative bound

Use two additional independent probes $e,e'$ and form
$$
    V(w)=\mathbb E_i\lambda(w,i)r_i(e)r_i(e')b_j(w,i),\qquad
    Y'(y)=Y_y(e)Y_y(e')Y_y(z_j).
$$
Then $\mathbb E\langle V,BY'\rangle\gg1$ by (6) and $\mathbb E\|V\|^2\le4$ by Jensen and the row bounds. Thus $\mathbb E\langle V,A V\rangle\gg_h1$ by Cauchy and spectral Jensen. Expand over $e,e'$ to obtain a pairing of two prediction differences with nonnegative weight
$$
            A(w,w')\lambda(w,i)\lambda(w',i')
                              \langle r_i,r_{i'}\rangle^2 .
$$
Replacing $A$ by $\lambda$ costs $o(1)$ after averaging $i,i'$, by the bounded differences and the marginal bounds. The resulting weight has mass bounded below and at most one. For a sufficiently small fixed $t>0$, log Jensen as in [return powers (8)](../return-powers.md) gives integral $\gg\exp(c' m_0)$ of the positive product with factors $1+t b_j(w,i)b_j(w',i')$ under this weight, for some $c'>0$.

For the upper bound replace only the first $\lambda(w,w')$ by $Q$. At fixed label of $w$, fixed $i,w',i'$ and probes, the product integrates to one under the conditional law of the free input vertex, by removing its last factor successively. Integrate the remaining normalizing mass over the label and use both column marginal bounds on the auxiliary factors. The upper bound is
$$
             Q\,\mathbb E_{i,i'}\langle r_i,r_{i'}\rangle^2
                            \le Q/k=(v/d)^{o(1)} .
$$
This contradicts the preceding lower bound. It proves (3) and, by squaring the endpoint densities at large enough fixed even lengths, a lower bound $d(v/d)^c$ for each fixed positive spectral moment of $\Lambda$, reducing $c$ to absorb a fixed constant if necessary.

This argument transfers [return powers §§3–5](../return-powers.md) to a graph with one label retained at each end. It does not establish a lower tail on every joint thinning at arbitrary lengths or remove that coordinate from (3).

## 4. Checks and limitation

[DATA] [Checks](check_retained_labels.py), seed 1157385, used 210 partial cyclic boards of orders 4 through 9 and 1,013 retained edges. They gave 13,060 integer endpoint identities, 6,571 paired matching counts, 6,472 comparisons with error charges and 1,248 weighted product normalizations in both orientations. The tests include off-diagonal repeated endpoints, zero-padded probes and deletions. The asymptotic power and removal estimates are hand proofs.

[Limit] The model of [averaged powers §6](averaged-powers.md) shows that the path concentration conclusions for this graph by themselves need not survive forgetting the labels. That example has neither the required angular law nor actual triangle closure.

