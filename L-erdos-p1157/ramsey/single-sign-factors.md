# Finite additive factors from one vanishing centre sign

[JOINT PROOF, provisional hand proof] The argument uses [centre split §2](../centre-split.md), [moving glue §§1,3](moving-glue.md), the cut approximation in [step transfer §2](step-transfer.md) and the limiting coordinate argument of [commuting residuals §§3–4](commuting-residuals.md). The latter previously used an unsigned restriction to a square of labels. We obtain commutation on the compact part of a separated outer spectral projection under **one** vanishing centre sign on the full host.

## 1. Statement

Use $|E|/n^2\to1/2$, $N=o(n^3)$ and $K_\sigma^Y=o(1)$ for either one fixed sign, as in centre split. Write $P_b:A_b\to B_b$ for the matching at $b$, $T_b=P_b^{-1}$. On $X\times Z$ let $D$ be the leading projection of $g=2G-1$ at entry scale through a moving rank $l$, with $\sqrt l\,\sigma_{l+1}(g/n)=o(1)$. Write $J=Dg$ entrywise, $\beta=\mathbb E J=B_g(l)$. No small-score hypothesis is needed here.

After a subsequence take $0\le L\le1$ with
$$
          \|J-L\|_\square=o(1)
$$
approximable in normalized $L^2$ to each fixed tolerance by rectangular steps of bounded complexity. Such $L$ exists by [commuting residuals §2](commuting-residuals.md), (4) applied to $1-J$ and then complemented. That construction only uses the two separate rank versus residual bounds on rectangles, which hold without an unsigned hypothesis.

In normalized mean square with full denominators $n^3,n^4$ respectively,
$$
 \begin{split}
 L(x,P_b y)&=L(y,P_b x)+o(1) &&(x,y\in A_b),\\
 L(T_b t,P_s p)&=L(T_s t,P_b p)+o(1)
       &&(t\in B_b\cap B_s,\ p\in A_b\cap A_s).                   \tag{1}
 \end{split}
$$
This conclusion does not claim that the second identity holds for $J$ itself or that the original sign has the negative version on that full domain.

Consequently, if $\liminf\|J-\beta\|_\square>0$, there are, along a further subsequence, balanced binary signs on the three vertex sets with
$$
                 a(x)b(y)c(z)=1
        \qquad\text{on all but }o(n^2)\text{ edges of }E.          \tag{2}
$$
Balanced means both fibres have size $(1/2+o(1))n$. More generally a sequence of finite elementary abelian factors describes $L$ to any fixed squared tolerance, as made precise in §5. In particular if (2) is impossible on any subsequence then
$$
 \sup_{I\subset X,\ C\subset Z}
   \left|\mathbb E_{x,z}1_I(x)1_C(z)D(x,z)^2
            -\frac{|I||C|}{n^2}\beta\right|=o(1).                \tag{3}
$$
Indeed $D^2-J$ has cut norm at most $\sqrt l\,\sigma_{l+1}(g/n)$. We make no assertion that (2) by itself violates the half assumptions.

## 2. A restricted second identity

Use the following three sets of rows for an ordered pair $b,s$,
$$
 U_{bs}=A_b\cap A_s,\qquad
 R_{bs}=\{i\in A_b:P_b i\in B_s\},\qquad V_{bs}=U_{bs}\cap R_{bs}.
$$
Write $a_i=T_sP_b i$ on $R_{bs}$. For a kernel $M$ put
$$
           \Delta_M(i,p)=M(i,P_s p)-M(a_i,P_b p),
                 \quad i\in R_{bs},\ p\in U_{bs}.
$$
We first prove $\Delta_L=o(1)$ on $V_{bs}^2$. If $i\in V_{bs}$ then
$$
                    (a_i,s,P_b i),\ (i,b,P_b i),\ (i,s,P_s i)
$$
is a triangle with all three outer pairs missing, outside $o(n^3)$ triples $b,s,i$. This follows from the flips at $P_b i,s,i$ and discarding the diagonal. For $p\in V_{bs}$ both incident bits of this probe are one. Therefore the two baseline tests of [centre split (3)](../centre-split.md) imply $g(p,P_s i)=g(a_i,P_b p)$ apart from $o(n^4)$ choices. The two possible signs of $g(p,P_b i)$ are covered because the second test uses its opposite by the flip at $b$. Flip on $s$ to get
$$
           g(i,P_s p)+g(a_i,P_b p)=o(1)
                    \quad(i,p\in V_{bs})                         \tag{4}
$$
in mean square. This is the only use of centre vanishing.

