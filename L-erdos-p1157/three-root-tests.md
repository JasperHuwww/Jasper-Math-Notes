# Three negative tests at the same actual entry

[PROOF, provisional hand proof] The event throughout is all six crosses on **two independent cells**. A zero count of seven-point witnesses is a different hypothesis. Section 5 compares the two events at their respective scales.

## 1. The square at a root

Use [opposite profiles](opposite-profiles.md) with $A$ of density at least $\delta>0$ and all three shadows $F,G,H$ from $A$. At an actual cell $r=(a,b,z)$ define
$$
 I_r=\{p:F(p,b)G(p,z)=1\}, \qquad
                  t_p=L(p,b),\quad s_p=M_zp .
$$
Here $L$ is the entry on $XY$ and $M_z$ sends rows to columns. On $I_r\times I_r$ use the three matrices
$$
       U(p,x)=F(p,s_x),\qquad V(p,x)=G(x,t_p),\qquad
       W(p,x)=H(s_x,t_p).                                       \tag{1}
$$
In norms, integrals and singular values pad by zero to the full $n$ by $n$ board, with normalized measures. In particular write $\langle B,C\rangle$ for the entrywise product mean, $BC$ for the pointwise product. A subscript $r$ on these matrices is usually suppressed.

The two roles $e=(p,b,t_p)$ and $f=(x,s_x,z)$ have the three other crosses $F(x,b),G(p,z),H(b,z)$ by construction. Thus the exact identity, with no injectivity restriction, is
$$
       T_2(A)=\int\langle U,VW\rangle\,d\mu(r),                  \tag{2}
$$
where $T_2(A)$ is the all-six count divided by $n^4$ and $\mu$ gives mass $1/n^2$ per cell. The six successful tests recover the unique root by the pair $b,z$. Use each choice of missing axis in place of $X$ to obtain three boards at each cell.

Take simultaneous compact predictors $F_0,G_0,H_0$ as in [opposite profiles §3](opposite-profiles.md). Use $U_0,V_0,W_0$ in (1) with just the indicated values replaced by their predictors, on the **same** domain and the same matchings. A function $d_n$ on actual cells is positive in probability below if
$$
          \lim_{\epsilon\downarrow0}\limsup_n
                          \mu\{r:d_n(r)\le\epsilon\}=0 .
$$
This allows no fixed positive lower bound at an exceptional sequence of individual roots.

## 2. A one-cross predictor in a five-cross count

Fix a dense subtable $A'$ of $A$ as the source for both roles and for all five required hits. On the sixth cross require that the corresponding predictor of the original table be at least a constant $\tau>0$. There are $\Omega(n^4)$ ordered pairs passing the tests. The threshold and the lower bound may depend on the density floor of $A'$ and the predictor sequence. The choice of $A'$ may depend on all the predictor values.

Here are details. Permute the axes and roles so the test is $F_0(p,s)$, with the opposite $F'(x,b)$ required in $A'$. Use the common-symbol stars of [six at density §2](six-at-density.md) with $h=2$, inner table $A'$ and projection $F$. This gives $\Omega(n^3)$ stars with both crossed predictors at least $2\tau$. For clarity on the extra actual direction, weight these stars before any thresholding by
$$
                        \phi(F_0(p,s))F'(x,b),
$$
where $0\le\phi\le1$ vanishes below $\tau$ and equals one above $2\tau$, with linear interpolation. In this formula the second factor has its **own** predictor $P'$ of the shadow of $A'$, not necessarily $F_0$. To ensure both thresholds are present on many stars we give the joint selection argument below.

Pass to a further subsequence with compact $P'$ in cut approximation. If $|A'|\ge d n^2$, put $t=d/32$. The mass of $A'$ on either $F_0<2t$ or $P'<2t$ is at most $6t+o(1)$ in total, by testing each cut residual against a continuous majorant as in [two probes (2)](two-probes.md). For both predictors, take a common bounded row partition with profiles at $L^1$ distance at most $\xi$ on all but $dn/8$ rows. Such profiles follow from bounded step approximation, using Markov and refinement. Call a cell good if its row is retained, both predictors are at least $2t$, and both profiles are at least $3t/2$ at its column. The additional profile loss on retained rows is at most $4\xi n^2/t$. For $\xi$ sufficiently small some class of $r\gg n$ retained rows has at least $\kappa rn$ good cells of $A'$ with $\kappa=d/4$. The partition is fixed before $n$ grows.

