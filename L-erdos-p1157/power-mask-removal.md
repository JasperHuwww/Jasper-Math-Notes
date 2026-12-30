# Removing an activation in signed column comparisons

**Later estimate.** [Relative activation](relative-activation.md) raises the multiplicity exponent to $6\cdot10^{-20}$ and gives the reversal range $N=O(n^{2+2^{-64}})$.

[PROOF, provisional hand proof] The one-test exponent in [uniform tip power](uniform-tip-power.md) also works without a triangle or a matching between the two tested signs. This extends the sign conclusion of [local completion](ramsey/local-completion.md) to a fixed power above the quadratic count. The sign conclusion suffices for both substitutions in that proof.

## 1. Statement

Use the half regime, notation and assumptions of [uniform tip power §1](uniform-tip-power.md). In particular $N=o(n^3)$, $R=1+N/n^2$, $v=n/R$. Use
$$
                     \gamma=2^{-105}.
$$
Let $\omega$ be a subprobability law on $(s,a,c,\xi)\in Y\times Z\times Z\times\{\pm1\}$. Assume the $(s,a)$ and $(s,c)$ laws are uniformly integrable relative to uniform measure. In other words, sets of size $o(n^2)$ have vanishing mass in both marginals. Put $q(a,c)=n^2\omega(a,c)$ for the density of the pair marginal. Let $A\subseteq X$ have size at least $(1/2-o(1))n$ and use a fresh uniform $p\in X$. Write
$$
    W(p)=\xi g(p,a)g(p,c),\qquad
    \int 1_A(p) F(p,s)1_{W(p)=-1}\,d\omega\,dp=o(1).             \tag{1}
$$
Then for every fixed $C_0<\infty$,
$$
                  \omega\{q(a,c)\le C_0 v^\gamma\}=o(1).          \tag{2}
$$
If in addition $R=O(v^\gamma)$, then
$$
                  \int 1_A(p)1_{W(p)=-1}\,d\omega\,dp=o(1).      \tag{3}
$$
The width requirement on $A$ is used in the proof of (2). In (3) we remove the activation $F$, retaining $A$. For more general restrictions one would need a separate argument. All statements apply with the three parts permuted.

## 2. Separation for weighted entries

If a positive mass in (2) survives, pass to that sublaw. Truncate both two-variable marginal densities at a large fixed $C$ by discarding positions with either original marginal density above $C$. Restrict further to a single value of $\xi$ and a subsequence so that the retained mass is still bounded below by $\delta>0$. Denote the retained law by $\mu$. It need not be normalized. We claim that except on $o(1)$ mass of $\mu$,
$$
     n^{-1}\#\{p\in A:W(p)\ne f(p,s)\}>\sigma,\qquad \sigma=2^{-44}.
                                                                    \tag{4}
$$
Otherwise keep just the exceptional entries of nonvanishing mass. At each $s$ regard them as a fractional matching on $a,c$ with weights $w=n^2\mu(s,a,c)/C$. Both vertex loads are at most one. Choose each edge independently with probability $w/4$, deleting edges having a conflict at either endpoint within that matching. Each edge survives with probability at least $w/8$ by the union bound. Distinct $s$ use independent coins. Let $L_{ac}$ be the resulting number of columns $s$ placing $c$ in row $a$. Thus
$$
        \mathbb E L_{ac}\le C_0 v^\gamma/(4C),\qquad
        \mathbb E L_{ac}^2\le (1+C_0 v^\gamma/(4C))\mathbb E L_{ac}.
$$
Delete pairs with $L_{ac}>\sqrt v$, losing $o(n^2)$ entries in expectation. Some outcome still gives a positive-density table $C(a,s)=c$ with distinct entries within each column and at most $\sqrt v=o(v)$ repetitions of each symbol within each row. This contradicts [uniform tip power §2](uniform-tip-power.md) on any subset of $A$ of size $(1/2+o(1))n$, with factors $\xi g(p,a)$ and $f(p,s)$. This proves (4). The rounded table is needed only for separation.

## 3. Weighted prediction

Let $\nu=\mu/\|\mu\|_1$. Under $\nu$ and a fresh uniform $p$, (1),(4) give
$$
        \Pr[p\in A,\ F(p,s)=0,\ W(p)=1]\ge\sigma-o(1).           \tag{5}
$$
Take the prior $\pi=(\nu_a+{\rm Unif}(Z))/2$, where $\nu_a$ is the $a$ marginal. Draw $m=\lfloor\log v\rfloor$ independent uniform rows $p_j$. Put
$$
 X_j=g(p_j,a),\quad Y_j=1_A(p_j)\xi g(p_j,c),\quad
 b_j=\frac{X_j-\nu_j}{2\max((1-|\nu_j|)/2,\lambda)},\qquad
 \lambda=2^{-54},
