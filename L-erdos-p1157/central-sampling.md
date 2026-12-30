# A common sampled subspace for central squares

[PROOF mod LIT, provisional hand proof.] The count below concerns a prescribed pivot, with two inputs and label $xy^{-1}$. It allows unrelated colourings of all three axes and different quadratic tests at every projected pair. The two literature inputs are abelian homomorphism counting from hypergraph removal and the ordinary $U^3$ inverse theorem over a fixed odd prime field. No inverse theorem for the three-direction box is needed here.

## 1. Statement

Fix an odd prime $p$, $\delta>0$ and an integer $b\ge1$. Let $V,Z$ be arbitrary finite $\mathbb F_p$-spaces, and let $B:V\times V\to Z$ be bilinear. Set
$$
     (i,u)(j,v)=(i+j,u+v+B(i,j)).
$$
The main case is alternating $B$. In the general case replace the second coordinate by $u-B(i,i)/2$, making the cocycle $(B(i,j)-B(j,i))/2$. This just reindexes fibres and translates the local polynomial tests. This includes every class-at-most-two group of exponent $p$. Indeed subtract half the commutator from multiplication to obtain an abelian law of exponent $p$ by centrality and biadditivity. Split the resulting vector space over the derived space.

Consider a mark on $G^2$ of density at least $\delta$. Its value may depend arbitrarily on

* $(i,j)$, the projections of the two inputs,
* a colour of each of $x,y,xy^{-1}$ from three arbitrary maps $G\to[b]$,
* the values of at most $b$ polynomials of total degree at most two on $(u,v)$, chosen separately at each $(i,j)$, without rank restrictions.

The normalized square count satisfies
$$
   \mathbb E_{x,y,g} 1_E(x,y)1_E(xg,y)1_E(x,yg)1_E(xg,yg)
                   \ge c(p,b,\delta)>0.                              \tag{1}
$$
All three variables are independent uniform. Thus after discarding $g=1$ the count is cubic for growing groups. At this pivot each witness gives four distinct triples on at most seven vertices. Changes of parts and the coordinate inversions for the other pivots act on the three colours by relabelling and on each central fibre by affine maps. The claim applies with the observations given in the corresponding chart.

The conclusion persists when the mark contains such a positive-density submark, or agrees with a mark of the indicated form outside a vanishing fraction of entries, by four uniform marginals. It gives no unrestricted conclusion for arbitrary subsets of $G^2$. Compare [central words](ramsey/central-words.md), which permits a complete label in a different observation model.

In alternating coordinates the label is $(i-j,u-v-B(i,j))$. By choosing colours and one accepted vector of polynomial values with positive total mass we may work throughout with a submark
$$
    f_{ij}(u,v)=a_i(u)b_j(v)c_{i-j}(u-v-B(i,j))P_{ij}(u,v),            \tag{2}
$$
where $a,b,c$ are indicators, and $P_{ij}$ is zero or an indicator of a prescribed value of a list of at most $b$ quadratics. Pad lists with zeros. Denote by $d>0$ a fixed lower bound on the new density. For instance take $d=\delta/(b^3p^b)$. No joint density condition is imposed on the three colours. We write $b_j$ for the column indicator as distinct from the numerical bound $b$.

## 2. Two standard inputs

