# Conditioning the cubic on the fourth equality mask

[PROOF, provisional hand proof for priority independent audit] Continue [binary cubic](binary-cubic.md), with arbitrary multiplicities and minimum order $b_*\to\infty$. The new ingredient is a reduction of arbitrary mask tests to ones on positions of bounded reciprocal cost. The reduction must precede the Fourier expansion. There is no global bound on the expected overlap of two masks.

## 1. Conditional formula

Uniform independent $u,y,x$ give $s=B(u,y)$ and $v=R_s x=B(x,s)$. Use the three tested cells $(u,y),(x,y),(u,v)$ and the fourth mask $K=M(x,v)$. It has independent bits of parameters $1/b_i$ since $x_i=v_i$ iff $x_i=s_i$. Write $\mu$ for this mask law. Use real tests bounded in absolute value by one, and put
$$
 L_\omega(f,g,h)=\mathbb E f(u,y)g(x,y)h(u,v)\omega(K).
$$
For fixed $y$ let $\Pi_i$ on $g(x,y)$ average $x_i$ over letters other than $y_i$ when $x_i\ne y_i$, and keep $x_i$ when $x_i=y_i$. Use the orthogonal decomposition $g=\sum_S g_S$ into the kernels of $\Pi_i$ on $S$ and the ranges elsewhere. Define
$$
 m_\omega(S)=\mathbb E_{A\sim\mu}\omega(A\setminus S)
     =\mathbb E_\mu[\omega(A)\mid A\cap S=\varnothing],
 \qquad D_\omega g=\sum_S m_\omega(S)g_S .
$$
This is a contraction. Then uniformly
$$
 \boxed{\quad L_\omega(f,g,h)
       =L_1(f,D_\omega g,h)+o(1)
       =\sum_S m_\omega(S)L_1(f,g_S,h_S)+o(1).\quad}               \tag{1}
$$
On $h$ use the same projections at fixed $u$. The unweighted fibre bijection intertwines them exactly, giving the second equality. Equivalently the conditional integrals given $K=A$ have mean absolute error $o(1)$ against
$$
         \sum_{S:S\cap A=\varnothing}
               \frac{L_1(f,g_S,h_S)}{\Pr_\mu(K\cap S=\varnothing)} .
$$
This follows by testing their signs. The denominator is essential. The conditional expression is integrable uniformly in the sense that the sum of the mean absolute values of its terms is at most one by orthogonality and Cauchy.

The error is uniform over bounded tests. Neither an arbitrary pair of unit $L^2$ vectors nor a weight reading the actual letters of equality is covered. See §7. This is a restricted four-cell statement and gives no conclusion with an arbitrary fourth marking.

## 2. A local two-step bound with flags

