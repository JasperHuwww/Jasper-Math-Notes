# The two endpoint laws at cost fifteen

[PROOF, provisional hand proof] Adopt [fifteen rank §§1–4](fifteen-rank.md), including cut convergence to half, $K=o(n)$ and $U_{15}=o(n^3/K)$. The conclusions are necessary conditions. In particular no distributional hypothesis on the pins is being made.

## 1. Two experiments

Take the $X$ pages, set $d_x=|\{(x,y,z)\in T\}|$ and $S=\sum_{x,s}J_{xs}$. By (8) there, $S/n^5\to1/256$. Choose an ordered pair of pages with a common key uniformly among all such pairs. Call the two outputs $x,s$. In the first experiment keep the corner $e=(x,y,z)$ of the first page. In the second forget the corner and choose an independent uniform entry through $x$ conditional on $x,s$. The two laws on $(e,s)$ are, respectively,
$$
              P(e,s)=G_7(s,y,z)/S,\qquad
              Q(e,s)=J_{xs}/(d_x S).                             \tag{1}
$$
This follows by closing the $y,z$ input of a punctured cube. In particular the **same pair** $(x,s)$ has exactly the same law $J_{xs}/S$ in both experiments. Terms without any choices have weight zero.

The laws of $e$ alone are both $o(1)$ in total variation from uniform on actual entries. Indeed in $P$ the first page is weighted by its key mass. By (8) this changes the uniform page law by $o(1)$ in total variation. The number of completions at $e$ is the three-step path count on the $YZ$ shadow from $y$ to $z$, equal to $(1/8+o(1))n^2$ in mean absolute error in $n^2$ units by the cut assumption. This proves the assertion for $P$ and hence for $Q$.

Despite these coincidences,
$$
                 d_{\rm TV}(P,Q)\longrightarrow 1,               \tag{2}
$$
where total variation is half the $\ell^1$ distance. Thus **any** positive lower limit on $\sum_{e,s}\min(P(e,s),Q(e,s))$ on a prescribed axis suffices for $U_{15}=\Omega(n^3/K)$ under the other assumptions.

To check (2), given $y$ draw $t$ by the posterior transition at $Y$ in [short triangles §3](short-triangles.md), with fixed private threshold below $1/16$. Use the bounded score
$$
                 b(e,s)=g(s,z)\mathbb E_{t\mid y} f(s,t)h(t,z).
$$
It has mean $-1+o(1)$ under $P$ and $+1+o(1)$ under $Q$. For $P$ start with (3) of fifteen rank. Use unnormalized $X$ pages and the $Y$ posterior pair law, allowed by (8) and the uniform page estimate. Restrict to $H(y,z)=1$ on the actual output $z=P_Dy$, with no further condition on $x$. At this point $x$ is determined by $y,z$. The total mass before normalizing is $S/n^5$ since $y$ has uniform marginal. This is exactly (1) with the extra transition. For $Q$ use (4) there with the two posterior laws. Restrict to $F(x,y)=1$ and take $z=T(x,y)$. The $X$ pair law is $o(1)$ from $J_{xs}/S$ by (8). Restriction changes this latter law by $o(1)$ after renormalization since $d_x/n$ tends to half in mean and the $x$ marginal is dominated by a constant times uniform. This proves both means. Equivalently $\{b<0\}$ carries $1-o(1)$ of $P$ and $o(1)$ of $Q$. The score with the roles of $y,z$ interchanged works as well.

## 2. A loss at every typical pair of rows

Under $P$, (2) implies $Q/P\to0$ in probability by truncating the ratio at one. Thus
$$
                   \frac{J_{xs}}{n G_7(s,y,z)}\to0.              \tag{3}
$$
For each $s$ separately we have
$$
          \sum_{y,z}G_7(s,y,z)^2\le n^3 J_{ss}.                   \tag{4}