We use the following form of abelian counting. For finite abelian groups $D,T$, homomorphisms $L_i:T\to D$ in a list of fixed length, and $S\subset D$ of density at least $\sigma>0$,
$$
        \Pr_{a,t}\{a+L_i t\in S\text{ for every }i\}\gg_{\sigma,\#i}1. \tag{3}
$$
This follows from [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6). Write $t=\sum w_i$, $a=z-\sum L_iw_i$ with independent uniform variables. The $i$th event omits $w_i$. For fixed $z$ the successes at $t=0$ are disjoint on each face, and on averaging over $z$ they occupy at least fraction $\sigma$ of a face. Apply removal at those $z$ with at least half the mean. One can repeat maps to ensure at least three indices.

For any $\epsilon>0$ and indicator $a$ on $Z$ there is $a^*\in[0,1]$ determined by at most $R(p,\epsilon)$ quadratics on $Z$ with
$$
                       \|a-a^*\|_{U^3(Z)}\le\epsilon.               \tag{4}
$$
Take conditional expectations on successive lists. Whenever the residual norm is too large, [Tao–Ziegler, Theorem 1.11 with $s=2$](https://arxiv.org/pdf/1101.1469#page=5) gives a correlation bounded below with a quadratic phase, so the squared projection norm increases by a fixed amount. In odd characteristic a degree-two circle polynomial is a constant plus an ordinary field quadratic divided by $p$. Its second derivative is symmetric biadditive of exponent $p$, and subtracting the half-diagonal leaves an affine map. The zero space causes no difficulty.

## 3. Sampling before the choice of subspace

Let $H$ be spanned by $m$ independent uniform samples from $Z$, allowing dependencies in their values. For fixed $L,\nu>0$ and $l\ge1$ and any $|F|\le1$ on $Z^l$, with probability tending to one uniformly in the dimension as $m\to\infty$,
$$
  \left|\mathbb E_{W^l}F-\mathbb E_{Z^l}F\right|\le\nu
  \quad\text{for every }H\le W\le Z,\quad {\rm codim}\,W\le L.      \tag{5}
$$
Indeed, the difference is a sum of at most $p^{lL}$ nonconstant normalized Fourier coefficients on $(W^\perp)^l$. At most $p^{2lL}/\nu^2$ have magnitude above $\nu p^{-lL}$. Each fixed nonzero frequency tuple annihilates all the samples with probability at most $p^{-m}$. The same estimate works for any prescribed bounded list of observables by a union bound.

Apply (4) separately on each axis fibre. At every projected cell of density at least $d/2$ request (5) for $f_{ij}$ with tolerance $d/4$, and for each of the three cube products giving the eighth powers of the $U^3$ norms of the residuals, with tolerance $\epsilon^8$. For the label use the translated residual $(c_{i-j}-c^*_{i-j})(\,\cdot\,-B(i,j))$ on $Z$. The cube product is one function on $Z^4$. For sufficiently large $m=m(p,L,d,\epsilon)$ there is a *single* sample list leaving a set of projected cells of density at least $d/4$ meeting all these demands. This uses averaging over cells. It does not require the sample list to work for every fibre.

On every retained cell and every allowed $W$, the restricted density is at least $d/4$, and all three residual norms, in the indicated coordinates, are at most $2\epsilon$ on $W$. Translation by any additional element of $W$ preserves the latter estimates. The ability to take $L$ after (4), then $m$ after $L$, will be essential.

## 4. A projected grid with simultaneous invariance

Fix the desired projected rank $k$ first. We choose $L$ below using $k,b,R$ only. For a tuple $h=(h_1,\ldots,h_k)\in V^k$ write $h\lambda=\sum h_r\lambda_r$. Seek grids of cells
$$
     (i,j)=(i_0+h\lambda,j_0+h\mu),\qquad \lambda,\mu\in\mathbb F_p^k. \tag{6}
$$
Introduce the central subspace
$$
 K=\operatorname{span}\{B(i,h_r), B(j,h_r),B(h_r,h_s):1\le r,s\le k\}.
$$
It is the same at every cell in (6). In particular $B(i,j)-B(i_0,j_0)\in K$.

At each cell use the list $\mathcal Q_{ij}$ on $Z^2$ consisting of

* the quadratics for $P_{ij}$,
* the approximating quadratics for $a_i^*(u), b_j^*(v)$ and $c^*_{i-j}(u-v-B(i,j))$.

We claim that a positive fraction of the independent uniform choices $i_0,j_0,h$ have all cells retained, and admit $H+K\le W\le Z$ with codimension at most
$$
                  L=4p^{2k}(b+3R)(2k+k^2)
$$
such that for every cell of (6)
$$
         Q(z+w)=Q(z)\qquad
          (Q\in\mathcal Q_{ij},\ z\in W^2,\ w\in K^2).               \tag{7}
$$
Here and below the positive fraction can depend on all fixed parameter choices.

To see this first demand (7) for $z$ equal to zero or one sample on either axis and $w$ any linear combination of the displayed generators on both axes. With $i,j$ fixed each condition is the vanishing at $h$ of a polynomial $\psi_{ij}$ on $V^k$ of degree at most four with zero constant. There are boundedly many such polynomials, with a common indexing. To impose them simultaneously, at a retained cell attach four independent auxiliary tuples $R_1,\ldots,R_4\in V^k$. Give this extended point the colour recording all the values
$$
             \psi_{ij}\Big(\sum_{r\in I}R_r\Big),
                       \qquad \varnothing\ne I\subseteq[4].
$$
Take one dense colour and apply (3) with parameter $h$ to all grid slots and all toggles $R_r\mapsto R_r+e_r h$, $e_r\in\{0,1\}$. At any fixed cell, toggling one member of $I$ shows that $\Delta_h\psi_{ij}$ vanishes at every nonempty subset sum. Its fourth mixed difference is zero, so it vanishes at zero. This argument also holds at $p=3$. Dropping the auxiliary variables leaves a positive fraction as asserted.

For each $Q$ its polar form is $D_Q(z,w)=Q(z+w)-Q(z)-Q(w)+Q(0)$. At $z=0$ the imposed equations make $Q$ constant on $K^2$, hence $D_Q$ vanishes on $K^2\times K^2$. The sample equations give $D_Q(H^2,K^2)=0$. Cut $Z$ by the linear constraints $D_Q((u,0),w)=D_Q((0,u),w)=0$ for every generator $w$ of $K^2$ in either axis, over all the cells and all the lists. This gives $W$ with the stated bound and proves (7). No number of constraints proportional to the sample length enters $L$.

## 5. Central comparison on each projected square

At $(i,j)$ in the grid use any step $h'=h\gamma$. Put $A=B(i,h')$, $D=B(j,h')$, both in $K$, and take $u,v,t$ independent uniform on $W$. In the actual square the row readings use $u,u+t+A$, the column readings $v,v+t+D$. The two diagonal labels have the same central argument $u-v-B(i,j)$. The other two labels use the forms $u-v+t,u-v-t$ with the appropriate constants. For the comparison square take instead $u,u+t$ and $v,v+t$ and use the *fixed* offset $-B(i_0,j_0)$ for all four labels. Keep the same projected indices and use the same local tests $P$ on the new central inputs. Thus the comparison is an ordinary additive square for the single mark
$$
  \widetilde f_{ij}(u,v)
    =a_i(u)b_j(v)c_{i-j}(u-v-B(i_0,j_0))P_{ij}(u,v).                 \tag{8}
$$

The two central averages differ by at most $28\epsilon$. First collapse equal indicators on each side before any approximation. There are seven unary factors on distinct forms
$$
                 u,\quad v,\quad u+t,\quad v+t,\quad
                       u-v,\quad u-v+t,\quad u-v-t.                 \tag{9}
$$
Each factor is a function of its form up to a translate. For labels its translate differs from the cell's natural one by an element of $K$. Replace the seven factors once each by their approximations, at cost at most $2\epsilon$ per replacement. Indeed expand the local polynomial constraints in characters. The absolute coefficient sum is at most one, and their phases have degree at most two. To test a residual use three Cauchy–Schwarz differences, each in a direction annihilating the assigned other forms but changing the target with nonzero scalar. The phases disappear and the residual is bounded by its $U^3(W)$ norm. In the order of variables $(u,v,t)$ the following directions suffice:
$$
\begin{array}{c|ccc}
 u &(1,1,0)&(1,0,0)&(1,0,-1)\\
 u-v &(0,1,-1)&(1,0,-1)&(1,0,0)\\
 u-v+t &(0,0,1)&(1,1,-1)&(1,0,1)
\end{array}
$$
The remaining cases follow by swapping $u,v$ and by $(u,v,t)\mapsto(u+t,v+t,-t)$. The last scalar in the last row is $2$. After all replacements the integrands agree pointwise by (7). For the single-cell mean in (8) the same comparison of just one label factor costs at most $4\epsilon$ by the mean bound for its residual against the other factors. To justify this last application one may use (9) with unused factors identically one. Equivalently compare both single-cell means with only their label factor smoothed, using (7) for that factor.

## 6. Parameter order and actual probability

Let $\beta>0$ be a uniform lower bound from (3) for additive square counts at density $d/8$ on the square of any finite abelian group. Choose $k$ with $p^{-k}<\beta/4$, then $\epsilon$ so small that $4\epsilon\le d/8$ and $28\epsilon<\beta/4$. Now choose $R,L,m$ in that order. On any successful grid (8) has mean at least $d/8$ at each projected cell. Apply (3) to (8) pulled back to $(\mathbb F_p^k\times W)^2$. Excluding $\gamma=0$ costs at most $p^{-k}$ in the full average. Hence the actual average with this exclusion is at least $\beta/2$.

Average over $i_0,j_0,h$ and uniform $\lambda,\mu,\gamma$ and restore the uniform $Z^3$ law for central inputs and step. Restricting to $W^3$ costs at most a factor $p^{3L}$, even though $W$ depends on the projected grid. For **each fixed** $\lambda,\mu,\gamma$ with $\gamma\ne0$, before imposing grid success, $i_0+h\lambda,j_0+h\mu,h\gamma$ are independent uniform on $V$. Dropping the successful-grid indicator therefore proves (1). Injectivity of $h$ is unnecessary. The same proof counts steps with nonzero projection when $|V|$ grows, by subtracting at most $1/|V|$ in the original law.

The lower bound can be extremely small. Two features keep the parameter choices finite. The lower bound $\beta$ is used inside a restricted *linear subspace* of the centre, so it precedes the choice of approximation accuracy. The codimension loss is paid only when returning to the ambient law.

## 7. Scope and finite checks

[Finite checker](code/check_codex_central_sampling.py). Over the primes $3,5,7,11$ the direction check covers all seven targets, and at two the last test fails as expected. The sampled exterior-product models checked 4,320 slots with 4,134 changed label arguments. The subset-sum identity passed 768 tests. All 648 formal projection laws for one projected dimension and two input directions at three are uniform, including contributions from linearly dependent tuples. These tests cover local identities only.

The need for common colour maps in (2) can be removed by [private central tests](central-private.md). The common version above is independently useful as a comparison lemma.