The count of common-symbol ordered stars on good arms in the class is at least $\kappa^2 r^2 n$. A cross below $t$ in either prescribed predictor costs at most $(2\xi/t)r^2 n$ stars for that direction. Choose the tested row, the bad column and the other row, determining the symbol and the remaining column. Take $4\xi/t<\kappa^2/2$. This works at $2\tau=t$. Thus the weighted count with $P'$ in place of $F'$ is $\Omega(n^3)$. Replacing $P'$ by $F'$ costs $o(n^3)$. Approximate $\phi(F_0)$ to fixed $L^1$ precision by bounded steps. Each position of the argument has at most $n$ lifts to a star. On a step rectangle, at each common symbol the two restrictions and arm memberships are separate on $x,b$ via the matching, giving the cut estimate. Send the precision to zero after $n$ grows. Consequently $\Omega(n^3)$ stars have the actual reverse and the projected forward threshold. The four-face lift of [five crosses §1](five-crosses.md) now gives the claim, since the four other hits are automatic on these stars. This proof works along every subsequence by further extraction. In particular a contrary sequence with vanishing counts for every fixed threshold cannot exist.

## 3. Necessary correlations and support on the same board

Each of the three quantities
$$
           \langle U_0,VW\rangle,\qquad
           \langle V_0,UW\rangle,\qquad
           \langle W_0,UV\rangle                                  \tag{3}
$$
is positive in probability below. Otherwise choose the set of failing roots as the subtable $A'$ of §2 on a subsequence with a fixed positive mass at thresholds tending to zero. The relevant five hits include $H(b,z)$, which puts the root of every pair found by §2 inside $A'$. Integrating that term of (3) over these roots gives a contradiction. This selection uses an actual root at a prescribed **cross**, even when neither initial role has been restricted in (3).

If $T_2(A)=o(1)$ then at the same roots all three quantities
$$
        \langle U_0-U,VW\rangle,\qquad
        \langle V_0-V,UW\rangle,\qquad
        \langle W_0-W,UV\rangle                                   \tag{4}
$$
are positive in probability below by (2). The same holds for all three choices of board simultaneously. For example, for every fixed loss, outside that loss of actual cells each board has
$$
          \sum_i\min\{\lambda_i(U_0-U)^2,\lambda_i(VW)^2\}
                       \ge c>0                                  \tag{5}
$$
and its two permutations, by the finite trace estimate of [opposite profiles §1](opposite-profiles.md) and Cauchy. Every fixed number of initial indices costs $o(1)$ uniformly, since the residuals are partial permutations of restrictions of the original cut residuals. The conclusion persists on the three boards at the **same** root. It does not assert that the ranks witnessing the nine conclusions coincide.

More generally if $T_h(A)=o(1)$ for some fixed $h\ge2$ then after passing to a subsequence a dense subtable $D$ has $o(n^4)$ all-six pairs even with the crossings completed in $A$. To see this take a smallest $j\ge2$ with $T_j$ tending to zero on a further subsequence. If $j>2$, fix the first $j-2$ roles, requiring their mutual successes, and let $D$ consist of common neighbours. The mean of their indicator times the mass of $D$ is $T_{j-1}$, bounded below. The same average with the all-six pair mass inside $D$ is $T_j$. Markov gives the assertion. Thus one may at least apply (4)–(5) on the boards of $D$ with its own shadows. The qualification on the subtable matters for this signed version.

## 4. A hereditary form of the third test

