# A shared spectral interval for imbalance on pairs of labels

[PROOF, provisional hand proof] This combines the expansion in [pair centres §2](ramsey/pair-centres.md) with the column estimates in [matching scales §§2–4](matching-scales.md). We do not assume any small reversal count, angular support extraction, or upper bound on the number of ordinary Latin octahedra. We use $N=o(n^3)$ at half density.

## 1. Statement

Use $F,G,H$ and $f,g,h$ as in [reverse words §3](reverse-words.md). For $b,s\in Y$ and $p\in X,t\in Z$ put
$$
 I=F(p,b)F(p,s)H(b,t)H(s,t),\quad X_0=g(p,t),\quad
 L=g(T_b t,P_s p),\quad L'=g(T_s t,P_b p)
$$
on the common domain, with zero weights otherwise. Write
$$
 K_\sigma(b,s)=\mathbb E_{p,t} I1_{\{X_0=\sigma\}}
                         (1+L)(1+L')/4
$$
and let $\bar K_\sigma$ use both minus signs in the factors, with the **same** centre sign. These are full denominators. For any matrix $M$ put $\lambda_j(M)=\sigma_j(M/n)$ and take zeros outside the matrix.

Suppose that for $|w(b,s)|\le 1$ and one choice of $\sigma$,
$$
      \liminf_n\left|\mathbb E_{b,s}w(b,s)(K_\sigma-\bar K_\sigma)(b,s)
                                                         \right|>0 .
$$
Then on a further subsequence some ranks $r=r_n\to\infty$ have
$$
 \boxed{\quad \liminf_n\sqrt r
        \min\{\lambda_r(f),\lambda_r(g),\lambda_r(h),\lambda_r(w)\}>0 .
                                                              \quad} \tag{1}
$$
This means a positive amount of squared singular energy between ranks $\lceil r/2\rceil$ and $r$ in **each** matrix. In particular
$$
 \sup_{1\le r\le n}\sqrt r\min\{\lambda_r(f),\lambda_r(g),\lambda_r(h)\}
               =o(1)
 \quad\Longrightarrow\quad
 \mathbb E_{b,s}|K_\sigma(b,s)-\bar K_\sigma(b,s)|=o(1)             \tag{2}
$$
for both signs and every choice of the label part. Select $w$ to be the sign of the difference. More generally the analogue of (2) with the fourth matrix included controls the pairing with that matrix. The conclusion compares a count with its complemented count. It gives no lower bound for either.

The proof needs an individual contribution of one band of $g$. Merely obtaining two separate common intervals for $(g,h,w)$ and $(g,f,w)$ would not suffice.

## 2. A linear functional with two descriptions

Both $\mathbb E_{p,t} I L$ and $\mathbb E_{p,t}I L'$ are $o(1)$ uniformly, by the cut of $g$ on a rectangle after two partial injections. The signed difference therefore equals
$$
        \sigma(C_{bs}+C_{sb})/4+o(1),\qquad C_{bs}=\mathbb E_{p,t}I X_0 L .
$$
Taking a subsequence and transposing $w$ if needed, we have $|\mathcal C(g)|$ bounded below, with the functional
$$
 \mathcal C(A)=\mathbb E_{b,s,p,t}
               w(b,s) I g(p,t) A(T_b t,P_s p).                   \tag{3}
$$
Its value is unchanged by transposing the host, $A,g$ and $w$ together, interchanging $p,t$ and $b,s$. The first factor $g$ in (3) will stay bounded throughout.

Take $A$ to be the sum of **any subset** of dyadic singular bands of $g$ in its entry scaling. Thus $\lambda_1(A)\le\lambda_1(g)=o(1)$ and the squared column norms are at most one. Reindex $t=P_b x$. Expanding $2H(s,t)=1+h(s,t)$ as in pair centres gives
$$
 \begin{split}
 2\mathcal C(A)
   &=\mathbb E_{p}\frac1{n^3}\sum_{(x,b,t)\in E,s}
         g(p,t) F(p,b)F(p,s)\,w(b,s)\,h(s,t)\,A(x,P_s p)+o(1).
 \end{split}                                                       \tag{4}
$$
For the constant term fix $b,p$, then use the norm bound $\lambda_1(A)$ in $x,s$ since $s\mapsto P_s p$ is a partial injection and the other weights separate. This proves (4) uniformly in the chosen subset, without summing errors over its bands.

For fixed $p$ the main expression on the right is a trilinear test (6) of matching scales with three matrices
$$
  A(x,P_s p)F(p,s),\qquad h^\top(t,s),\qquad w(b,s)F(p,b),
$$
and edge weight $g(p,t)$. We split the **original** matrices $g,h^\top,w$ into their dyadic bands and retain only the selected ones of $g$. The restriction, injection or padding does not increase a rank or operator norm. The sum of squared column norms over the bands is still at most one for each matrix, since the restrictions in question can only reduce each individual column norm. For the first matrix the column energies are exactly those of $g$ at the distinct symbols $P_s p$ on the domain. Thus (8) and the bounded-offset argument of matching scales hold for this decomposition. They require no orthogonality after restriction.

## 3. One band contributes

Write $g_i$ for the indices $2^i$ through $2^{i+1}-1$ of $g$ and let $\mathcal I$ be any moving set of such indices $i$. We first show
$$
 \max_{i\in\mathcal I}\|g_i\|_2^2=o(1)
           \quad\Longrightarrow\quad
         \mathcal C\left(\sum_{i\in\mathcal I}g_i\right)=o(1).     \tag{5}
$$
If the right side is bounded away from zero in absolute value on a subsequence, choose a $p$ in (4) with such a lower bound for the trilinear test. By [matching scales (7)](matching-scales.md), for at least $\delta n$ of its test columns some retained $g_i$ has column norm at least $\delta$, with a fixed $\delta>0$. By injectivity this gives at least $\delta n$ original symbol columns with this property. Apply the quantile argument in §3 there to the **full** matrix $g$, using (9) there by the half-regime angular flip for $g$ at labels. In that argument keep only the witnesses with $i\in\mathcal I$. Its conclusion gives one $i\in\mathcal I$ with positive energy along a subsequence, a contradiction. This proves (5).

It follows that on a further subsequence there is $i=i_n$ with $|\mathcal C(g_i)|$ bounded below. Otherwise let $\gamma=\max_i|\mathcal C(g_i)|\to0$. Discard the bands with squared energy greater than $\sqrt\gamma+1/n$. There are at most $1/(\sqrt\gamma+1/n)$ of these, so by linearity their total contribution is $o(1)$. The rest also cost $o(1)$ by (5), contradicting the lower bound. This argument uses (3), splitting only the **second** occurrence of $g$.

## 4. The same index in the transposed host

Apply (4) to this $g_i$. Take $p$ as before. In the trilinear expansion keep the intervals of $h^\top$ and $w$ of distance at most $H$ from $i$, losing at most half the fixed lower bound for sufficiently large fixed $H$ by the geometric estimate after (8) in matching scales. The remaining number of terms is bounded. One term has magnitude bounded below, with indices $i,j,k$ for $g,h^\top,w$ respectively.

For **each** of the three choices of operator factor $M$, use (6) there on this term, putting one of the others on the rank side. The two column norms in the last factor are at most one. As the rank bound is at most $2^{i+H}$, we obtain
$$
        \sqrt{2^i}\min\big(\lambda_{2^i}(g),\lambda_{2^j}(h),
                                     \lambda_{2^k}(w)\big)\gg1.   \tag{6}
$$
Now use the exact transpose of (3) **for this very same $g_i$**, retaining the transposed singular bases even inside tied singular spaces. The analogous estimate has $f$ in place of $h$ at an index within a fixed distance of $i$. Increase $H$ to cover both estimates and take $r=\max(1,2^{i-H})$. Decreasing order proves (1), and $r\to\infty$ since $\lambda_1(g)=o(1)$.

For instance if the squared singular masses of any one sign have maximum dyadic band mass tending to zero, (2) applies with no ordinary rectangle hypothesis. A gap between the positive-energy scales of any two signs suffices too, even if the remaining sign has energy at both scales.

## 5. Repeated rectangles at the same scale

Let $\mathcal R$ consist of all ordered rectangles of $X\times Y$ with real symbol entries. Allow repetitions for now. Write $\lambda$ for an ordered symbol quadruple and $m_\lambda$ for its number of rectangles. Then in (1) we may additionally require
$$
     n^{-4}\sum_{m_\lambda\ge c r}m_\lambda\ge c,\qquad
                  n^{-5}\sum_\lambda m_\lambda^2\ge c^2 r/n       \tag{7}
$$
for a fixed $c>0$. This also holds with the other choice of input part for the entries, by transposition. Repeated row or column coordinates or repeated entries within the rectangle may be excluded, adjusting the constant. Indeed they account for $O(n^3)$ rectangles by Latin uniqueness, and an ordered tuple of four distinct entries permits no repeated row or column. The second count may also discard self-pairs since $r\to\infty$.

The proof refines [pair centres (3)–(6)](ramsey/pair-centres.md). In (4) take the individual band $A=g_i$ of §3. Apply the bounded-offset argument **in mean over $p$**, keeping $w$ whole after the next selection. More explicitly, for the bands of $h^\top$ at distance greater than $H$ from $i$, expand $w$ too and use (8) of matching scales. Their summed absolute contributions are small. For the boundedly many remaining bands of $h^\top$, sum over all bands of $w$ by linearity. Therefore for some single band $B$ of $h^\top$ within a fixed distance of $i$, the expression
$$
 T(B)=\mathbb E_{x,b,p,s}F(x,b) F(p,b) F(p,s)\, w(b,s)
             g(p,P_b x) B(P_b x,s) A(x,P_s p)
$$
has absolute value at least $\kappa>0$. Both matrices have row and column probability norms at most one. Also $\lambda_1(B)\le C/\sqrt r$ by its lower rank endpoint.

Put $V=\operatorname{clip}_{[-a,a]} B$. Then $|T(B)-T(V)|\le 1/a$. In fact the four indices $x,u=P_s p,t=P_b x,s$ determine $p,b$ on the domain. Dropping restrictions, the bound is $\mathbb E|A|\cdot\mathbb E|B-V|$, with the two factors on independent coordinates. Therefore for any $a\ge 2/\kappa$, $|T(V)|\ge\kappa/2$.

For $\lambda=(t_1,t_2,t_3,t_4)$ put $q_V(\lambda)=\mathbb E_s\prod_{\ell=1}^4 V(t_\ell,s)$. Two Cauchy inequalities give
$$
                     |T(V)|^4\le n^{-4}\sum_\lambda m_\lambda
                                                  |q_V(\lambda)|. \tag{8}
$$
First square in $x$ at fixed $b,p,s$, dropping $w(b,s)F(p,b)$ by its bound and keeping the $F(p,s)$ domain. Expand to $x,x'$. At fixed $p,x,x'$ the $s$-weight is $F(p,s) A(x,P_s p) A(x',P_s p)$, and the $b$-weight is
$F(x,b)F(x',b)g(p,P_b x)g(p,P_b x')$.
The remaining factor is $V(P_b x,s)V(P_b x',s)$. Use Cauchy over $p,x,x',s$ against the $s$-weight, whose mean square is at most one by the column bound on $A$ and independence of $x,x'$. Expand the square of the remaining $b$-average to $b,b'$. Take the absolute value **after** the $s$-average and drop the bounded sign factors. This proves (8) without a factor depending on the clipping level.

Replace the first factor in $q_V$ by $B$, calling the result $q'$. The cost on the right of (8) is at most
$$
                               a\,\mathbb E |B-V| .                \tag{9}
$$
Indeed cap the fourth factor by $a$. Each ordered triple of the first three entries occurs in at most $n$ rectangles, since one of the row or column indices then determines all remaining indices. Thus in the full denominator the first three symbols are dominated by independent uniform ones. At each $s$ the other two averages of absolute values are at most one by the column norm of $B$.

Choose $a$ from a **fixed** finite list $2^j a_0$, $a_0\ge2/\kappa$, long enough that (9) is at most $(\kappa/2)^4/2$. Such a choice exists for every $n$ since for each $u\ge0$ the sum of $a(u-a)_+$ over the dyadic list is at most $2u^2$. The upper endpoint $a_*$ is a constant. Taking an arbitrary increasing clipping level instead would not give the needed uniformity.

At fixed $t_2,t_3,t_4$ the operator bound gives
$$
   \mathbb E_{t_1}|q'(t_1,t_2,t_3,t_4)|^2
               \le C^2 a_*^6/r,\qquad |q'|\le a_*^3 .
$$
The second bound uses the first row norm of $B$, meaning the norm at the indicated $t_1$. On $m_\lambda<\epsilon r$ the contribution to $n^{-4}\sum m_\lambda |q'|$ is at most $C a_*^3\sqrt\epsilon$ by Cauchy, using $\sum m_\lambda\le n^4$. Choose $\epsilon$ sufficiently small. A positive contribution remains on $m_\lambda\ge\epsilon r$, proving (7). The argument on the transposed host starts from the same $g_i$ in (3).

In particular the imbalance hypothesis requires a diverging shared scale no larger than a constant times $n\nu$, where $\nu=n^{-5}\sum m_\lambda^2$. This gives the following combined sufficient condition for the conclusion of (2). For each fixed $C>0$ assume that
$$
       \sup_{1\le r\le C(1+n\nu)} \sqrt r
                 \min\{\lambda_r(f),\lambda_r(g),\lambda_r(h)\}=o(1).
                                                                    \tag{10}
$$
A sign with vanishing head through every such rank is sufficient. The more precise condition (10) can work even when the heads are substantial on all three signs.

## 6. Exact checks

[DATA] [Pairing checks](code/check_codex_centre_bands.py) on 126 cyclic thinnings checked 378 joint transpositions, including 360 nonzero examples. There were 733,299 terms after opening the symbol mask and 52,098 nonzero fixed-pair signed differences counted over both orders and the three tests per board. The split in the second occurrence of $g$ used arbitrary integer matrices, not necessarily bounded by one. For the two Cauchy and clipping calculations see [rectangle checks](code/check_codex_band_rectangles.py).

The latter checked 18,662 rectangles and 210 choices of clip on 42 boards. There were 207 nonzero tests and 124 changed box sums. In [escaping bands §7](ramsey/escaping-bands.md) the two Cauchy estimates are applied also to general trilinear tests on a marked subtable.