Replace $g$ by $D$ in (4). At fixed $b,s$ both evaluations are restrictions along separate injections in the two free variables. The sum for $D$ has rank at most $2l$ and bounded normalized Frobenius norm. Pair against the sum for $g$ and subtract the two tails by nuclear versus operator norm, at cost $O(\sqrt l\,\sigma_{l+1}(g/n))$. This proves (4) for $D$. Hence $\Delta_J$ tends to zero in absolute mean on $V_{bs}^2$ by Cauchy. The same argument for the ordinary flip at $b$ gives the first identity in (1) for $J$ in absolute mean.

To pass to $L$, test $\Delta_J$ against $\Delta_L$. Replacing $J$ by $L$ makes a vanishing difference. Indeed replace the test by a bounded step approximation at fixed tolerance, at cost $O(\text{tolerance})$ by Cauchy and separate injections. Each term remaining at fixed $b,s$ is a bounded sum of rectangle tests against $J-L$ because the row and column restrictions to $V_{bs}$ are separate. Take limits and then decrease the tolerance. This proves $\Delta_L=o(1)$ in mean square on $V_{bs}^2$. The identical test for the ordinary flip proves the first line of (1).

## 3. Coverage and distances

For every moving $C\subseteq X$ with $\liminf |C|/n>0$ we have
$$
     \lim_{\delta\downarrow0}\limsup_n
           \Pr_{b,s}\{|V_{bs}\cap C|\le\delta n\}=0.             \tag{5}
$$
Indeed suppose a positive density of pairs $b,s$ forms a contrary set $\mathcal D$ with uniformly $o(n)$ such rows. On the table $(p,b)\mapsto P_b p$ restrict $p$ to $C$ and use the masks $F(p,s),1_{\mathcal D}(b,s)$. Before the test of $H(s,P_b p)$ the mass divided by $n^3$ is $(|C|/n)(|\mathcal D|/n^2)/4+o(1)$ by two applications of the cut of $F$. The contribution at $H=1$ tends to zero. This contradicts [moving glue §3](moving-glue.md) on the $YZ$ shadow. The direction of that lemma is important here.

Give $X$ the pseudometric $d_X$ of normalized $L^1$ distances between rows of $L$, and $Z$ the corresponding column distance $d_Z$. By the first line of (1),
$$
      d_X(x,y)=d_Z(P_b x,P_b y)+o(1)
                     \qquad(x,y\in A_b)                          \tag{6}
