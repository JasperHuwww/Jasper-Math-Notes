# Residual columns and the scale of the defect graph

**Update.** [Label profiles](label-profiles.md) and [coloured paths](coloured-paths.md) remove the additional cut assumption from the conclusion of §6 by a different argument. The same applies to the packing in §7. The calculation of (11) below still uses the stated cut. [Label blocks](label-blocks.md) gives further necessary conditions inside the original label set.

[JOINT CONSEQUENCE, provisional hand proof] The ingredients are p1157 [residual masks §§1–5](../residual-masks.md), [fresh flip §2](../fresh-flip.md) and the shared-symbol test of [square synchronization §3](../square-synchronization.md), together with [one branch (6)](one-branch.md) and the second conditional sampling argument of [Gram window §4](gram-window.md). Here the reversal hypothesis is global. We use the cut of the **full** row-symbol shadow on the common holes of two middle edges.

## 1. Statement

In the half regime with $N=o(n^3)$ use the notation of [Gram window §1](gram-window.md). Assume the row defect graph satisfies its first condition at some $r\ge1$. Thus for every fixed $\eta>0$ the number of ordered pairs $x\ne x'$ with $e(x,x')\ge\eta n$ is $O_\eta(nr)$ after discarding $o(n)$ rows. No Gram graph condition is imposed. Then
$$
     \boxed{\quad K_3^Y=o(1)\quad\Longrightarrow\quad
             B_g(A r)\longrightarrow1
             \quad\text{for every }A=A_n\longrightarrow\infty .
             \quad}                                               \tag{1}
$$
In particular this holds with $r=R=1+N/n^2$. Equivalently for every fixed energy loss $\epsilon>0$ the input sign in this orientation would be approximable to squared normalized Frobenius error at most $\epsilon$ in rank $O_\epsilon(R)$ on the contrary sequence. The dependence of the constant on the sequence is allowed. No fixed multiple giving vanishing tail is asserted. For a general dense square of labels the weaker [Gram window (1)](gram-window.md) remains available.

Suppose (1) fails. On a subsequence choose a separated leading projection $D$ of $g$ of rank $k$ with
$$
 k/r\to\infty,\qquad k\lambda_{k+1}^2\to0,\qquad
       U=g-D,\qquad \|U\|_2^2\to e_0>0,\quad\lambda_i=\sigma_i(g/n).
$$
Indeed $B_g(A r)\le1-\epsilon$ on a subsequence, so use the dyadic budget $\sum_{j=2^d}j\lambda_{j+1}^2\le2$ between $\sqrt A r$ and $A r$, and pass to a limit. Use probability norms. Every row and column of $U,D$ has norm at most one by orthogonal projection. We write $u_c=U(\cdot,c)$.

## 2. Two possible residual products

Use (4) of Gram window with $S=Y$, namely $(a,s,t),(i,b,t),(i,s,c)$ with all three outer pairs missing. Its multiplicity $m$ satisfies $m/r\to\infty$ in occurrence measure by [residual masks (3)](../residual-masks.md). Indeed on $m\le C r$ use a multiplier tending to infinity so slowly that the resulting rank is at most $k$. The tail there is bounded below. As in Gram window §3, the first active test and [Gram window (3)](gram-window.md) now give
$$
                   g(p,c)=g(a,P_b p)\quad (p\in A_b)              \tag{2}
$$
apart from $o(n^4)$ errors. The same relation for $U$ holds in mean square. At fixed $b,s$, $a$ and $c$ each vary injectively on the list and $p\mapsto P_b p$ is injective. On the rectangle with axes the list and $p\in A_b$, the difference for $D$ has rank at most $2k$ and bounded normalized Frobenius norm. Each $U$ term has probability operator norm at most $\lambda_{k+1}$ after zero padding. Testing the full difference against the projection difference shows its squared norm is negligible in mean. Subtract to obtain the residual relation.

