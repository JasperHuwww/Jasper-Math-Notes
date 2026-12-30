# Local collisions and the spectrum seen by a three-step reversal

[PROOF, provisional hand proof for independent audit] The square in [marked composition §3](marked-composition.md) counts a pair of rectangles with **transposed** symbol arrays. Here we retain individual path multiplicities, truncate both crossed factors and keep the letter as well as both labels in the error estimate. This gives a spectral mass threshold at subcubic count. No estimate for the number of four-edge configurations follows from a reversal alone.

## 1. The finite estimate

Let $D\subset X\times Y\times Z$ be a partial Latin square of order $n$. Write $P_b:A_b\to B_b$ for its matching from $X$ to $Z$ at $b$, and $T_b=P_b^{-1}$. In this section no host or density assumptions are needed. Write $\Omega$ for
$$
  p\in C_{bs}=A_b\cap A_s,\qquad t\in B_b\cap B_s,\qquad
  r=T_b t,\quad a=T_s t,\quad w=P_s p,\quad z=P_b p .
$$
The two crossed cells are $(r,w)$ and $(a,z)$. Use probability normalization for vector and matrix $L^2$ norms, and write $\lambda_i(U)=\sigma_i(U/n)$,
$D_4(U)=\sum_i\lambda_i(U)^4$. For an arbitrary subfamily $\mathcal F$ of triples $(b,s,t)$ with $t\in B_b\cap B_s$, set
$$
 A_{\mathcal F}((b,b'),(a,a'))=
 \#\{(r,s):P_b r=P_s a=t,\quad P_{b'}r=P_s a'=t',
        \quad (b,s,t),(b',s,t')\in\mathcal F\}.
$$
Equalities require defined entries. This counts two-step paths in a bipartite graph on two copies of $X\times Y$. A triple $(b,s,t)$ joins $(a,b)$ to $(r,s)$. For the full family omit the subscript. For $L\ge1$ put
$$
      h_L(\mathcal F)=n^{-4}\sum_{d,e} A_{\mathcal F}(d,e)
                            1_{\{A_{\mathcal F}(d,e)>L\}}.
$$
We have $\sum A\le n^4$ and $\sum A^2\le\mathcal N_D=n^5\nu_D$ by [marked composition (6)](marked-composition.md), hence $h_L\le n\nu_D/L$. In $\sum A^2$ the two rows $r,\tilde r$ at labels $b,b'$ give the transpose of the rectangle on rows $a,a'$ at labels $s,\tilde s$.

For arbitrary real $U,V$ with each normalized row norm of $U$ at most one, let
$$
 \mathcal C_{\mathcal F}(V,U)=n^{-3}\sum_{(b,s,t)\in\mathcal F}
          \left|n^{-1}\sum_{p\in C_{bs}} V(r,w)U(a,z)\right|.
$$
Then
$$
 \boxed{\quad \mathcal C_{\mathcal F}(V,U)^2\le
 \|V\|_2^2\left(h_L(\mathcal F)+\sqrt{L D_4(U)}\right).\quad}       \tag{1}
$$
In place of the parentheses one may use
$\sqrt{D_4(U)n^{-4}\sum A_{\mathcal F}^2}$. In this latter form no row norm hypothesis is needed.