$$
with $\nu_j$ the conditional mean of $X_j$ under $\pi$ given all probe rows and the earlier signs. By [uniform tip power §§3–4](uniform-tip-power.md) with $X,Z$ interchanged, we have $\mathbb E_\nu b_j^2\le2^{14}$ and $b_jX_j\ge0$, with $b_jX_j\ge1$ except on mass at most $128\lambda+o(1)$. Indeed $\nu_a$ has atoms at most $C/(\delta n)$, and the number of histories is at most $v^{\log 2}$.

For the baseline $1_A(p_j)b_jX_j f(p_j,s)$ fix $a$ and the earlier probes and use the cut estimate on $F$. The factor on the row variable is bounded by $1/\lambda$, and after summing over $c$ the density on $(a,s)$ is bounded by $C/\delta$. Hence its mean is $o(1)$. As in [uniform tip power (10)–(11)](uniform-tip-power.md), the two mismatches of $W$ with $f$ contribute with opposite signs. Equations (1) and (5) imply $\mathbb E_\nu b_j Y_j\ge\sigma$ for all large orders. Thus
$$
  \exp(2^{-104}m)
        \le \mathbb E_{\nu,\mathbf p}\prod_{j=1}^m(1+2^{-59}b_jY_j)
        \le 2 C_0 v^\gamma/\delta .                               \tag{6}
$$
For the upper bound integrate out $s$ and dominate the $(a,c)$ density by $C_0v^\gamma/\delta$. At fixed $c,\mathbf p$ the product integrates to one under $a\sim\pi$ by successive conditional centering. This is why the scalar was fixed before applying the product. Since $2^{-104}>\gamma$, (6) is impossible.

For (3) suppose the disagreement mass stays positive. Truncate as before and fix $\xi$, retaining positive disagreement mass. By (2) applied to this sublaw, discard negligible mass so that $n^2\mu(a,c)/v^\gamma$ tends uniformly to infinity by slow diagonalization. Conditional on $a,c$ the atoms of $s$ are then $o(1/R)$, and the normalized marginal on $s$ has maximum atom $O(1/n)$. Apply [fresh flip (5)](fresh-flip.md) to the row set $\{p\in A:W(p)=-1\}$ at fixed $a,c$. This contradicts (1).

Both (2) and (3) allow a further parameter $d$ with $A=A_d$ and with the two marginal density assumptions imposed on $(d,s,a)$ and $(d,s,c)$ against product measure. For (2) use the pair density in the fibre, relative to the reference law on $d$ times uniform $(a,c)$. Truncate the two densities first. After dividing by their fixed cap, each fibre is a subprobability and any contrary positive mass permits selection of a fibre with positive mass and vanishing active error. For (3) make the same selection using positive disagreement mass.

## 4. Representative maps on a graph

Assume $R=O(v^\gamma)$ and let $D$ be a symmetric graph on labels with nonisolated set $B$, minimum nonzero degree at least $\delta n$ and
$$
          \mathbb E_{b,s}1_D(b,s)K_3(b,s)=o(1).
$$
Use [local completion §§2–5](ramsey/local-completion.md) with its notation. We obtain all of (5)–(11) there. We give the changes, in particular the choice of representatives, for which a linear lower bound on $m$ is unavailable.

On the list of triangles $(a,s,t),(r,b,t),(r,s,c)$ with $(b,s)\in D$ and all three outer pairs missing, [uniform tip power §6](uniform-tip-power.md) gives
$$
                         g(p,c)\simeq g(a,P_b p)
                         \quad(p\in A_b).                          \tag{7}
$$
In applying fresh flip there one may take $R=O(v^\gamma)$ by deleting all tips with $m\le C_0 v^\gamma$ for a slowly increasing $C_0$. The proof of (2) of that note permits every fixed $C_0$ by its strict exponent gap in (11).

At each nonempty hole $(a,b)$ draw a uniform list occurrence there and retain its $c$. The law obtained from uniform $(a,b)$ restricted to these holes is uniformly integrable relative to full occurrence counting in units of $n^3$, by the coverage in [local completion (3)](ramsey/local-completion.md). Its $(b,c)$ law is therefore uniformly integrable by the key $(b,c,s)$. The analogous statements hold from the other side. Draw twice at the same hole. By (7), the resulting $c,c'$ have the same column signs on $A_b$ in mean. Equation (3) above with test strip $X$ and scalar $+1$ gives
$$
               \mathbb E d_Z(c,c')=o(1),\qquad
                  d_Z(c,c')=\Pr_p[g(p,c)\ne g(p,c')].             \tag{8}
$$
The dual conclusion holds at $(b,c)$ for the row distance $d_X$.