Use uniform eligible holes $a,b$ with at least $n/8$ choices and two independent uniform draws $c,c'$ there. As in Gram window §4 we obtain
$$
 \mathbb E\|1_{A_b}(u_c-u_{c'})\|_2^2=o(1),\qquad
 \mathbb E\|1_{A_b}(g_c-g_{c'})\|_2^2=o(1).                       \tag{3}
$$
In this law, and already for a single draw,
$$
  \|u_c\|_2^2=e_0+o_{L^1}(1),\quad
  \|1_{A_b}u_c\|_2^2=e_0/2+o_{L^1}(1),\quad
  \mathbb E_{p\in X}1_{p\notin A_b}\,u_c(p)g(p,c)
                                      =e_0/2+o_{L^1}(1).         \tag{4}
$$
The first follows from [one product §2](one-product.md) by column energy spread and orthogonality. For the last use the cut of $F$ at each $c$ against $u_c g_c$ of norm at most one, since the total pairing is $\|u_c\|_2^2$. For the middle estimate replace the square by $u_c g_c$ at a cost tending to zero in absolute mean over $b,c$. At fixed $b$ insert any column signs and pair the masked rank-$k$ matrix $D$ against $U$ at cost at most $\sqrt k\lambda_{k+1}$. Each $(b,c)$ has mass $O(1/n^2)$, as required for these uses of averaging.

Write $J_U(c,c')=\langle u_c,u_{c'}\rangle$. For fixed $\eta>0$ the set $J_U\ge\eta$ has size at most $n^2/(k\eta^2)=o(n^2/r)$ by the residual fourth moment. On this set the **full** columns coincide in mean square in the resampling law,
$$
           \mathbb E 1_{\{J_U\ge\eta\}}\|g_c-g_{c'}\|_2^2=o(1).   \tag{5}
$$
Apply the proof of [Gram window (7)](gram-window.md) to this small set, using the second half of (3) and the row defect bound. The proof only needs the size of the selected set. Orthogonal projection gives the same estimate for $u_c-u_{c'}$.

On $J_U<\eta$ use the other sign. In fact
$$
  \|u_c-f_b u_{c'}\|_2^2
   = \|u_c\|_2^2+\|u_{c'}\|_2^2+2J_U
          -4\langle 1_{A_b}u_c,u_{c'}\rangle=2J_U+o_{L^1}(1)
$$
by (3)–(4). Sending $\eta$ to zero gives
$$
       \mathbb E\min_{\sigma\in\{0,1\}}
                      \|u_c-f_b^\sigma u_{c'}\|_2^2=o(1).         \tag{6}
$$
This has not proved the two alternatives for the full columns. In particular signs on zeros of $U$ must not be inferred.

## 3. Comparing sign choices over common holes

At $b$ use the notation of [one branch §3](one-branch.md). Let $I_b(t)$ be the set of valid holes $a$ with internal symbol $t\in B_b$ and write $c_a(t)$ for the output. For fixed $b,t$ the condition is $a\notin A_b$, $G(a,t)=1$ up to $o(n^3)$ errors over all $b,t,a$. Write $I_b(t,t')=I_b(t)\cap I_b(t')$. All estimates below count in the full denominator with indicators of these domains. The eligible resampling law is comparable to the uniform counts of valid $b,a,t,t'$ on eligible holes. Ineligible holes contribute negligible mass by [synchronization §1](synchronization.md).

At each eligible hole choose a representative $w_{ba}=u_{c_a(t_0)}$ and signs $\epsilon_a(t)$ so that in mean over valid $b,a,t$,
$$
       \mathbb E_{p\in X}1_{\{p\notin A_b\}}
                 |u_{c_a(t)}(p)-\epsilon_a(t)w_{ba}(p)|^2
                            =o_{L^1}(1).                         \tag{7}
$$
Include the absolute error of the last test in (4) for the representative in the minimization, so its mean is also negligible. This is possible by averaging over $t_0$ in (6). Suppress $b$ in the sign. Use arbitrary signs and zero representatives on ineligible holes. Let $v_a(p)$ be the clipping of $w_{ba}(p)$ to $[-1,1]$ on holes $p$ and zero elsewhere. For all but $o(n^2)$ holes,
$$
                     \mathbb E_p |v_a(p)|\ge\delta>0.             \tag{8}
$$
Indeed (4) gives an absolute first moment of at least $e_0/3$ on holes and the squared norm is at most one. For example, split at $6/e_0$ to obtain $\delta=e_0^2/36$.

For $a,p\in I_b(t)$ the projected skew is
$$
                   u_{c_a(t)}(p)\simeq -u_{c_p(t)}(a)             \tag{9}
$$
in mean square. This follows from [square synchronization (6)](../square-synchronization.md) including its proof. For clarity, first project the scalar swap at fixed labels $s,j$ on the rectangle of common rows $i$ and symbols $t$. As for (2), test against the sum of the two rank-$k$ terms, using the two residual operator norms. The full scalar swap has vanishing mean square error. The tuple $s,j,i,t$ recovers $b,a,p$ and the two outputs when defined, so the projected swap gives (9). Clipping is odd and $1$-Lipschitz. Thus
$$
             \epsilon_a(t)v_a(p)\simeq-\epsilon_p(t)v_p(a)
                                      \quad(a,p\in I_b(t)).       \tag{10}
$$
The use of (7) costs its original full mean, since the fourth coordinate is just its test row.

For almost all $b,t,t',a$ with $t,t'\in B_b$ and $a$ a hole, and likewise for the single input $t$,
$$
           \mathbb E_{p}1_{I_b(t,t')}(p)|v_a(p)|\ge\delta/8.      \tag{11}
$$
For each $b,a$ replace membership on holes by $G(p,t)G(p,t')$ and apply the cut of $G$ successively to the bounded weight, taking absolute means over the two free symbols. The replacement errors are negligible after summing, since the missing-triangle exceptions have at most $n^2$ choices of the other symbol and $a$. Restrict $t,t'$ to $B_b$ after the cut estimates. The limiting weights before discarding exceptions are at least $\delta/4$ and $\delta/2$, respectively. This is the step that uses the whole label set.

## 4. A fixed number of classes suffices

For $t,t'\in B_b$ let
$$
      D_{tt'}=\{a\in I_b(t,t'):\epsilon_a(t)\ne\epsilon_a(t')\},
      \qquad d_{tt'}=|D_{tt'}|/n.
$$
We claim
$$
               \mathbb E_{b,t,t'}1_{\{d_{tt'}\le\delta/16\}}
                                      d_{tt'}=o(1),              \tag{12}
$$
using zero outside the domain. For $a\in D_{tt'}$ and $p\in I_b(t,t')\setminus D_{tt'}$, subtract (10) at $t,t'$. The two right sides agree, so the sum of absolute errors pays for $2|v_a(p)|$. The total error in the five indices is negligible, by summing over the other symbol. If $d_{tt'}\le\delta/16$, (11) gives mass at least $\delta/16$ for this set of $p$ at each good $a\in D_{tt'}$. This proves (12).

It remains to show that such pairs $t,t'$ are frequent. Set
$$
     L_b(a,p)=-\operatorname{sgn}(v_a(p))v_p(a),\qquad
              z_t(p)=1_{I_b(t)}(p)\epsilon_p(t)
$$
with $\operatorname{sgn}(0)=0$ and zero entries off the hole sets. Use probability operators. By (10), in absolute mean on $a\in I_b(t)$,
$$
        (L_b z_t)(a)\simeq
             \epsilon_a(t)\mathbb E_{p}1_{I_b(t)}(p)|v_a(p)|.
$$
By (11) all but $o(n^3)$ valid entries have the indicated sign with magnitude at least $\delta/16$. Since $L_b$ has Hilbert–Schmidt norm at most one, its image of the unit ball has a cover by a fixed number of balls of radius $\nu>0$ for every fixed $\nu$. Indeed truncate after $\lceil4/\nu^2\rceil$ singular directions and use a $\nu/2$-net on the unit ball of that subspace. This number is independent of $b,n$.

Partition the $t\in B_b$ by such a cover of $L_b z_t$. For the same class,
$$
                d_{tt'}\le 4\nu^2/(\delta/8)^2 + e_t+e_{t'},
$$
where $e_t$ counts the failed sign or magnitude tests at this $b,t$ in units of $n$. Choose $\nu$ small compared with $\delta^{3/2}$ and remove the $o(n^2)$ indices with $e_t>\delta/128$. Then $d_{tt'}\le\delta/16$ throughout every remaining class. These same-class pairs have positive total mass in the $n^3$ denominator by Cauchy and degree concentration at $b$. By (12) the mismatch fraction tends to zero there.

## 5. Returning to the original signs

On the same-class pairs and their common holes except for negligible mass the signs in (7) now coincide. On the other half of the rows use the first estimate in (3). Thus $u_{c_a(t)}$ and $u_{c_a(t')}$ agree in mean square on all rows, with full denominators. Their norms squared are $e_0+o_{L^1}(1)$ by (4). It follows that $J_U(c_a(t),c_a(t'))\ge e_0/2$ outside negligible mass there. Apply (5) at this fixed threshold to recover equality in mean square of the **original** columns. All uses of resampling estimates are justified by the same uniform domination on eligible holes, without normalizing at individual pairs.

Consequently on a positive mass of triples $b,t,t'$ the common-hole mean Hamming distance in [one branch (6)](one-branch.md) tends to zero in measure. This contradicts that result. The contradiction proves (1).

In particular, at subcubic count a positive spectral tail along every fixed multiple of the relevant defect scale suffices to rule out global vanishing, provided the tail condition holds also along the subsequence being tested. This is a sufficient criterion. It does not show vanishing would be possible for a sign concentrated at that scale.


## 6. Dense label sets with a uniform restricted shadow

An extension of (1) holds for a moving set $S\subset Y$ of density $\rho\ge\rho_0>0$ satisfying
$$
     \|G_S-\rho/2\|_\square=o(1),\qquad
                G_S(p,t)=1_{\{M_t p\text{ exists in } S\}}.       \tag{13}
$$
Under (13) use $K(S)=o(1)$ in place of $K_3^Y=o(1)$. Here is a direct proof of the required final obstruction, also shortening the use of [one branch §3](one-branch.md) for this particular application.

Restrict $b,s$ to $S$ in the triangle list and use eligibility threshold $\rho n/8$. The single and paired upper loads are unchanged up to constants. The degrees at holes on either side are $\rho n/4+o_{L^1}(n)$ as in [square synchronization §2](../square-synchronization.md). Both scalar tests use only pairs in $S^2$. Thus §§1–3 apply through (10). For (11) use $G_S(p,t)$ instead of $G(p,t)$, so the double average is now at least $\delta\rho_0^2/4$ before exceptional losses. Replace $\delta$ in (11) and the subsequent bounds by $\delta\rho_0^2$. The conclusion of §4 is that pairs from the same class at $b$ have negligible total mismatches in the $n^3$ denominator. By §5 the **full** column distances on their common holes also have negligible total in the $n^4$ denominator.

At all but $o(n)$ labels $b\in S$, choose a largest retained class $\mathcal T_b\subset B_b$ of symbols from §4, with size at least $\nu n$ for some fixed $\nu>0$. There is such a class by typical degree, the bound on the number of classes and the $o(n^2)$ deletions. Write $J$ for these labels and mark the real cells at $b\in J,t\in \mathcal T_b$. At holes $a,b$ the number of valid $t\in \mathcal T_b$ with internal label in $S$ is $\rho |\mathcal T_b|/2+o(n)$ in absolute mean by (13). At the holes $b,c$ the number has the same estimate, using the cut of $G_S$ on $\mathcal T_b$ mapped through the inverse real matching $t\mapsto P_b^{-1}t$. Indeed $G_S(P_b^{-1}t,c)=1$ gives the unique internal label, and the other incidences follow by the ordinary flips as in [synchronization §1](synchronization.md). At two holes $a,b$ and $p,b$ the number of common $t$ is $\rho^2|\mathcal T_b|/4+o(n)$ in absolute mean by two successive cuts.

Thus the argument of [one branch §4](one-branch.md) works with the weights $2/(\rho |\mathcal T_b|)$ per selected occurrence. More explicitly take the majority sign vector at each row hole, which agrees in mean with the actual retained columns by pair distance and the typical lower count. The displayed weights have both sums one up to vanishing absolute mean error. Delete pairs far from the majority at a slowly vanishing tolerance, trim excess over one, use matching integrality and complete arbitrarily at leftover holes. This gives extensions of the actual matchings. Their signed transport at two real rows is the ordinary flip, at one hole it follows from (2) and the typical count, and at two holes use the ordinary full-sign version of (9) at the common $t$ with the last common-count estimate. Triangle transport then holds whenever the middle cell is marked and the internal label is in $J\subset S$, since the actual retained column agrees with the selected one in mean. These are precisely the impossible properties of [one branch §§1–2](one-branch.md) with its scalar swap (3) restricted to $J^2$. In that proof the marked two paths have **all seven** labels in $J$, so the two direct swaps need no others. This proves the extension.

For general $S$ there is no justification here for replacing $G_S$ by a constant in (11) or in the three counts for the selected class. The full shadow cut gives these estimates at $S=Y$.

## 7. A degree scale for actual four-edge witnesses

The following is a combinatorial consequence of (1). Assume $K_3^Y=o(1)$ and fix $0<\epsilon<1$. Put
$$
            d=d_n=\min\{j:B_g(j)\ge1-\epsilon\}.
$$
Then $d\to\infty$ by the cut of $g$, and $d=O_\epsilon(R)=o(n)$ by (1). On **each** of the two axes $X,Z$ there is a graph on $\Omega_\epsilon(n)$ vertices, of minimum degree $\Omega_\epsilon(d)$ and maximum degree at most $d$, all of whose pairs support $\Omega_\epsilon(n)$ actual double-positive angles at a common vertex of the opposite axis. We may choose $\Omega_\epsilon(n/d)$ witnesses **at every pair simultaneously** with all selected four-cell sets pairwise disjoint as sets of cells. Their vertex sets may intersect. Constants may depend on the sequence.

Here are the quantifiers for the graph on $X$. There exist fixed $\eta,\kappa>0$ such that at all large orders every deletion of at most $\kappa n$ rows leaves at least $\kappa nd$ unordered pairs with $e(x,x')\ge\eta n$. Otherwise take a subsequence with deletions of at most $n/j$ rows and fewer than $nd/j$ such pairs at threshold $1/j$ for $j\to\infty$. At $r=\max(1,d/j)$ the graph assumption of §1 then holds at every fixed threshold, yet $r=o(d)$. Choose $A\to\infty$ slowly with $\lceil A r\rceil<d$, contradicting (1). Take a maximal subgraph of this threshold graph of maximum degree at most $d$. It has at least $\kappa nd/2$ edges, since otherwise deleting its saturated vertices costs at most $\kappa n$ and all remaining edges were selected. Repeatedly remove vertices of degree below $\kappa d/4$. At least $\kappa nd/4$ edges survive, so at least $\kappa n/2$ vertices survive.

For a pair $x,x'$ and a successful test $u$, put $b=M_u x$ and $s=M_u x'$. The four cells occupy the two rows and two labels in all four combinations, with the two original cells having symbol $u$. They span at most seven vertices. Within a fixed pair each cell belongs to at most two tests, since its label and either of the two rows determine the common symbol. Process pairs in any order, choosing $\lfloor\eta n/(32d)\rfloor$ tests greedily on each. At any step each of the two rows has used at most $2d\lfloor\eta n/(32d)\rfloor$ cells, including choices already made for this pair. Thus at most $\eta n/4$ tests have any cell conflict. There are enough choices. Transposition gives a graph on the other axis, with exactly the same spectral scale.

Even the two packings can be made disjoint from one another. Decrease $\eta,\kappa$ to common constants for both graphs and take only $\lfloor\kappa\eta n/(256d)\rfloor$ tests per pair on $X$. This uses at most $\kappa\eta n^2/128$ cells since there are at most $nd/2$ pairs. A cell belongs to at most $2d$ tests across the graph on $Z$. Thus fewer than $\kappa nd/16$ pairs there lose more than $\eta n/2$ options each. Delete these pairs and prune again at minimum degree $\kappa d/16$. At least $\kappa nd/8$ edges remain. The same greedy construction with $\eta/2$ works on this last graph avoiding all previously used cells.

The unstructured conclusion of $\Omega(n^2)$ disjoint witnesses alone follows already by deleting a maximal packing of size $o(n^2)$ and applying [fresh flip (1)](../fresh-flip.md) to the remaining half-density host. The extra content above is control of the **pair degrees and per-pair loads** at the spectral scale. The proof also works under (13) with $K(S)=o(1)$ by §6. Neither the number nor the distribution of these witnesses contradicts $N=o(n^3)$.

## 8. Finite checks

[DATA] [Integer tests](check_residual_profiles.py), seeds 1157303 and 1157318, verified the Hamming formula and sampling loads of [Gram window](gram-window.md) on 192 partial Latin boards. They included 1,503 common probes, 1,728 product identities, 214 conditional atom checks, 34,641 actual four-cell tests and 1,152 graph degree caps across the two orientations. Another 48 Walsh models tested the residual Gram trace and 16,320 residual identities, allowing repeated columns and zero residuals. On 96 synthetic clipped arrays with and without skew errors, the same script checked 21,678 action bounds, 190,936 mismatch charges and 65,280 bounds on the number of differing coordinates at a prescribed output margin. These checks do not certify the limiting arguments, the projection transfer, or the cited lemmas.