Indeed insert the optimizing signs $\phi(b,s,t)$ and set them to zero outside $\mathcal F$. At fixed $s,r,p$ apply Cauchy to remove $1_{p\in A_s}V(r,P_s p)$. Its mean square over $s,r,p$ is at most $\|V\|_2^2$ by injectivity at $s$. In the second factor sum over **all** $s,r,p$, with $p\in A_b$ required in the inner sum on $b$. On expanding, we obtain
$$
     n^{-5}\sum_{d,e} A_\phi(d,e) B_{d,e},\qquad
 B_{(b,b'),(a,a')}=\sum_{p\in A_b\cap A_{b'}} U(a,P_b p)U(a',P_{b'}p),
$$
where $A_\phi$ weights the paths by the two factors $\phi$, so $|A_\phi|\le A_{\mathcal F}$. In particular the middle vertex $(r,s)$ can be required to be an actual cell of $D$ by restricting $\mathcal F$. No analogous condition on $(p,s)$ remains in $B$.

We have $|B|\le n$ by the row bound. For fixed $d$ the matrix on $a,a'$ is $U M_d U^\top$ with $M_d$ a partial permutation. Its squared unnormalized Frobenius norm is at most $\|U^\top U\|_F^2=n^4D_4(U)$ by trace Cauchy and contraction. Thus $\sum B^2\le n^6 D_4(U)$. Use the pointwise bound on heavy terms and Cauchy on the rest with $\sum_{\rm light} A_{\mathcal F}^2\le L n^4$. This proves (1).

In particular for the full family, with any bounded triple weight $\phi$, the linear functional on $U$ given by the signed average inside (1) has a representing matrix $\Theta$ under the probability pairing satisfying
$$
   \left(\sum_i\lambda_i(\Theta)^{4/3}\right)^{3/4}
       \le \|V\|_2\big(n^{-4}\textstyle\sum A^2\big)^{1/4}          \tag{2}
$$
if $|\phi|\le1$. This follows by testing in the singular directions with singular values proportional to $\lambda_i(\Theta)^{1/3}$.

## 2. Simultaneous truncation

For a sign matrix $g$ on $XZ$ let $D_k$ be its first $k$ singular terms in the original scaling and $R_k=g-D_k$. Both have normalized row and column norms at most one, by projection on the other side. Thus $D_4(R_k)\le\lambda_{k+1}(g)^2\le1/k$. If
$$
               h_L=o(1),\qquad L=o(k),                          \tag{3}
$$
then, in $L^1(b,s,t)$ with zero extension,
$$
  \frac1n\sum_{p\in C_{bs}} g(r,w)g(a,z)
        = \frac1n\sum_{p\in C_{bs}}D_k(r,w)D_k(a,z)+o(1).          \tag{4}
$$
Use (1) first with $(g,R_k)$, then interchange $b,s$ and use $(D_k,R_k)$. In particular the unbounded entries of the first projection do not cost a supremum norm. The same holds for a subfamily if (3) uses both $h_L(\mathcal F)$ and $h_L(\mathcal F^\top)$, with $\mathcal F^\top$ interchanging $b,s$. One may instead require $n^{-4}\sum A^2=o(k)$ in the full version.

Assume $1\le L=o(n)$ and $h_L=o(1)$. For **any** integer rank budget $j\le n$ with $L=o(j)$ we can and will take $k\le j$ satisfying (3) and
$$
                    \sqrt k\,\lambda_{k+1}(g)=o(1).              \tag{5}
$$
Take dyadic ranks between $\sqrt{Lj}$ and $j$ and minimize $k\lambda_{k+1}^2$ there. The sum of the tested quantities is bounded by twice the total energy, by disjoint preceding blocks. The same argument applies when the starting scale is $\max(1,n^{-4}\sum A^2)$ instead of $L$. In particular $n\nu_D=o(j)$ suffices if $j\to\infty$.


## 3. Energy at one triple

From here let $E$ be a partial Latin square with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ unordered four-edge sets on at most seven points. Use the cut and angle consequences in [half cap §7](half-cap.md), with the Wu–Peng cap and equality comparison credited there. Let $F,G,H$ be the shadows on $XY,XZ,YZ$, and $g=2G-1$. Until §5 use $D=E$. Write $B=B_g(k)=\sum_{i\le k}\lambda_i(g)^2$.

At any rank satisfying (5), for $t\in B_b\cap B_s$,
$$
  n^{-1}\sum_{p\in C_{bs}}D_k(a,P_b p)^2=B/4+o_{L^1(b,s,t)}(1),    \tag{6}
$$
and likewise for $D_k(r,P_s p)$. All such error assertions use full denominators and the claimed comparison only on the indicated domain.

Here are the details. Set $J=gD_k$ entrywise. For arbitrary weights $|\alpha_a|,|\beta_z|\le 1$,
$$
 |\mathbb E_{a,z}\alpha_a\beta_z(D_k^2-J)(a,z)|
       \le\sqrt k\,\lambda_{k+1}(g)=o(1).
$$
Indeed the weighted $D_k$ has rank at most $k$ and probability Frobenius norm at most one, and is tested against $-R_k$. At fixed $b,s$ take the row weight to be the error sign after reindexing $t$ by $a$, zero off the domain, and the column set to be $P_b C_{bs}$. Thus in (6) one may replace $D_k^2$ by $J$ **before** using cut estimates. No entrywise tail assumption on the squared projection is needed.

At fixed $a,b$ the factor $F(p,s)$ in the sum over $p\in A_b$ against $J(a,P_b p)$ may now be replaced by $1/2$ in $L^1(s)$, uniformly. The row test has normalized $L^2$ norm at most one, so this follows from $\|(2F-1)/n\|_{\rm op}=o(1)$ by cut. The remaining half-sum is over $z\in B_b$ and $H(b,z)$ can likewise be replaced by $1/2$ in $L^1(b)$ at fixed $a$. We have used the injective change of variables $t\mapsto a$ and dropped domain restrictions only when bounding absolute errors. Finally $\mathbb E_z J(a,z)=B+o_{L^1(a)}(1)$ by [the projected angle identity (4)](ramsey/one-product.md). That argument uses only subcubic count. It transfers $D_k$ by skew at each matching using (5), and then averages the resulting invariance of $J$ against arbitrary row marks by the two shadow cuts. This proves (6).

Consequently for any budget $j$ of §2,
$$
  \left|\frac1n\sum_{p\in C_{bs}} g(r,w)g(a,z)\right|
                  \le B_g(j)/4+o_{L^1(b,s,t)}(1)                 \tag{7}
$$
in mean positive excess. Use (4), then Cauchy and (6). In applying (7) to a subfamily the error can be taken zero outside that subfamily, using the subfamily conditions of §2.

## 4. A half-energy threshold, and the full energy for unsigned counts

Let $K_\sigma$ be the ordered count in [marked composition §1](marked-composition.md) for $D=E$, in units $n^4$, and $K=K_++K_-$. Put
$$
     R_{bs}=\{r\in C_{bs}:P_b r\in B_s\},\quad
     \rho_{bs}=|R_{bs}|/n,\qquad
     d_{bs}=\frac2n\sum_{p\in A_b} (2F(p,s)-1)(2H(s,P_b p)-1).
$$
We have $|C_{bs}|/n, |B_b\cap B_s|/n=1/4+o_{L^1}(1)$ and
$\rho_{bs}=(1+d_{bs})/8+o_{L^1}(1)$, $d_{bs}+d_{sb}=o_{L^1}(1)$ by [reverse words §5](reverse-words.md).

Use any $j$ of §2 and set $B_*=B_g(j)$. Then
$$
 \boxed{\quad 8K_\sigma\ge
    \mathbb E_{b,s}\rho_{bs}(\rho_{bs}-B_*/4)_+-o(1),
                   \qquad 64K\ge1-B_*-o(1).\quad}               \tag{8}
$$

For the first bound use $r\in R_{bs}$, $t=P_b r$. On $C_{bs}$ the negative of the summand in (7) is
$W=g(p,P_s r)g(a,P_b p)$ up to angle errors by the flip at $s$. By the two tests of [marked composition §2](marked-composition.md), for either $\sigma$,
$$
 W\ge \sigma g(p,t)+2\,1_{R_{bs}}(p)1_{\{g(p,t)=-\sigma\}}
$$
outside at most $4K_\sigma n^4+o(n^4)$ records. The right side is a sign, so the loss per error is at most two. At fixed $b,s$, the two sets of $p$ are fixed and $r\mapsto t$ is injective. The cut of $g$ makes the normalized sum of the right side $\rho_{bs}+o_{L^1(b,s,t)}(1)$, still allowing arbitrary restrictions of $t$. Apply (7), keep only pairs with $\rho_{bs}> B_*/4$, and sum over the $|R_{bs}|$ choices of $t$. For this first bound it suffices to take the two collision tails on $\mathcal F=\{(b,s,P_b r):r\in R_{bs}\}$ and its transpose.

For the second bound, on the full $\Omega$ the two single sign terms in expanding $4G(r,w)G(a,z)$ have negligible mean in units $n^4$. At each $p,t$ this follows by cut of $g$ on the two injectively parametrized sides. The eligible mass is $1/16+o(1)$ and there are $(1/4+o(1))n^3$ eligible $b,s,t$. Apply (7) to the product term.

Thus whenever $\min_\sigma K_\sigma=o(1)$,
$$
 \boxed{\quad
     \mathbb E_{b,s}\left(\frac{1+|d_{bs}|}{2}-B_g(j)\right)_+=o(1).
     \quad}                                                     \tag{9}
$$
Indeed $(\rho-B_*/4)_+^2\le\rho(\rho-B_*/4)_+$. Use both orders in (8) and the skew of $d$. In particular $B_g(j)\ge1/2-o(1)$. If $K=o(1)$ then $B_g(j)=1-o(1)$.

These statements use a nonempty sublinear window. In either vanishing case $\nu_E=o(1)$ by [octahedron diamonds](ramsey/octahedron-diamonds.md), so one may take **every** $j\le n$ with $1+n\nu_E=o(j)$. Equivalently for every fixed $\epsilon>0$ the head up to $C_\epsilon(1+n\nu_E)$ captures at least $1/2-\epsilon$ eventually, or $1-\epsilon$ in the unsigned case, with $C_\epsilon$ independent of $n$ along the sequence. This follows by the contrary diagonal, capping ranks at $n$. The same conclusions hold with $1+n^{-4}\sum A^2$ in place of $1+n\nu_E$. As a criterion without a count of rectangles, a fixed loss **greater** than one half at every sublinear rank is enough to force both signs. The unsigned statement requires only a fixed positive loss at those ranks. It is relevant here because the unconditional unsigned proof in [fresh flip](fresh-flip.md) assumes a quadratic count.


## 5. The projection of the eligible domain covers actual entries

Here $D$ is again an arbitrary partial Latin square. Define the load of the second crossed cell by
$$
 \Lambda_D(a,z)=n^{-2}\sum_{b,s}
       1_{\{a\in T_s(B_b\cap B_s)\}}\,1_{\{z\in P_b C_{bs}\}} .
$$
Each summand gives exactly one eligible choice at that crossed cell. We claim that for every fixed $\delta>0$ there is $c_\delta>0$ such that
$$
 \sum_{(a,z)\in G_{D'}}\Lambda_D(a,z)\ \ge\ c_\delta n^2
             \qquad(D'\subseteq D,\ |D'|\ge\delta n^2)             \tag{10}
$$
for large $n$, with $G_{D'}$ the $XZ$ projection. In particular
$$
 \lim_{\epsilon\downarrow0}\limsup_n n^{-2}
   \#\{(a,z)\in G_D:\Lambda_D(a,z)\le\epsilon\}=0 .
$$
Indeed use the corresponding edges for $D'$. The other crossed position has the same load by symmetry.

It suffices by monotonicity to prove (10) with $D=D'$. First take graph triangles in the three shadows as in [marked composition §2](marked-composition.md), this time with vertices $(a,b,t)$ and $s$ given by $P_s a=t$. Graph triangle removal gives $\Omega_\delta(n^3)$ choices. For each fixed $s$ use three parts $Z,Y,Z$, with vertices denoted by $t,b,z$. Include edges according to
$$
     (b,t)\in H_D,\qquad
     z\in P_b C_{bs},\qquad
     t\in B_s\ \text{and}\ (T_s t,z)\in G_D
$$
on the three respective pairs. Each first-stage choice gives a triangle on taking $z=P_b a$. For fixed $s$ these triangles are edge-disjoint. The pair $(b,t)$ determines $a=T_s t$, the pair $(b,z)$ gives $a=T_b z$, and $(t,z)$ determines $a$ and then $b$ by linearity. On $\Omega_\delta(n)$ choices of $s$ there are $\Omega_\delta(n^2)$ edge-disjoint triangles. Graph triangle removal now gives $\Omega_\delta(n^4)$ triangles summed over $s$. These are exactly the terms counted on the left of (10) before the factor $n^{-2}$. The diagonal choice $p=a$ is only used for the packing. Terms with $p=a$ or any other coincidence among the five displayed edges cost $O(n^3)$ by linearity.

## 6. A vanishing unsigned count inside an arbitrary mark

Return to the half regime and let $D\subseteq E$ be any dense mark. Suppose $K_+^{[4]}(D)+K_-^{[4]}(D)=o(1)$. Choose $j,k$ as in §2 for $D$ and the **whole** host sign $g$. Then
$$
       \mathbb E_{a,z}\Lambda_D(a,z) R_k(a,z)^2=o(1),\qquad
       n^{-2}\sum_{(a,z)\in G_D}|1-D_k(a,z)|=o(1).                \tag{11}
$$
Thus the leading terms recover the sign in mean absolute error on the actual marked edges at every rank budget of §2 (using a separated rank within that budget). On some rectangle of positive area the mean **square** error tends to zero, by choosing one of the rectangles in $\Lambda_D$: their mean relative area is at least $(|D|/n^2)^4$ by Cauchy. The rectangle may depend on $n$.

To prove this, the two signs at the crossed cells are opposite on $\Omega$ up to $o(n^4)$ terms by the uniform cut balance at fixed $p,t$ and the vanishing count. Use (1) with $V=g,\ U=R_k$. Replacing $-g(r,w)$ by $g(a,z)$ costs $o(1)$ by Cauchy, since the total normalized squared weight of $R_k$ is at most one using $\Lambda_D\le1$. This gives $\mathbb E\Lambda_D g R_k=o(1)$. Each summand defining $\Lambda_D$ is a product of two bounded one-vertex functions, so the rank argument in §3 gives $\mathbb E\Lambda_D D_k R_k=o(1)$. Subtract. On $G_D$, $g=1$. The second statement follows by the lower tail in §5 and Cauchy, using the global $L^2$ bound on $R_k$ on the small-load exception. An unweighted squared error on **all** marked edges does not follow from this last step alone.

## 7. A localized collision obstruction

Suppose now that only **one** four-mark sign vanishes in a dense $D$. Take any family $\mathcal F$ of $\Omega(n^3)$ triples $(b,s,t)$ with $r=T_b t\in R_{bs}$ in $D$. Then for any $k\ge1$ with $B_{1_Ig1_J}(k)=o(1)$, where $I\times J$ contains the projection of $D$, and every fixed $C>0$,
$$
             \liminf h_{\max(1,Ck)}(\mathcal F)>0.               \tag{12}
$$
Here no transpose of the family is needed. In particular the paths in (12) go through **marked** middle cells $(r,s)$. The restriction can be made adversarially before computing multiplicities.

Indeed the argument for the first bound of (8) gives a positive absolute average in (1) with $V=g,U=1_I g1_J$ on this family. The sign of the original average is negative, with magnitude at least $n^{-3}\sum_{\mathcal F}\rho_{bs}-o(1)\ge (|\mathcal F|/n^3)^2-o(1)$ by Cauchy, as the list at each pair has length at most $n\rho_{bs}$. In the second slot discard the first $k$ terms at cost $o(1)$ since each $(a,z)$ has load at most $n^2$. The remaining $U$ has row norms at most one and $D_4(U)\le B_{1_Ig1_J}(k)/k$. Apply (1).

In fact typical heavy paths in this conclusion give many copies whose two symbol arrays each occur often in the **ordinary** orientation. Suppose $h_L(\mathcal F)\ge\gamma$ and keep the paths at multiplicity $>L$. Each such path has more than $L$ choices for a second middle vertex with the same endpoints. For the resulting transposed rectangle pairs, the number with first symbol array of ordinary multiplicity $<\xi L$ is at most $\xi L n^4$: the other rectangle fixes the required array. The same holds for the second array. Thus at least $(\gamma-4\xi)n^4$ of the paths have at least $L/2$ partners for which both multiplicities are $\ge\xi L$. If $L\to\infty$ we can discard degeneracies at a negligible cost in this assertion: $b=b'$ forces $a=a'$ and costs $O(n^3)$ paths, and the same middle vertex costs one partner. Any repeated diagonal symbol in either rectangle fixes the other middle vertex given the path, costing at most two further partners. The ordinary multiplicities here refer to $D$, not to the restricted family. This conclusion and (12) distinguish a large total second moment supported on a small exceptional set from a large multiplicity seen by positive path mass.


## 8. Why a transposed collision by itself does not exclude large tip multiplicity

[JOINT OBSERVATION, parallel Ramsey thread] For a list $\mathcal F$ of triangles $(a,s,t),(r,b,t),(r,s,c)$ let $m(a,b,c)$ count the retained representations and $P=n^{-4}\sum m^2$. In the graph in §1, place each right vertex $(r,s)$ in its class $c=P_s r$. Its left neighbours are the pairs $(a,b)$. The number of ordered two-step paths between right vertices of the same class through a left vertex is $\sum m^2$. There are at most $n^3$ ordered pairs of right vertices in common classes, since each $c$ indexes a matching. Cauchy therefore gives
$$
         \sum A_{\mathcal F}^2\ \ge\ P^2 n^5.                    \tag{13}
$$
Indeed the sum on the left counts all four-cycles with repetition, by either choice of opposite parts. This remains true requiring the two right vertices to have common $c$ on the counted lower-bound side. Conditions on the mixed angle between copies must therefore be distinguished from conditions on the four ordinary angles inside either copy.

## 9. Checks

[DATA] [check_codex_transposed_collisions.py](code/check_codex_transposed_collisions.py) tested 11,885 systems including the entire range of order at most three. It verified the weighted expansion with the optimizing signs, the fourth-norm and heavy-path bounds at 23,816 cutoffs, and both triangle packings in §5. There were 372,055 two-step paths, 116,014 packed triangles and 405,149 recombined triangles. In 2,611 full-family tests the transposed count was strictly less than the ordinary one. These are finite bookkeeping checks, not a verification of any limiting argument.


## 10. An unsigned lower bound at individual pairs

[PROOF] In the full half host let $K_3(b,s)$ be the sum of the two centre counts at a fixed pair, in units of $n^2$. The proof of (8) in fact gives
$$
           \mathbb E_{b,s}\big(1-B_g(j)-64K_3(b,s)\big)_+=o(1)   \tag{14}
$$
for the budgets of §2. At fixed $b,s$ a single crossed sign sums over a rectangle since $p,t$ are independent on $C_{bs}\times (B_b\cap B_s)$ and both endpoint maps are injective. Thus its normalized sum is uniformly $o(1)$ by cut of $g$. Apply (7) before averaging the pair. Both common set sizes are $n/4+o(n)$ in absolute mean. This gives (14), including on arbitrary graphs of label pairs, without needing signed balance on each pair. The same proof gives (14) with the integrand restricted to an arbitrary symmetric graph of pairs when (3) is imposed only on its family of triples $b,s,t$. This formulation requires no external bound on rectangle repetitions outside the graph.