Fix one order $b\ge1023$ and one equality pattern of $(u,v,v')$. Work with uniform triples of that pattern. Apply $R_s$ simultaneously to the three letters, with uniform nonzero $s$, and reveal
$$
                 F=([s=v],[s=v']).
$$
The probabilities of the flags are constant over the pattern. Given a possible flag $a$, let $T_a$ be the conditional move. Each $T_a$ is self-adjoint Markov. Indeed $R_s$ is involutive, fixes $s$, and hence preserves both flags in the corresponding reverse step. For independent flags $F,F'$ drawn from this law and any centered unit vector $z$,
$$
             \mathbb E\|T_F T_{F'} z\|_2^2\le 1-1/(4b).           \tag{2}
$$

To see this, let $l$ be the number of distinct letters, $a$ the number of distinct letters among $v,v'$. Index the $l$ different values in a fixed order, using $(u,v,v')$ when all are different. Conditional on the differences from the first value, the basepoint is uniform on $b-l+1$ possibilities. Let $P$ denote this conditional expectation. For each distinct value there is an exceptional involution $D_j$ taking $s$ equal to that value. The other moves run through precisely the other possible basepoints. Thus for the zero flag
$$
 T_0=\big((b-l+1)P-I+\sum_{\text{unflagged }j}D_j\big)/(b-a),
 \qquad \|T_0-P\|\le 2/(b-2).                                    \tag{3}
$$
There is at most one unflagged value. The other possible flags isolate their individual $D_j$, with probability $1/b$ each.

Write $d=\|(1-P)z\|$. If $d\ge1/8$, the first application of $T_0$ alone gives squared loss at least $1-(\sqrt{63/64}+2/(b-2))^2>1/100$ and has probability at least $1-2/b$. This includes the all-equal case. Otherwise put $z_0=Pz$. For two distinct values either compressed exceptional move on the difference is uniform over the other $b-1$ differences, giving $\|P D_j z_0\|\le1/(b-1)$. At least one such move is flagged.

For three different letters write them as $(w,w+r,w+t)$. The two flagged moves after compression replace $r$ by $w$ keeping $t$, or $t$ by $w$ keeping $r$. On a slice of the fixed difference the off-diagonal transition has eigenvalues $1,-1/(b-2)$. The two conditional expectations on $r$ and on $t$ sum to an operator of norm at most $1+1/(b-1)$ on centered functions, since the correlation norm between the two centered subspaces is $1/(b-1)$ by sampling without replacement. This also follows by bounding the squared norm of the map adding one vector from each subspace. Hence
$$
       \sum_{j=2,3}\|P D_j z_0\|^2
                      \le 1+1/(b-1)+2/(b-2)^2.
$$
After replacing $P D_j z_0$ by $T_0 D_j z$ the square root of the sum is at most the square root of this bound plus $\sqrt2(1/8+2/(b-2))$, less than $1.19$. Thus the sum of the two squared losses exceeds $1/2$. For two distinct letters use just one flagged move and the corresponding single-vector bound, again losing more than $1/2$. These paths have individual probability $(1-a/b)/b$. All other losses are nonnegative. This proves (2). The order of the two steps matters. A deterministic exceptional move on the outside alone loses no norm.

## 3. Weighted three-copy walk

Let $r$ be any mask test with $|r|\le2$. Cauchy after discarding $f$ gives
$$
 |L_r|^2\le \mathbb E_{u,y}
  \left|\mathbb E_x g(x,y)h(u,R_s x)r(M(x,R_s x))\right|^2
       =\langle g^{[2]},N_r h^{[2]}\rangle.                       \tag{4}
$$
Here $h^{[2]}(u,v,v')=h(u,v)h(u,v')$ and likewise on the other side. The simultaneous walk on $(u,v,v')$ has weight $r(K)r(K')$ with $K=[s=v]$, $K'=[s=v']$ coordinatewise. This follows by the change of variables in [binary cubic (8)](binary-cubic.md), using preservation of the flags. All underlying triples have independent uniform letters before conditioning on patterns.

Fix the word of local equality patterns. Conditional on this word the flag pairs are independent across positions. With $T_F$ now denoting the tensor of the local conditional moves,
$$
                 N_r=\mathbb E_F r(K)r(K')T_F
$$
on the pattern. It preserves every tensor support $D$ using the centered subspace precisely there and constants elsewhere. Put $c(D)=\sum_{i\in D}1/b_i$. On such a support
$$
                    \|N_r\|\le 4\exp(-c(D)/16).                  \tag{5}
$$
Indeed square $N_r/4$, drawing two independent flag words. Jensen bounds the squared norm on each unit vector by its average squared norm under $T_F T_{F'}$, since the scalar has modulus at most one. That quadratic form tensors by independence, and (2) bounds its norm by $\prod_{i\in D}(1-1/(4b_i))$. Take fourth roots using self-adjointness. No tensor assumption on $r$ was made.

For small $D$ write $J=\{i:v_i=v'_i\}$, fixed on the pattern. On $J$ the two mask bits agree. Outside $J$ they are mutually exclusive with individual probability $1/b_i$. Hence, for fixed flags in $D$ and the common bits on $J\setminus D$, the two residual masks have product marginals and maximal centered correlation at most $1/(b_*-1)$. In each remaining position this follows from the $2$-by-$2$ table, and the centered norm tensors by the decomposition over nonempty supports. The moves outside $D$ act on constants. Integrating their flags first and applying Cauchy to the two conditional means gives
$$
             \|N_r|_D\|\le
           \|\mathbb E_\mu[r\mid K_{D\cup J}]\|_2^2+4/(b_*-1).   \tag{6}
$$
Both conditional means are evaluated under the original mask marginal. On $D$ the two flags need not be independent of each other. In (6) the two norms are equal because their marginal laws coincide.

## 4. A single set of bounded cost suffices

Use the orthogonal product decomposition on the mask bits under $\mu$. Let $w_R$ be the squared norm of the component of $\omega$ supported exactly on $R$, so $\sum_R w_R\le1$. Fix $C\ge1$ and $0<\epsilon<1$. Choose a deterministic $I$ as follows. Start empty. While there is a $U$ with $c(U)\le2C$ and
$$
                  \sum_{R\subseteq U,\ R\not\subseteq I}w_R>\epsilon,
$$
adjoin $U$ to $I$. Each step permanently captures this much new mass. Thus $c(I)\le2C/\epsilon$. Write $\omega_I=\mathbb E_\mu[\omega\mid K_I]$ and $r=\omega-\omega_I$. The residual weights $w'_R=w_R1_{R\not\subseteq I}$ satisfy
$$
      \|\mathbb E_\mu[r\mid K_U]\|_2^2=\sum_{R\subseteq U}w'_R
        \le\epsilon\qquad (c(U)\le2C).                            \tag{7}
$$

In (6) the extra coordinates $J$ need not have bounded cost. Under the original independent triple law $J$ has law $\mu$. Set
$$
       Z(J)=\max_{D:c(D)\le C}\sum_{R\subseteq D\cup J} w'_R .
$$
Choose a maximizing $D(J)$, and take independent $J_1,J_2$. Cauchy with the subprobability weights shows
$$
 \begin{split}
 (\mathbb E Z)^2
 &\le\sum_R w'_R\Pr(R\subseteq D(J_j)\cup J_j\text{ for both }j)\\
 &\le\epsilon+4C/b_*+2/b_*^2.                                    \tag{8}
 \end{split}
$$
Indeed, simultaneous coverage puts $R$ inside $D(J_1)\cup D(J_2)$ together with $J_1\cap J_2$. Coverage by the two chosen sets alone costs at most $\epsilon$ by (7) for **each** realization. For fixed $c(R)\le4C$ the probability of hitting $J_1\cap J_2$ is at most $\sum_{i\in R}b_i^{-2}\le4C/b_*$. For $c(R)>4C$ simultaneous coverage would put at least half the cost in that intersection, of expected cost on $R$ at most $c(R)/b_*^2$. This proves (8) even with adaptive choices of the maximizing sets.

On each pattern the doubled fields in (4) have conditional norm at most one by pointwise boundedness. Take the maximum over supports on that pattern and then average, using (5), (6), (8). This gives
$$
 |L_{\omega}-L_{\omega_I}|^2\le
      4 e^{-C/16} +\sqrt{\epsilon+4C/b_*+2/b_*^2}+4/(b_*-1).       \tag{9}
$$
A bound on unconditional second moments of the original fields would not justify this step.

On the right side of (1) the replacement uses the **same** set $I$. For $c(S)\le C$, (7) and Cauchy on the avoidance event give
$$
            |m_r(S)|\le \sqrt{\epsilon/\Pr_\mu(K\cap S=\varnothing)}
                           \le e^C\sqrt\epsilon .
$$
On larger supports use $|m_r(S)|\le2$ and the uniform unweighted high-cost bound in [binary cubic §7](binary-cubic.md), giving total error at most $2(2/R+R e^{-C/32})$ there for any $R>1$. Orthogonality gives a maximum over the blocks rather than their number. Take $C$ large, for instance $R=e^{C/64}$, then $\epsilon$ small enough at this $C$. Thus it suffices to prove (1) for weights depending only on coordinates in a set $I$ of fixed bounded cost.

## 5. Fourier comparison at bounded cost

Suppose $\omega$ depends only on $I$ with $c(I)\le W$ fixed. Then $m_\omega(S)$ depends only on $S\cap I$, so $D_\omega$ acts on $I$ alone. Freeze the entire experiment outside $I$. The restricted tests are still bounded. In the rest of this section work only on $I$.


Write $r_i=1/(b_i+1)$, $\rho=\prod(1-r_i)$ and use the extension $E_y$ taking $x$ to $p=x+y$ followed by zero extension to the full binary word space as in [binary cubic §§2–4](binary-cubic.md). Use $E_u$ on $h$ with $q=v+u$. The weighted expansion there gives, with probability-normalized Fourier transforms,
$$
 L_\omega=\rho^{-1}\sum_\xi d_\xi^\omega
    \mathbb E_{u,y} f(u,y)\chi_\xi(e(u,y))
            \widehat{E_y g_y}(\xi)\widehat{E_u h_u}(\xi)+o_W(1).
$$
Here $e_i(u,y)=1_{u_i=y_i}y_i$. For $S_\xi=\{i:\xi_i\ne0\}$ the ratio satisfies
$$
 d_\xi^\omega=\sum_{A:A\cap S_\xi=\varnothing}\omega(A)\prod_{i\in A} r_i,
 \qquad
 \frac{d_\xi^\omega}{d_\xi^1}
   =\mathbb E_{\widetilde\mu}\omega(A\setminus S_\xi)
   = m_\omega(S_\xi)+O(W/b_*).                                    \tag{10}
$$
Indeed the new independent parameters are $r_i/(1+r_i)=1/(b_i+2)$, of total absolute discrepancy at most $2W/b_*$. We have $1\le d_\xi^1\le e^W$. In particular the ratio, rather than the numerator, determines the multiplier on the unweighted integral.

Let $\mathcal D$ be the Fourier multiplier $m_\omega(S_\xi)$ in the full group. We claim
$$
                 \|\mathcal D E_y g_y-E_y D_\omega g_y\|_2
                        =O(W/\sqrt{b_*})                           \tag{11}
$$
uniformly in $y$. For a single coordinate let $P_i^0$ average that coordinate of the full additive word. The one-coordinate embedding $E_i$ with $y_i$ fixed obeys
$$
       \|(P_i^0 E_i-E_i\Pi_i)z\|_2\le 3/\sqrt{b_i}
                       \quad(\|z\|_\infty\le1).
$$
To verify this, $P_i^0 E_i z$ is the constant $(\sum_x z(x))/(b_i+1)$ on the full space. The second function is the off-diagonal mean except on the two letters corresponding to $x=y_i,0$. The ordinary discrepancy is at most $3/(b_i+1)$ and the two exceptional discrepancies are at most two. This gives the bound for $b_i\ge 1023$.

For a fixed $A\sim\mu$, either multiplier before averaging over $A$ is a function of commuting projections just on $A$. With $P_i$ denoting either family it is
$$
          \sum_{U\subseteq A}\omega(U)
              \prod_{i\in U}P_i\prod_{i\in A\setminus U}(1-P_i).
                                                                    \tag{12}
$$
Pass the coordinate embeddings through this expression one position at a time. At $i\in A$ the two operators on all other positions obtained by fixing the projection bit at one or zero are contractions by orthogonality. They multiply the discrepancy $P_i^0 E_i-E_i\Pi_i$ with opposite signs. All other embeddings are contractions and commute with this local discrepancy, so one may apply the discrepancy **first** to $g_y$ on its original slices. Thus the telescoping loss is at most $6\sum_{i\in A} b_i^{-1/2}$, averaging to at most $6W/\sqrt{b_*}$. This proves (11).

Also $\|D_\omega g_y\|_\infty\le\mathbb E_\mu 3^{|A|}\le e^{2W}$ by (12), using the sup norm bounds one and two on the projections and complements. Hence the unweighted expansion can be used on this field at fixed $W$. Apply (10), (11) in the weighted expansion and then use the unweighted one. Parseval and Cauchy control the errors since $\rho^{-1},d_\xi^1\le e^W$. This proves (1) at fixed $W$. Together with §4, taking the minimum order to infinity after fixing all parameters, it proves (1) in general.

## 6. Consequences

First, for every bounded $f$ the supremum of $|L_\omega|$ over all three remaining bounded tests satisfies
$$
             \sup_{\omega,g,h}|L_\omega|
                  \le \|T^f\|_{2\to2}+o(1)\le \tau(f)+o(1).        \tag{13}
$$
The second bound uses [binary cubic (10)](binary-cubic.md). In particular this supremum vanishes iff $\tau_C(f)\to0$ for every fixed cost $C$, in the notation of that note. For necessity take $\omega=1$. Use the character test from binary cubic §8 whenever $\tau_C(f)\ge\eta>0$. The scalar unit vectors there are functions of **independent** $u,y$, so the truncation losses are at most $2/R$ regardless of the character and the other factors. Taking $R>4 e^C/\eta$ and then scaling by $R$ gives a nonvanishing bounded pairing. This proves necessity without assuming delocalization of general singular vectors.

Second, for nonnegative $f,g,h$ the conditional prescription in §1 must have mean negative part $o(1)$. This is a joint constraint on the signed block contributions, even though no individual nonconstant block need be positive.

## 7. Two limits on the statement

**Unit vectors.** Take $b^2$ identical positions of order $b\to\infty$ and
$$
       f(u,y)=(-1)^{|M(u,y)|},\qquad \omega(K)=(-1)^{|K|}.
$$
For product order $n$ use $g=\sqrt n\,1_{x=y}$ and $h=\sqrt n\,1_{u=v}$. These have second norm one. The two events agree, and there $K=M(u,y)$, so $L_\omega=1$. The field $g$ uses only the empty support. The right side in (1) without the error is $(1-2/b)^{2b^2}$. Even $\tau_C(f)\to0$ for each fixed $C$, because all but at most $Cb$ of the local factors have no twist and their operator norms are $1-2/b$ at large order. This rules out simply extending (13) to the weighted operator on all unit vectors.

**Actual letters.** Use the same dimensions, and take a character $\chi_\xi$ nontrivial on every factor. For
$$
 f=\chi_\xi(B(u,y)),\qquad g=\chi_\xi(x),\qquad h=\chi_\xi(v),
 \qquad \omega(K,x_K)=\chi_\xi(e(x,v))
$$
the product is one identically. Yet $\tau_C(f)\to0$ at every bounded cost by [binary cubic §8](binary-cubic.md). Thus even with bounded fields the extension to actual letters would need a different condition. In fact $\tau(f)\to0$ is necessary for vanishing against all such weights by the same character identity and truncating scalar vectors on the independent words $u,y$. Sufficiency at arbitrary total cost is a separate question.