$$
in mean absolute error with denominator $n^3$. Restrict the row distance to $B_b$ with twice its full-denominator weight using the cut of $H$ at fixed $x,y$. The flips on both rows convert this to twice the restricted column distance on $A_b$. Remove that restriction by cut of $F$ at each fixed pair of columns after changing variables by $P_b$. This is the distance calculation of [local centres §3](../local-centres.md). Its inverse version follows by reindexing at fixed $b$. In particular
$$
 \begin{split}
 d_X(a_i,a_{i'})&=d_X(i,i')+o(1) &&(i,i'\in R_{bs}),\\
 d_Z(P_b p,P_b p')+d_Z(P_s p,P_s p')&=2d_X(p,p')+o(1)
                                      &&(p,p'\in U_{bs})
 \end{split}                                                       \tag{7}
$$
in full mean over the four indices. The first uses two applications of (6), the second after changing variables to $P_b i,P_b i'$ at fixed $b$.

For each fixed $\epsilon>0$ there is a partition of $X$ into boundedly many cells of $d_X$ diameter at most $\epsilon$ and a remainder of size at most $\epsilon n$. Use a step approximation in squared norm at tolerance sufficiently small compared with $\epsilon$ and discard rows of $L^1$ error above $\epsilon/2$. Negligibly sized cells may be added to the remainder along a subsequence with convergent cell masses. Thus, for fixed $\epsilon$, all cells used below have positive limiting size. The statement of (5) applies simultaneously to this finite list.

## 4. Extending one variable at a time

For $i\in R_{bs}$ put
$$
                   u_i=n^{-1}\sum_{p\in V_{bs}}|\Delta_L(i,p)|.
$$
For $i,i'\in R_{bs}$, injectivity gives
$$
             |u_i-u_{i'}|\le d_X(i,i')+d_X(a_i,a_{i'}).
$$
On $V_{bs}$ the full mean of $u_i$ tends to zero. For any fixed $\delta>0$ first exclude pairs for which some retained cell of §3 has fewer than $\delta n$ representatives in $V_{bs}$. For each $i$ in a retained cell average the above inequality over $i'$ in these representatives. Its bound is $2\epsilon$ plus the averaged error of (7). The latter contributes $o(1)/\delta$ in full mean. The averaged $u_{i'}$ contributes at most $o(1)/\delta$ as well, since an $i'$ can be used by at most $n$ choices of $i$. The remainder costs at most $\epsilon+o(1)$. Send $n\to\infty$ at fixed $\epsilon,\delta$, then $\delta\downarrow0$ using (5), then $\epsilon\downarrow0$. This proves vanishing of the mean on $R_{bs}\times V_{bs}$.

Now put $v_p=n^{-1}\sum_{i\in R_{bs}}|\Delta_L(i,p)|$. Its modulus of variation on $U_{bs}$ is bounded by the sum of column distances in (7), since $i\mapsto a_i$ is injective. The same argument extends $p$ from $V_{bs}$ to $U_{bs}$. This proves (1) by $t=P_b i$ and boundedness. The order of extension avoids any need for a quantitative relation between the covering number and the density supplied by moving glue.

## 5. Elementary abelian actions

Apply [commuting residuals §§3–4](commuting-residuals.md) with both identities for $L$ on the entire label set. Here are the details of the specialization. In a singular expansion of $L$ keep a fixed initial segment of the positive limiting singular values, ending after a whole equal-value block. These segments give arbitrarily good squared approximation in the iterated limit by the step hypothesis. Each fixed left or right singular coordinate is uniformly bounded by the reciprocal of its singular value. At a uniform matching the limiting joint law of these coordinate lists has the two fixed unrestricted marginals almost surely by the cuts. The mixture of the joint laws is the product by the cut on $G$. One takes a limit of the random empirical measures on the matching, simultaneously over the countable coordinates.

By the first line of (1), the kernel on two independent samples from almost every such joint law is self-adjoint. For this statement first test finite singular expansions, use bounded cross loads to control the omitted terms, then take the squared approximation limit. Its left and right singular spans at each positive singular value coincide by squaring the operator. On each block the coordinate lists on every such matching are related almost surely by an orthogonal symmetric map $O$. The second line of (1) implies $O O'=O'O$ almost surely for two independent matching draws. Indeed the common row and column domains have the original coordinate laws in the limit with weights $1/4$ each, by two cuts on each axis tested against arbitrary fixed bounded continuous coordinate functions. The two evaluations in (1) become the sums of $q^\top OO'p$ and $q^\top O'Op$ weighted by the singular values over the blocks, with independent row and column vectors $p,q$. Taking the coefficients in these orthonormal systems gives commutation.

On any fixed segment the support consists of commuting symmetric orthogonal maps by continuity. They are simultaneously diagonalizable and hence form a finite list. For almost every input point the image law is the opposite marginal, by disintegrating the product mixture. Thus this marginal is atomic with finite support. Its atoms are uniform since the maps preserve both measures and the image of any atom has the opposite marginal law. Identify the two finite supports by one map in the list. The induced permutations now generate an abelian group of exponent two acting transitively. Its faithful image acts regularly since a point stabilizer fixes every translate. Identify the supports with that group $D_0$. The matching translations are uniform by the mixture law. The truncated kernel is invariant under the angular swap of each matching, hence after identification is a function of $x+z$ on these finite coordinate sets. For example apply the swap at translation zero and then at each translation. The composition gives every simultaneous translation.

In finite hosts round coordinates to the nearest atoms. The original matching sends the two rounded types into the graph of one of the allowed translations with $o(n^2)$ total failures by convergence of the matching laws. Assign each label a minimizing translation, using the induced permutation on atoms. The assignments are asymptotically uniform by the cut of $G$ on type rectangles. Thus for each fixed tolerance, after extraction there are fixed $d$ and asymptotically uniform maps $u:X\to\mathbb F_2^d$, $v:Y\to\mathbb F_2^d$, $w:Z\to\mathbb F_2^d$ with $u(x)+v(y)+w(z)=0$ apart from $o(n^2)$ edges, for which $L$ is within that tolerance in normalized $L^2$ of a function of $u(x)+w(z)$. No growing-dimensional error estimate is claimed. Nonvanishing cut deviation from the mean forces a nonconstant segment and thus $d\ge1$. A nontrivial character gives (2).

[DATA] [Finite checks](check_single_sign_factors.py), seed 575. On 114 boards the script checks 49,781 restricted swaps including the actual flip and comparison failures, 4,560 projection norm inequalities and 129,582 separate-axis distance bounds. It enumerates the regular commuting families through order six using the fixed-point-free involutions for nonidentity elements, and 194 reduced binary tables on elementary abelian groups of orders two, four and eight. A cyclic order-three table with $P_b i=b-i$ and $A(i,z)=1_{\{i=z\}}$ satisfies the first symmetry but fails 36 of the second swaps. This is a finite table obstruction to using the first symmetry alone. These checks do not establish the compactness or host claims.
