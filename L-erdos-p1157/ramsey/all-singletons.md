# The unrestricted inverse for all fourth singleton data

[PROOF, provisional hand proof for priority independent audit] This removes the expected overlap and interaction restrictions of [bounded overlaps](bounded-overlaps.md) and [singleton interactions](singleton-interactions.md). We use [punctured energy](punctured-energy.md), the elementary doubled walk and the **mask-dependent character case** of [singleton products §7](singleton-products.md). The last input is from the earlier work and does not use this proof.

## 1. Statement

Use $V_i=\mathbb F_2^{d_i}$, $P_i=V_i\setminus\{0\}$, $b_i=|P_i|$, $b_*=\min_i b_i\to\infty$ and $P=\prod_i P_i$. There is no bound on multiplicities. Write $B$ for the product of the Steiner operations, addition on two distinct letters and the common value on equal ones. Put $R_s x=B(x,s)$. For independent uniform $u,y,x$ take
$$
   s=B(u,y),\quad v=R_s x,\quad K=\{i:x_i=v_i\},
   \quad L_W=\mathbb E f(u,y)g(x,y)h(u,v)W(K,s_K).
$$
All tests are real bounded by one in absolute value. The fourth weight is an arbitrary function of the full mask and **all** its actual letters. Define the probability-kernel norm
$$
             \tau(f)=\sup_{\xi\in\prod V_i}
                    \| f(u,y)\chi_\xi(B(u,y))\|_{2\to2}.
$$
Then for any sequence of $f$,
$$
               \boxed{\quad \sup_{g,h,W}|L_W|\to0
                       \quad\Longleftrightarrow\quad
                             \tau(f)\to0 .\quad}                  \tag{1}
$$
This is still not an inverse for an arbitrary fourth cell: $W$ cannot see its distinct letters off $K$.

Necessity follows exactly as in bounded overlaps §1. Indeed $e(x,v)$, equal to $s_K$ on $K$ and zero elsewhere, satisfies $e(x,v)=s+x+v$. Use its character as weight, and the same character on $x$ and $v$ times scalar singular vectors on $y$ and $u$. Truncating the scalar vectors at $R$ costs at most $2/R$ by independence, then scale to bounded tests.

## 2. A direct criterion on the weight

Let
$$
      \beta_K(W)=\max_{\eta_K}
            |\mathbb E_{z\in P_K} W(K,z)\chi_{\eta_K}(z)|.
$$
We will prove uniformly
$$
          |L_W|^{32}\le \mathbb E_K D(W(K,\cdot))+o(1)
                        \le \mathbb E_K \beta_K(W)^2+o(1),         \tag{2}
$$
with $D$ from punctured energy §1. The mask law is independent Bernoulli with probabilities $1/b_i$. Only for the second inequality do we need the Gram argument from that note. Frequencies in this criterion may be chosen separately for every mask.

