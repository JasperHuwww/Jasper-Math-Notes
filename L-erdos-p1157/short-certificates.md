# Universal short lists for the diagonal inputs

[PROOF, provisional hand proof for independent audit] At fixed accuracy the entire collection of bounded diagonal tests can be replaced by a single host-independent list with $O_\epsilon(n\log^2(2n))$ bits per member. The approximation is simultaneous against all choices of the other three slots, even on a partial table. It strengthens [strip certificates](strip-certificates.md), using only elementary matrix concentration and finite-dimensional projection.

## 1. The seminorm

Fix a partial Latin table $T$ of order $n$ and a pivot convention with matchings $M_s$. Put $\mathcal H=L^2(X\times Y)$ on uniform measure. For each array of signs $a_s(x),b_s(u)$ on incidences put
$$
 (A_{a,b}g)(x,y)=
     \frac1n\sum_{s:\ x\in\mathrm{dom}(M_s),\ y\in\mathrm{im}(M_s)}
         a_s(x)b_s(M_s^{-1}y)\,g(M_s^{-1}y,M_sx).                  \tag{1}
$$
Let
$$
          \mathcal D_T(f)=\sup_{a,b,\ |g|\le1}
                                    |\langle f,A_{a,b}g\rangle|.
$$
This is the normalized matched-square test at one cross with free bounded real entries in all other slots, including on holes at the other cross. The two arm functions can be taken to be signs by linearity. Interchange of arms permits the same test for the second cross. The operator inside the average at each label is a signed partial permutation, so $\|A_{a,b}\|\le1$. In **unnormalized matrix trace** units,
$$
                           \|A_{a,b}\|_{\rm HS}^2\le n .            \tag{2}
$$
Indeed in any row $(x,y)$ of the matrix the nonzero entries $1/n$ in magnitude are in distinct columns, because $M_s x$ determines $s$ given $x$. There are at most $n$ entries in that row. The conversion to an orthonormal basis does not change the matrix since both sides have the same uniform scaling.

Use $\|\cdot\|_{\rm rect}$ for the normalized absolute pairing supremum against a product of two unit-bounded real vertex tests. For every $0<\epsilon<1$ there is a dictionary $\mathcal F(n,\epsilon)$ of real arrays bounded by one, depending on **neither** the table **nor** the array to be approximated, such that
$$
 \log|\mathcal F(n,\epsilon)|\le C\epsilon^{-4} n\log^2(2n/\epsilon).
                                                                    \tag{3}