### Rounding with controlled image loads

At fixed $b$, let $P(a,c)$ be the conditional probabilities of the first draw, indexed by nonempty row holes and all symbol holes. Set $l_c=\sum_a P(a,c)$. There is a random map $\Phi_b$ with these one-row probabilities such that each image load lies between $\lfloor l_c\rfloor$ and $\lceil l_c\rceil$. For a direct proof, work on the bipartite graph of fractional entries. Along an even cycle vary the entries by alternating increments. In a forest, take a path between two leaves, necessarily on the column side because row sums are integers. The two leaf column sums are nonintegral. Vary along this path in either direction until an entry is integral or a leaf sum reaches an integer. In the latter case the unique fractional entry at that leaf becomes integral as well. Choose between the two extremes with probabilities preserving every entry in expectation. Iteration terminates and preserves the bounds on the column sums.

Use independent rounding in the two directions to get $\Phi_b,\Psi_b$. Complete with $P_b,T_b$ on actual cells. Empty holes have negligible full mass by coverage and can be filled from the respective opposite hole sets. In every realization the laws of $(b,\Phi_b a)$ and $(b,\Psi_b c)$ from the full product on $B$ and the input points are uniformly integrable. Indeed, before empty holes the first density is bounded by the original image density plus two, and the same holds on the other side. Here all label integrals keep their full denominator.

In expectation over the rounding, $d_Z(\Phi_b a,c)$ on list occurrences has vanishing mean by (8), and similarly for $d_X(\Psi_b c,a)$. The uniformly integrable triangle draw from row holes also has vanishing expected $d_X(\Psi_b c,a)$ by boundedness and the latter estimate. Since the choices in opposite directions are independent, this is precisely the required composition error over nonempty row holes. Apply the same argument to the symbol holes. Fix a realization with all four errors vanishing by minimizing their sum. Thus
$$
           X_{\Psi_b\Phi_b a}\simeq X_a,\qquad
           Z_{\Phi_b\Psi_b c}\simeq Z_c,                           \tag{9}
$$
where $X_a=g(a,\cdot)$ and $Z_c=g(\cdot,c)$. The rounded maps need not be permutations. In particular we have not assumed that deterministic representative triples have uniformly integrable mass relative to occurrence counting.

## 5. Removing both masks in a swap

The common inner label argument of [local completion §4](ramsey/local-completion.md) now applies unchanged. Its coverage at two holes and the three actual angle comparisons give
$$
                 f(x,b)g(p,\Phi_b x)\simeq-f(p,b)g(x,\Phi_b p).
$$
For $(V_bu)(p)=-f(p,b)u(\Phi_b p)$ and $(W_bv)(z)=-h(b,z)v(\Psi_b z)$ we have
$$
             V_b X_x\simeq f(x,b)Z_{\Phi_b x},\qquad
             W_b Z_z\simeq h(b,z)X_{\Psi_b z}.                    \tag{10}
$$
As in [local completion §5](ramsey/local-completion.md), these identities and (9) give the inverse identities on the sign vectors. Uniform integrability under each substitution persists under any fixed number of compositions, by pulling back sets of negligible mass.

For $(b,d)\in D$ we have
$$
          W_b V_d X_x\simeq-W_d V_b X_x,\qquad
          V_b W_d Z_z\simeq-V_d W_b Z_z.                          \tag{11}
$$
Indeed, the first identity on $A_b\cap A_d$ follows from the actual angle at $x$ and the opposite triangle, just as in local completion §5. At a fresh evaluation coordinate $z$, the two arguments of $g(x,\cdot)$ are $\Phi_d\Psi_b z$ and $\Phi_b\Psi_d z$, with a scalar sign depending only on $b,d,z$. Their marginals with $b,d$ are uniformly integrable. Apply (3) with parameter $d$, activation $F(x,b)$ and strip $A_d$, discarding $o(n)$ labels with atypical strip size by cut. Then apply it with parameter $b$, activation $F(x,d)$ and strip $X$. This gives the first identity in the full law restricted to $D$. Transpose for the second.

This proves (11) also for $N=O(n^{2+2^{-106}})$. A swap is available only on edges of $D$. In particular the proof of [anticommuting paths §4](anticommuting-paths.md) cannot be invoked just from positive density of $D$.

## 6. Checks

[DATA] [Finite checks](code/check_codex_power_mask.py) enumerate 6,166 thinning outcomes with 2,139 survival bounds and 200 second moment bounds. Exact rounding on small weighted lists gives 314 cycle splits, 1,536 leaf-path splits and 2,250 outcomes. All 200 independent composition expectations agree, including 159 nonzero cases. These are checks on the measure calculations. The asymptotic separation, prediction and mask-removal arguments are hand proofs.