$$
Indeed $G_7(s,y,z)=\sum_{D:P_Dy=z} H_s(D)$ and at most $n^2$ keys occur at fixed $y,z$. After Cauchy, summing over $y,z$ counts at most $n$ inputs for each key. Consequently
$$
          \mathbb E_P \frac{nG_7(s,y,z)}{J_{ss}}
                  \le n^5/S=O(1).
$$
Here and below discard zero denominators on null events. By (3) the product $J_{xs}/J_{ss}$ tends to zero in probability under the common pair law, and so does $J_{xs}/J_{xx}$ by symmetry. It follows that
$$
   \boxed{\quad \frac1S\sum_{x,s:J_{xx}J_{ss}>0}
                     \frac{J_{xs}^2}{\sqrt{J_{xx}J_{ss}}}=o(1).\quad}       \tag{5}
$$
Indeed the normalized inner product is at most one by the Gram representation. One can test (5) without constructing the pinned experiment or the $Y$ transition. A lower bound away from zero on its left side gives the same order of many short triangles as in §1. There is no uniform integrability hypothesis on the diagonal loads.

Also $J_{xs}/n^3$ is bounded away from zero in probability in the tightness sense. The probability of $J_{xs}<\eta n^3$ is at most $\eta n^5/S$. Thus under $P$
$$
                G_7(s,y,z)/n^2\to\infty,\qquad
                J_{ss}/n^3\to\infty                              \tag{6}
$$
in probability. The latter holds also for a uniform $s$ by the marginal estimate. Conversely $J_{xs}/(K n^3)\to0$ in probability, since $J_{ss}/(K n^3)$ is tight by the diagonal sum and the marginal bound. These are simultaneous constraints on the same pair law.

## 3. Sixth traces at any choice of axis

For clarity define $A_{(p,y),(w,z)}=\sum_s T(s,p,w)T(s,y,z)$, using unnormalized indicators. The $((p,y),(w,z))$ entry of $AA^\top A$ counts synchronized three-step paths. Thus
$$
 G_7(s,y,z)=\sum_{p,w}T(s,p,w)(AA^\top A)_{(p,y),(w,z)} .
$$
Cauchy over $p,w$ at fixed $s$ and disjointness of the entry sets give
$$
      \frac{\sum_{s,y,z}G_7(s,y,z)^2}{n^7}
          \ \le\ \operatorname{tr}\big((AA^\top/n^2)^3\big)
          \ \le\ K.                                             \tag{7}
$$
The last step uses $\|A\|_{\rm op}\le n$ by row and column sums and the ordinary fourth trace. By (6), the left side diverges. Indeed its restriction to $H(y,z)=1$ equals $(S/n^5)\mathbb E_P(G_7/n^2)$. All three orientations give this conclusion, using the same punctured count. This concerns the ordinary simultaneous matching operator. The opposite-direction crossing trace is a different statistic.

## 4. A conditional information consequence

Let $Y_0$ denote the $Y$-coordinate of the first corner sampled under $P$. The divergence in nats
$$
                D(P\Vert Q)=\mathbb E_P\log(d_xG_7/J_{xs})
$$
tends to infinity. Indeed an event with $P$-mass tending to one and $Q$-mass tending to zero forces this by the log-sum inequality. It is also bounded above by $\log K+O(1)$. Split the logarithm into $\log(d_x/n)+\log(G_7/n^2)-\log(J_{xs}/n^3)$. The first term is nonpositive. For the second use Jensen and (7), giving $\log(K n^5/S)$. For the third use $\mathbb E_P n^3/J_{xs}\le n^5/S$ and Jensen.

The marginal of $(x,Y_0)$ has density bounded above by a constant relative to uniform on $T$, since each entry supports at most $n^3$ page pairs. The divergence of the corner marginal under $P$ from uniform on $T$ is $o(1)$ by its bounded density and the total variation estimate. By the chain rule this dominates the mean divergence of $Y_0$ given $x$ from uniform on its $d_x$ choices. Therefore the conditional mutual information of $s$ and $Y_0$ given $x$ under the actual page pair law differs from $D(P\Vert Q)$ by $o(1)$. No rate of divergence independent of the count parameters is supplied.