On triples $z=(u,v,v')$ define
$$
 (N H)(z)=\mathbb E_s W(K,s_K)W(K',s_{K'}) H(R_s u,R_s v,R_s v')
$$
with uniform independent $s$ and $K=[s=v]$, $K'=[s=v']$ coordinatewise. This is a self-adjoint contraction on the uniform law, also a contraction in sup norm. Each $R_s$ is involutive and the indicated flags and letters are preserved. For $H(z)=h(u,v)h(u,v')$, $G(y,x,x')=g(x,y)g(x',y)$, Cauchy in $u,y$ against $f$ gives
$$
                  |L_W|^2\le\langle G,N H\rangle.
$$
This is fourth mask (4), with letters included. Thus, by Cauchy and self-adjointness,
$$
                  |L_W|^8\le\|NH\|^4\le\|N^2H\|^2
                                    =\langle NH,N^3 H\rangle.     \tag{3}
$$
Use this last pairing with both endpoint fields $NH,H$ bounded by one. The operator inside has three steps, all carrying their own weights.

## 3. Conditioning the three steps

Condition on the word of local equality patterns of each starting triple. They remain unchanged throughout the walk. At every site and step reveal **all three** flags telling which, if any, of the three letters is the current label. Their conditional probabilities depend only on the equality pattern, not the particular letters. Thus the flag words can be chosen independently at the three steps given the patterns, before the conditional moves. Each conditional move preserves the uniform law on its pattern, by reversal with fixed label. All of these statements concern the base unweighted law, with the six weight factors left in the integral.

Use $K$ for the first mask of the middle step, that is, the second-letter flag. Given $K$, let $U$ consist of its positions with three distinct letters in the pattern and **no flag at all** on either neighboring step. Put $B_0=K\setminus U$. The mask $K$ has its ordinary law independently of the patterns. Conditional on $K$, the sites of $B_0$ are sampled independently with probabilities at most $9/b_i$ by three possible equalities and six outside comparisons. This construction may discard an unbounded number of sites. There is no conditioning on a bounded number of discarded sites.

Freeze the full three-step path outside $U$. On $U$ there are no letters read by the two outside steps, and the middle second mask $K'$ has no sites there. Five weights therefore use only the exterior. The remaining one on $U$ is the slice
$$
             \psi(z_U)=W(K,z_U,z_{B_0})
$$
at the middle designated letters on $B_0$. These frozen letters have independent uniform nonzero marginal conditional on patterns and flags before freezing, since a flagged letter on a uniform triple is uniform on every pattern. In particular their conditional law given $K,B_0$ is the ordinary one. They may be correlated with the exterior endpoints. We will bound the local pairing uniformly over the two resulting bounded fields, so no independence from these fields is required.

## 4. Whole-block compression

On each site of $U$ write a distinct triple as $(w,w+r,w+t)$. Then $t$ is uniform nonzero, $r$ uniform outside $\{0,t\}$, and $w$ uniform outside $\{0,t,r\}$. In an outside move the label avoids all three letters. Therefore the differences are fixed and $w$ moves uniformly to the other possible basepoints. On all of $U$, let $X$ be this product of outside transitions, $P_0$ projection to $(r,t)$, and $D^\psi$ the middle exceptional move weighted by $\psi$. On the orthogonal complement of $P_0$ the product $X$ has norm at most $1/(b_*-3)$ by tensoring the off-diagonal transitions at fixed differences. Consequently
$$
       \|X D^\psi X-P_0 D^\psi P_0\|\le2/(b_*-3).                 \tag{4}
$$
The outside choices were placed in the definition of $U$. We have paid no product of probabilities for avoiding exceptions on a prescribed large list.

The middle label is $w+r$. Its move takes the triple to $(r,w+r,r+t)$ with new differences $(w,t)$. With both fields projected to their differences and bounded by one, the compressed integral is therefore of the form
$$
                 \mathbb E G_0(r,t) H_0(w,t)\psi(r+w).
$$
The exterior data are fixed but the **entire** list $t$ on $U$ still has its ordinary uniform law. This is precisely [punctured energy (7)](punctured-energy.md). The absolute pairing at fixed exterior is at most $D(\psi)^{1/4}+o(1)$, including (4). The error is uniform in the size of $U$, and empty $U$ works by the one-point formula.

Average this bound in (3) after dropping the exterior scalar factors in absolute value. By Jensen,
$$
              |L_W|^{32}\le\mathbb E_{K,B_0,z_{B_0}}D(\psi)+o(1).
$$
Now and only now apply punctured energy (2) to each fixed $K$. Its hypothesis holds with maximum freezing probability at most $9/b_*$. No total overlap bound is used. This proves (2).

## 5. Concluding the inverse

Start with all mask information and no letters. Given the current partition, put $r=(W-\mathbb E[W\mid\text{partition}])/2$. If $\mathbb E_K\beta_K(r)^2>\epsilon$, choose one frequency per mask giving this maximum and refine by the corresponding single character bit. The gain in squared norm of the conditional expectation of $W$ is at least $4\epsilon$: its residual before division by two has correlation equal to squared norm with the measurable test $2\widehat r_K(\eta_K)\chi_{\eta_K}(s_K)$. Thus after boundedly many steps the residual pairing is at most $2(\epsilon+o(1))^{1/32}$ by (2).

For $m$ bits, expand the bounded conditional expectation for each mask on the sign cube, extending by zero on unused patterns. There are at most $2^m$ terms of the form
$$
                         a(K)\chi_{\eta(K)}(s_K),\qquad |a|\le1.
$$
No individual frequency needs to agree across masks. Under $\tau(f)\to0$ every such term contributes $o(1)$ by [singleton products §7](singleton-products.md), specifically its mask-dependent character case. This uses [agreement masks](agreement-masks.md) and [selected singletons](selected-singletons.md), all independently of the current proof. Fixing $\epsilon$ before passing to the limit then sending it down proves (1).

The implication (2) on the fourth weight alone is independent of those synchronization and selection arguments. It may be audited before the longer chain for (1). The theorem controls cancellation against arbitrary bounded other fields. It gives no positive lower bound for four hits of a general common mark.