$$
For each $|f|\le1$ there is $f'\in\mathcal F$ with
$$
          \max\{\mathcal D_T(f-f'),\,\|f-f'\|_{\rm rect}\}
                                                     \le\epsilon. \tag{4}
$$
A single representative works simultaneously against all the other inputs.

## 2. A host-independent family of low-dimensional spaces

Take $\tau=\epsilon/16$. For any $A=A_{a,b}$ sample with replacement $l=\lceil C_1\tau^{-2}\log(2n)\rceil$ of its signed partial permutations. By [Latin menus (3)](latin-menus.md) there is a sample with average $B$ satisfying $\|B-A\|\le\tau$. Indeed the deviation tail is at most $2n^2\exp(-l\tau^2/8)$. The record for a sampled permutation consists of a partial matching between the two $n$-sets and the two lists of signs on it. It costs $O(n\log(2n))$ bits, even when the host is unknown.

Let $E_B$ be the span of the **left** singular vectors of $B$ at singular values $>2\tau$. Then
$$
             \dim E_B\le n/\tau^2,\qquad
             \|(1-P_{E_B})A\|\le3\tau .                            \tag{5}
$$
On every unit vector of $E_B$ the adjoint of $A$ has norm at least $\tau$, so the rank bound follows from (2). For the second assertion use $\|B-A\|\le\tau$ and the cutoff. Thus keep the subspaces of this dimension bound produced by **all** lists of $l$ signed partial permutations of matching form. No description of the unsampled matching family or its sign choices is used. Add the spans of all matrices $u(x)v(y)$ with $u,v$ signs. The logarithm of the number of candidate spaces is $O(\tau^{-2}n\log^2(2n))$.

## 3. Bounded representatives

In the unit ball of each candidate space take a fixed $\epsilon/16$-net, of size at most $(1+32/\epsilon)^{\dim E}$ by disjoint smaller balls. A record $(E,z)$ constrains the approximation $h$ by
$$
                         \|P_E h-z\|_2\le\epsilon/16 .
$$
For each feasible list of at most $\lceil 16/\epsilon^2\rceil$ such records decode its unique minimum squared-norm element subject to all the constraints and $|h|\le1$. All sets are closed and convex. The dictionary of these decodings satisfies (3). No computational bound on the decoder is required.

To find a list, start with the empty list and always keep $f$ feasible. If the current decoding $h$ violates (4), some candidate space has
$$
                            \|P_E(f-h)\|_2\ge\epsilon/2.
$$
For the rectangular test use a product of signs. Otherwise use the witnessing operator in (1), and (5) with $\|g\|_2\le1$ and $\|f-h\|_2\le2$. The omitted contribution costs at most $6\tau$. Append the record of a net point within $\epsilon/16$ of $P_E f$. Every new feasible point $h_1$ then has $\|P_E(h_1-h)\|\ge3\epsilon/8$. By the variational inequality of the old minimum, $\langle h,h_1-h\rangle\ge0$. Thus the squared minimum increases by at least $9\epsilon^2/64$. It cannot exceed one. This proves (4). In particular there is no clipping of a spectral projection, which could have destroyed its small cut error.

## 4. Short tests at the matched root

Allow two crossed tests $f,g$ as above. At the opposite arm let $w_s$ be any bounded real weight on its matching. Define $D_s(x,y)$ by [strip certificates (1)](strip-certificates.md). Use two root measures on triples,
$$
       \nu=n1_T,\qquad 1
$$
relative to normalized product. Simultaneously in both $L^1$ norms the function $D$ is within $3\epsilon$ of a member of a deterministic dictionary $\mathcal B(n,\epsilon)$ of unit-bounded functions with
$$
                 \log|\mathcal B|\le C\epsilon^{-4} n\log^2(2n/\epsilon).
                                                                    \tag{6}
$$
For the actual root measure, replace $f,g$ by their representatives in (4). Pair the error with its sign on the root matching edges. Each replacement costs at most $\epsilon$ by the definition of $\mathcal D_T$, even after the first replacement. For the product root measure the same cost follows from the rectangle estimate. For example fix $s,y$, average over $x,u$ with variables $x,M_su$, and absorb $w_s(u)g(u,y)$ into the second unary test. The sign of the error at the root is the first test. The other replacement is symmetric. Each contribution is in full units, including on incomplete matchings.

After replacement, at each $s$ independently sample $l'=\lceil 4/\epsilon^2\rceil$ uniform $u$ with replacement. Record each pair $(u,M_su)$, with a sign of expectation $w_s(u)$, using a null symbol on missing inputs. Average the $l'$ signed products. The expected sum of the two squared errors integrated in the two root measures is at most $2/l'$. Some sample therefore works in both $L^1$ norms. The lists cost $O(\epsilon^{-2}n\log(2n))$ further bits. This proves (6). In particular the decoder does not see the original table.

The same conclusion holds when the opposite arm is a dense kernel $0\le w(s,u,v)\le1$ or any signed kernel bounded by one, using $\mathbb E_{u,v}w(s,u,v)f(x,v)g(u,y)$. For the product root use the rectangle bound directly. For the actual root fix $s,u$, write $y=M_sx$, and test the error at $f(x,v)$ by a product of the root sign times $g(u,M_sx)$ and the function $w(s,u,v)$ of $v$. For the other cross use the inverse matching and hold $s,v$ fixed. The same sampling argument now uses uniform independent pairs.

## 5. Consequences for (H) and for scarce counts

Use for example $\epsilon=1/\log(2n)$ for large $n$. Level sets of the tests in (6) and of differences of two such tests, also with absolute values, have a total description cost
$$
                         O(n\log^6(2n))                            \tag{7}
$$
in bits. The decoder uses only this dictionary and a rank in the ordered list of at most $n^3$ threshold changes.

* If (H) fails, there is a subsequence and a member of this family of sets of volume $o(n^3)$ containing $\Omega(n^2)$ actual triples. Use (6) of [strip certificates](strip-certificates.md) with $g=f$. By (2) there the independent-root $L^1$ norm tends to zero, while the actual-root $L^1$ norm stays positive. The two properties pass to the dictionary approximation. Threshold its absolute value at a small fixed positive level.
* Under the sole small-count hypothesis [strip certificates (7)](strip-certificates.md) for a partial table $A$, a set of volume $o(n^3)$ from this family captures **all but $o(n^2)$** triples of $A$. Take $T=A$, and approximate $D^P-D^F$ there by the difference of two tests of §4. Its positive part is bounded away from zero in lower-tail probability on $A$ by (9) there and its independent-root $L^1$ norm tends to zero. Threshold slowly down to zero. As in that proof the result passes to the whole sequence by minimizing the two errors. The same argument applies separately to any mark after exposure of a larger host.

One can retain the maximum slice conclusion in both bullets. If the selected volume fraction is $\beta$, delete all slices at $s$ above fraction $\sqrt\beta$. This loses at most $\sqrt\beta n^2$ true triples by the matching property. The deletion is a deterministic function of the selected set. In fact one may do the same on all three axes and delete every one-coordinate fibre of length exceeding $\sqrt\beta n$. There are at most $\sqrt\beta n^2$ such fibres in each direction and each costs at most one actual triple. Thus the retained support has uniformly $o(n)$ possible completions **given any two vertices**, in every role. Here the bound is on the size of the candidate list obtained from a short common description, not on the number of actual completions, which is always at most one.

## 6. A multiscale improvement

One can replace the right sides of (3) and (6) by
$$
      C n\epsilon^{-2}\log^2(2n)\log^2(2/\epsilon)
                   \qquad(n^{-1}\le\epsilon\le1/2).                \tag{8}
$$
In particular (7) can be replaced by $O(n\log^4(2n)\log^2\log(4n))$.

First cover the **dual** tests $A_{a,b}g$, over all tables, by deterministic lists $\mathcal U(t)$ to $L^2$ error $t$, for $t\in[\epsilon/16,1]$. Include all product signs. Use §2 with $\tau=t/8$ and a $t/2$-net on each unit ball, then clip to $[-1,1]$ pointwise. Here the target $A_{a,b}g$ itself is bounded by one, so clipping is contractive toward it. This gives
$$
                    \log|\mathcal U(t)|\le Cnt^{-2}\log^2(2n).     \tag{9}
$$
The inclusion of tests with arbitrary arm weights in $[-1,1]$ can be obtained by using independent signs of the corresponding means each time one samples a label. The mean is then the desired weighted operator. Its trace bound (2) still holds.

Start at $h=0$. Given a violation of (4), orient a witnessing dual test $U$ so $\langle f-h,U\rangle>\epsilon$. Write $t_j=2^{-j}$ for $0\le j\le J=\lceil\log_2(8/\epsilon)\rceil$. Pick an approximant $U_j$ in (9) at each level, with $U_{-1}=0$. The residual pairing at $U_J$ is at least $3\epsilon/4$. Thus at some level with $V=U_j-U_{j-1}$,
$$
            \langle f-h,V\rangle\ge d=\epsilon/(2(J+1)),\qquad
            \|V\|_2\le3t_j .
$$
Record $j$ and the two approximants. Update by
$$
             h\longleftarrow \operatorname{clip}_{[-1,1]}
                        \big(h+d V/(9t_j^2)\big).
$$
This drops the squared distance to $f$ by at least $d^2/(9t_j^2)$ including after clipping. No preservation of a previously met constraint is needed. The process terminates and the sum of $t_j^{-2}$ over its recorded levels, with multiplicity, is at most $9/d^2$. By (9), fixed length indices at each recorded level, plus level and termination codes, cost at most (8) in total. The list consists of the outputs of all such records. It is actually enough to have (4) simultaneously for **all** hosts, since even allowing a different host at every violation does not affect the proof. Section 4 now gives the other assertion of (8).

The multiscale difference is essential to this bound. Encoding just the last approximant at every update would charge the cost at scale $\epsilon$ even for a violation already witnessed at scale one.

## 7. A deterministic discrepancy test for the full coloured law

Let $T$ be a full table, $\nu=n1_T$. In all three orientations take the dictionaries in §4 and add all products of three vertex signs. At every fixed accuracy $\epsilon$, suppose the discrepancy against $\nu-1$ of each bounded-length product of members is $o(1)$ uniformly, for every fixed length. One can instead use one sequence of accuracies decreasing sufficiently slowly. Then [independent profiles §1](independent-profiles.md) holds simultaneously on all orientations, including the comparison of ordered counts with the independent model using a common kernel for all the colours.

By the polynomial separation argument of [sampled patterns §5](sampled-patterns.md), any splitting $f_c$ of $\nu$ has a splitting $g_c$ of one matching its integrals against all the dictionary functions to within $\epsilon$. In particular the actual crossed pair marginals and the marginals of $g_c$ have rectangle distance at most $\epsilon$. In each four-slot count first replace one matched arm and then the other, leaving both actual crossed indicators in place. The first coefficient is $D$ of §4 with sparse opposite arm, the second is the dense variant there. Each costs at most $7\epsilon$, pairing the approximant with $f_c-g_c$ and paying for approximation in both measures. Once the arms are dense each crossed marginal can be replaced at cost $\epsilon$ by fixing all the other variables, since every remaining weight is unary in the two free variables or constant. Thus the whole cost is at most $16\epsilon$. For the converse assign a fixed finite kernel's types to the actual vertices at the desired frequencies up to rounding and colour the cells independently according to this kernel. Its tri norm discrepancy from the prescribed model tends to zero by the vertex sign tests on each of finitely many type boxes and the independent rounding bound. The forward comparison gives an approximating dense model within $o(1)$ in tri norm of that same prescribed kernel, so its counts agree by telescoping the linear four-edge pattern. This last proof does not require estimating coincidences first.

In fact for the operator estimate it suffices to add absolute values of **individual** members of §4 and dispense with products. Write $\Delta$ for their maximum discrepancy against $\nu-1$. Then
$$
              \mathcal D_T(f)\le\|f\|_{\rm op}+6\epsilon+\Delta
                         \qquad (|f|\le1).                          \tag{10}
$$
Indeed optimize the remaining arm by its sign, giving the integral of $|D|$ against $\nu$. Approximate $D$ by §4, change measure and use [strip certificates (2)](strip-certificates.md). This proves (C) since the normalized box fourth power bounds the fourth power of the operator norm and is bounded by the rectangle norm. In particular with vanishing errors the actual proportion of coincident crossed labels tends to zero. Test the two crosses by the same random sign of their actual label, with both matched arms unweighted. Its expected pairing is that proportion, and the expected box fourth power is $O(1/n)$ by Latin uniqueness, since away from equal rows or columns a nonzero expectation requires equal labels on opposite corners. No off-table extension is needed for this last test.

## 8. A uniform power bound from enumeration alone

For a uniform Latin table of order $n$, with probability at least $1-\exp(-c t^2n^2)$,
$$
             \mathcal D_T(f)\le\|f\|_{\rm op}+t
              \quad\text{for all }|f|\le1\text{ in all three pivots}
                                                                    \tag{11}
$$
whenever $C n^{-1/4}\log(2n)\le t\le1$. The constants are absolute. Here is the full entropy input. For every fixed $|h|\le1$,
$$
    \Pr\big\{|\mathbb E(\nu-1)h|>a\big\}
               \le 2\exp(C_1 n^{3/2}-a^2 n^2/4).                  \tag{12}
$$
In fact, in [sampled patterns (3)](sampled-patterns.md) the cost above $-2$ at probability $p$ satisfies
$$
     0\le I(p)=\int_0^1\log(1+p(t^{-2}-1))\,dt
                              \le\min(2,C_2\sqrt p).
$$
For the second bound integrate $\log(1+p/t^2)$ up to infinity and rescale. In a position with probabilities $p_i$ write $d=\log n-H_{ij}=\sum_i[p_i\log(np_i)-p_i+1/n]$. Each summand is nonnegative. At $np_i\ge e^5$ it is at least $4p_i$, paying twice $p_i I(p_i)$. Thus $\sum_i p_i I(p_i)\le d/2+C_3/\sqrt n$. The entropy of **any** random Latin square is therefore at most
$$
                 n^2(\log n-2)+C_3 n^{3/2}
                           -\tfrac12\sum_{ij}(\log n-H_{ij}).
$$
Condition on one of the two one-sided deviations in (12), if nonempty. The mean absolute distance of the position laws from uniform, summed over symbols and averaged over positions, is at least $a$. By Pinsker and Jensen the sum of the deficits is at least $a^2 n^2/2$. For the denominator there are at least $(n!)^{2n}/n^{n^2}$ full Latin squares by the doubly stochastic permanent lower bound, or just $\exp(n^2(\log n-2))$ by the [regular permanent inequality recorded by Gurvits, p. 2](https://arxiv.org/pdf/math/0510452#page=2). Indeed at remaining degree $d$ the latter gives at least $(d/e)^n$ matchings, using $(1-1/d)^{d-1}\ge e^{-1}$ for $d>1$ and treating degree one directly. Multiply the bounds and use $\log n!\ge n\log n-n$. This proves (12).

Use (8), (10) with $\epsilon=t/12$, applying (12) with $a=t/2$ to the absolute values at all three pivots. For the indicated range, choosing $C$ large absorbs both $C_1 n^{3/2}$ and the logarithmic family size into $t^2 n^2/32$. This gives (11). Without the probability calculation the same argument gives a finite enumeration bound on the number of exceptions at each $t$. No containment estimate for any prescribed collection of cells is invoked here.
