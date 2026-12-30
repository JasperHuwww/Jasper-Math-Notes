# All fixed moments on the list attached to a hole

[PROOF, provisional research note] Work at half density with subcubic box count and $K_5(X,Z;Y)=o(1)$. Use [product columns §§2–3](../product-columns.md) for the hole $a,b$, its set $S=S_{ab}$, the associated $c_s$, the extension $w(p)=Z_p(a,b)$ and the mean of $q(1-q)$. Use only holes of size at least $n/8$, ignoring the negligible rest. All assertions in mean below use the uniform law of these holes and a fixed number of independent uniform indices in $S$. They also hold on dominated subevents before renormalization.

## 1. Conditional distribution

For each $s\in S$ and row $p$ write
$$
      u_s=w g_{c_s},\qquad v_s=f_s u_s .
$$
These are functions of $p$. The only structural fact needed initially is $u_s(p)=1$ on $F(p,s)=1$ up to vanishing mean error by [odd extension (2)](../odd-extension.md). We can correct these errors in the moment calculations. Hence $u_s+v_s=1+f_s$, and $u_s-f_s,v_s-f_s$ are nonnegative. They vanish when $f_s=1$ and on its negative positions one is two and the other zero.

Fix an integer $m\ge1$. For a subset $J\subseteq [m]$ put
$$
             M_J=\mathbb E_p\prod_{i\notin J}u_{s_i}(p)
                                      \prod_{i\in J}v_{s_i}(p).
$$
Then in $L^1$ over the hole and list,
$$
 M_J =
 2^m\Pr_p\left(f_{s_i}(p)=-1\ \forall i,\ 
                  \{i:u_{s_i}(p)=-1\}=J\right)+o_{L^1}(1).        \tag{1}
$$
In particular all $2^m$ numbers simultaneously have negative part $o(1)$ and sum $1+o(1)$ in probability. For even $m$ these numbers are purely original column tests,
$$
                M_J=\mathbb E_p\prod_i g_{c_{s_i}}(p)
                                        \prod_{i\in J}f_{s_i}(p). \tag{2}
$$

To see (1), replace each chosen factor $\ell_{s_i}$ by $\ell_{s_i}-f_{s_i}$ in turn. At a replacement the other factors are fixed given the hole and the other indices. Their product has norm at most $2^{m-1}$ in absolute value. Averaging over $s_i$ the absolute value of the inner product of that product with $f_{s_i}$ costs $o(1)$ by cut discrepancy, uniformly in the chosen set of size at least $n/8$. The fully replaced product is the indicated event times $2^m$. Its total over $J$ is $\prod_i(1-f_{s_i})$, whose row mean is $1+o_{L^1}(1)$ by the same telescoping estimate. The error under the original uncorrected signs is negligible for fixed $m$ by a union bound.

More explicitly, after fixing a typical list, the law obtained by first sampling $J$ with the normalized frequencies on the right of (1), then drawing independent fair signs $b_i$ and setting
$$
                   f_{s_i}=b_i,\qquad
                   u_{s_i}=b_i^{1_{\{i\in J\}}}                   \tag{3}
$$
has vanishing total variation distance in mean to the actual law over $p$. To verify all joint sign moments of the two arrays, cancel squares and combine $f_{s_i}u_{s_i}=v_{s_i}$. Any isolated factor $f_{s_i}$ has negligible moment by cut discrepancy, as in the model. Otherwise the remaining product is a moment of $u$ and $v$ on a subset of positions. Formula (1) on this subset gives the same answer as marginalizing the full frequency law because the omitted factors $1-f_{s_i}$ can be replaced by one at vanishing cost. These finitely many signs determine the probabilities of every pattern by expansion. One can insert a bounded nonnegative weight on $p$ depending on the hole but independent of the sampled indices, using unnormalized mass throughout. No assertion for weights depending arbitrarily on the list is made.

## 2. Positive averages and many incoming directions

Set $q(p)=\mathbb E_{s\in S}u_s(p)$. Then $\mathbb E_s v_s=1-q+o_{L^1}(1)$, and $q$ is within $o_{L^1}(1)$ of $[0,1]$. By [product columns (6)](../product-columns.md),
$$
              \liminf\mathbb E_{a,b,p} q(p)(1-q(p))>0.
$$
Consequently for some absolute-in-the-sequence $\eta>0$ the interval $[\eta,1-\eta]$ has probability at least $\eta$ for all sufficiently large $n$. Independence conditional on the hole gives
$$
       \liminf\mathbb E M_J\ \ge\ \eta^{m+1}
                    \qquad(J\subseteq[m]).                        \tag{4}
$$
This is separate for each prescribed pattern. It does not imply a positive lower bound simultaneously for every $J$ on the same list.

There is a useful version **simultaneous in a different sense**. For almost every list in the probabilistic limit, let $p_i$ denote the mass assigned by (1) to $i\in J$ (sum over those patterns). Then
$$
     p_i=1-\langle w,g_{c_{s_i}}\rangle +o_{L^1}(1)
$$
by (3). Thus any $M_J\ge\epsilon$ forces all the positions in $J$ to have distance at least $\epsilon/4$ from $w$ in ordinary Hamming distance, outside negligible mass. For such positions
$$
                     \langle w f_{s_i},g_{c_{s_i}}\rangle
                                             \ge\epsilon/2
$$
by $u+v=1+f$. These conclusions are not inferred for positions outside $J$.

For every fixed even $m$ and nonempty $J$ there is some $\epsilon>0$ such that a positive fraction of hole lists passes $M_J\ge\epsilon$ and these simultaneous lower bounds. Fix any position $i\in J$. By averaging, a positive fraction of choices of hole and all other indices admit at least $\epsilon' n$ distinct choices of $s_i$ with the displayed conclusions. At any such fixed choice use the projection proof of [intermediate rank §3](intermediate-rank.md) with $w$ unchanged, or with
$$
                w'=\prod_{j\ne i}g_{c_{s_j}}
                               \prod_{j\in J\setminus\{i\}} f_{s_j}.
$$
The second option uses (2) itself. The passing $g_{c_{s_i}}$ contain at least $R_f(\tau)$ distinct vectors with successive distance bounded below from the span of their predecessors, for some $\tau>0$. This recovers the first-position distinction in the mixed test with two indices. A list passing a prescribed mixed test gives no packing guarantee for a position outside $J$.

## 3. Pair interpretation

For $m=2$ put $h_i=\langle w,g_{c_{s_i}}\rangle$ and $k_{12}=\langle g_{c_{s_1}},g_{c_{s_2}}\rangle$. In the order $\emptyset,\{1\},\{2\},\{1,2\}$ the four moments are, up to $o_{L^1}(1)$,
$$
                     k_{12},\quad h_2-k_{12},\quad h_1-k_{12},
                     \quad1-h_1-h_2+k_{12}.
$$
In particular $\max(0,h_1+h_2-1)\le k_{12}\le\min(h_1,h_2)$ up to negligible mean error. For any fixed list there is a simultaneous representation of the corresponding pair moments by the intersection probabilities of events in the same probability space. This uses all the marginal estimates in §1. It is not a representation of all $n$ columns simultaneously, and in particular does not convert an average defect to pointwise identities on adaptively chosen test rows.