At each root use any $J_r\subseteq I_r\setminus\{a\}$. Fix $\tau>0$ and suppose $W_0(p,p)\ge\tau$ at every selected position. If $\sum_r |J_r|\ge\epsilon n^3$ then
$$
       \int\langle W_0,UV\,1_{J_r\times J_r}\rangle\,d\mu(r)
                                  \ge c(\epsilon)\tau .           \tag{6}
$$
Consider the list of flags $(r,p)$ on that diagonal. The three cells of a flag are $r,(p,b,t_p),(p,s_p,z)$. Now use the four free variables $(b,t,s,z)$ with diagonal equation $T_b t=N_zs$. Require membership in the flag list on each of its four triple projections. Each three determine the fourth on the diagonal, so the partite removal input of [five crosses §5](five-crosses.md) gives at least $c(\epsilon)n^4$ assignments. Write $p=T_b t,\ x=N_zs$. The two projections containing $b,z$ give $p,x\in J_r$ at the same actual root. The other two give $F(p,s)G(x,t)=1$. Either projection containing $t,s$ gives $H_0(s,t)\ge\tau$. This proves (6).

In particular for $T_2=o(1)$ and each fixed $\epsilon,\tau>0$, outside a prescribed positive fraction of roots, every $J_r$ of size at least $\epsilon n$ on the indicated diagonal satisfies
$$
       \langle W_0-W,UV\,1_{J_r\times J_r}\rangle\ge c'
                                                                    \tag{7}
$$
in the following precise sense. For any fixed root loss $\beta n^2$ the constant $c'=c'(\epsilon,\tau,\beta)>0$ works outside that loss for large $n$. Equivalently a tolerance tending to zero can be used outside $o(n^2)$ roots. Indeed otherwise take one bad subset at each of at least $\beta n^2$ roots and use (6) at $\beta\epsilon$ and (2). The bound on (5) for $W_0-W$ and $UV$ holds even with both matrices compressed to $J_r\times J_r$, with the same $n$ normalization. This permits subsets selected after inspecting the entire board.

The diagonal with a price floor is nonvacuous. Outside any fixed loss of roots it has at least $\eta n$ points at a common threshold $\tau>0$, for suitable $\eta,\tau$. Otherwise a positive mass of roots on a subsequence have $o(n)$ qualifying points at thresholds tending to zero. Use the common-symbol star step of §2 on this subtable with $X$ the common symbol, $H'(b,z)$ the actual reverse and $H_0(s,t)$ the predictor. These stars are flags, up to $O(n^2)$ coincidences. This gives a contradiction. All three choices of board can again be handled simultaneously by a finite union bound.

## 5. The actual seven-point count

Let $P$ count unordered Pasches, and $D$ unordered four-sets using exactly seven points. Sum over the three choices of missing axis and over actual roots. Then
$$
          \sum_{\rm axes}\sum_{r}\sum_{p\in I_r,\ p\ne a}W(p,p)
                                  =12P+2D .                       \tag{8}
$$
Indeed the two entries through $p$ have their opposite crosses at $(b,z)$ and $(s_p,t_p)$. The ordered pair determines the root and conversely. Every four-set on at most seven points in a tripartite partial Latin table has maximum degree two and has at least five intersecting pairs, as in [tree obstruction §4](tree-obstruction.md). On seven points there is a unique pair of entries that meet each other and both other entries. It has two orders. On six points every pair qualifies, in both orders. These are all the possibilities by linearity.

Equations (2) and (8) use exactly the same boards, but in (8) both $U,V$ are already one and the test is on the **diagonal**. A positive constant in (2) need not give a cubic bound in (8), as the examples in §6 below show. A hypothetical free sequence has all these diagonals zero off the roots. We have not proved that such a sequence has $T_2=o(1)$.

## 6. A separation of the two counting scales

For example take any sequence of the [three stars](three-stars.md) examples with density tending to half and subcubic count in (8). Under the half-regime input of [cross patterns §1](ramsey/cross-patterns.md), every fixed number of independent roles has all crosses with positive lower density. In particular (2) stays bounded below. Neither implication in §§2–4 assumes subcubic (8).
