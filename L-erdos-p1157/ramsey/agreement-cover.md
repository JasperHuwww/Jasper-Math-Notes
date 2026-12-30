# An agreement cover and transfer of singular energy

[PROOF, provisional hand proof] The cover in §2 only uses the half regime of [half cap §7](../half-cap.md). Sections 3–6 add one missing-centre condition. They do not require a quadratic bound on configurations. A finite sampling argument keeps track of the order of the density parameters.

## 1. Statements

Use parts $X,Y,Z$ of size $n$, a partial Latin square $E$ with $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets on at most seven points. Use $F,G,H$ and $f,g,h$ for indicators and signs on $XY,XZ,YZ$. We use cut discrepancy $o(1)$ from density $1/2$ and the three angle flips, and write $P_b:A_b\to B_b$ for the matching at $b\in Y$ and $T_b$ for its inverse. Use triangles
$$
   (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $\mathcal T_{bs}$ for this list at $b,s$, $C_{bs}$ for the set of its $c$ coordinates and $\mu_{bs}=|C_{bs}|/n$. Each of $a,t,r,c$ separately determines the occurrence in this list by the partial bijections. Put
$$
 \begin{split}
 V_b(p,s)&=1_{A_b}(p)(f(p,s)+h(s,P_b p))/2,\\
 D_{bs}&=\{p:|V_b(p,s)|=1\},\\
 L(p,c)&=\mathbb E_{b,s}1_{D_{bs}}(p)1_{C_{bs}}(c).
 \end{split}
$$
In contrast to [missing energy §2](missing-energy.md), all $s$ are included. The following holds **without any centre assumption**:
$$
               \lim_{u\downarrow0}\limsup_n
                       \Pr_{p,c}\big(L(p,c)\le u\big)=0.          \tag{1}
$$
Thus almost all row-symbol pairs have many agreement tests in an iterated lower-tail sense. The assertion includes missing as well as occupied pairs, with no fixed uniform minimum asserted.

For any square sign matrix $A$, let
$$
 B_A(k)=\sum_{j\le k}\sigma_j(A/n)^2,\qquad T_A(k)=1-B_A(k),
$$
with decreasing singular values padded by zero. Write $K_-,Q_*$ for [missing paths §§1–2](../missing-paths.md). Assume
$$
                            K_-+|Q_*|=o(1).                       \tag{2}
$$
For **any** sequence of positive integer ranks $k=k_n$ we have
$$
 \boxed{\begin{split}
   T_g(k)=o(1)&\ \Longrightarrow\
       \lim_{J\to\infty}\limsup_n[T_f(Jk)+T_h(Jk)]=0,\\
   \min\{B_f(k),B_h(k)\}=o(1)&\ \Longrightarrow\ B_g(k)=o(1).
 \end{split}}                                                    \tag{3}
$$
The second implication uses the opposite-centre switch in §6. Read contrapositively, a positive lower bound at rank $k$ on $g$ forces a positive lower bound at the very same rank on **each** adjacent matrix. Here and below $J$ runs through positive integers. A useful bound proving the first implication is, for each fixed $0<u<1$ and any $j,k\ge1$,
$$
 \max\{\sqrt{T_f(j)},\sqrt{T_h(j)}\}
      \le 4\left(\sqrt{2u}+\frac{\sqrt{T_g(k)}+\sqrt{k/j}}{u}\right)
                 +o_u(1).                                       \tag{4}
$$
In particular all the mass in rank $n^{o(1)}$ on $g$ forces the same on **both** adjacent matrices. A positive amount in such rank forces a positive amount on each along the same subsequence. Neither statement identifies these alternatives.

## 2. A lower tail from real edges

For $P\subset X$, $C\subset Z$ of any fixed positive lower densities write
$$
       x_{bs}=2|P\cap D_{bs}|/|P|,\qquad
       y_{bs}=4|C\cap C_{bs}|/|C|.
$$
Both are in $[0,1]$ up to vanishing mean positive excess, and both have mean $1/2+o(1)$. Here are the details.

* For $x$, use $|A_b\cap P|=|P|/2+o_{L^1(b)}(n)$ and average $f(p,s)h(s,P_b p)$ over $s$ on real edges. Its mean absolute value **after** the $s$ average is $o(1)$ over real edges. Indeed each $p,z$ supports at most one edge and the inner products of $f(p,\cdot)$ and $h(\cdot,z)$ tend to zero in absolute mean by cut discrepancy.
* For $y$, $C_{bs}\subset B_s\setminus B_b$, whose intersection with $C$ has size $|C|/4+o_{L^1(b,s)}(n)$ by two applications of the cut bound. Apart from $o(n^3)$ choices overall, membership amounts to $c\in B_s\setminus B_b$ and $F(T_s c,b)=1$. Indeed the two real edges at $r=T_s c$ then force $H(s,P_b r)=1$ by the flip there. The flips at $t=P_b r$ and at $s$ give the other two holes. Each exceptional angle determines the candidate triangle by the specified occupied pair. The diagonal costs $O(n^2)$. For almost all real $(r,s,c)$ there are $n/4+o(n)$ choices of $b$ with $F(r,b)=1,H(b,c)=0$, by cut discrepancy and injectivity onto $(r,c)$. Summing over $c\in C$ gives the mean claim.

For every fixed $\rho>0$ there is $a_\rho>0$ such that for every sequence $|P|\ge\rho n$,
$$
                 \liminf_n\mathbb E_{bs} x_{bs}(1-x_{bs})
                                    \ge a_\rho.                  \tag{5}
$$
Otherwise choose a subsequence and sets with expectation tending to zero. Since $x\le2$ and the excess beyond one is negligible, almost every $x$ is close to zero or one in mean. Assign the corresponding sign $v_b(s)$, positive near one. Among edges $(p,b,z)$ with $p\in P$, the products $f(p,s)h(s,z)$ then disagree with $v_b(s)$ on only $o(n^3)$ edge-test pairs, by the degree estimate above. This is a positive-density edge family, contradicting [product columns §1, (1)](../product-columns.md) by Markov's inequality at a slowly vanishing tolerance. That proof uses the angle rule on shared endpoints and the parity of fifteen comparisons on a six-cycle. The uniformity over $P$ follows by choosing near minimizers at each $n$.

After clipping both variables to $[0,1]$ at negligible cost, use
$$
       x(1-x)\le xy+(1-x)(1-y),\qquad
       \mathbb E(1-x)(1-y)=\mathbb E xy+o(1).
$$
Hence for every fixed $\rho,\theta>0$,
$$
   \liminf_n\inf_{\substack{|P|\ge\rho n\\|C|\ge\theta n}}
          \mathbb E_{p\in P,c\in C} L(p,c)\ \ge\ a_\rho/16.       \tag{6}
$$
Crucially the lower bound is independent of $\theta$. Only the threshold for $n$ depends on both parameters.

If (1) fails, there is a fixed $0<\epsilon<1$ and a subsequence with at least $\epsilon n^2$ entries at most $u_n\to0$. For at least $\rho n$ columns, $\rho=\epsilon/2$, the set of such rows has size at least $\rho n$. Choose $0<\eta<\rho a_\rho/64$. Approximate $L$ by $L'$ averaging $q$ independent uniformly drawn rectangles in its definition. The expected squared $L^2$ error is at most $1/q$. Fix $q$ large enough, in terms of $\rho,\eta$, to have a realization with fewer than $\rho n/2$ columns of normalized $L^1$ error above $\eta$. At most $2^q$ different columns occur in $L'$. Thus a set $C$ of at least $\rho n/2^{q+1}$ good columns having the indicated small entries has a single approximating column. Take $P$ to be the small rows of one of them. The mean of $L$ on $P\times C$ is at most $u_n+2\eta/\rho$, contradicting (6). This proves (1).

The same proof interchanging the input parts gives the corresponding cover at $(z,a)$ on $Z\times X$, with the agreement set transported by $P_b$.


## 3. Averaging over a partial bijection

Use uniform-probability vector and matrix $L^2$ norms below. The nuclear and operator norms of an $n$ by $n$ kernel $A$ mean those of $A/n$ in ordinary matrix notation. Write
$$
     R_b^U(p,s)=\frac{1_{A_b}(p)}{n}
        \sum_{\mathcal T_{bs}} U(p,c) g(a,P_b p).
$$
We record two bounds for arbitrary real $U$, with $\operatorname{rank} U\le k$ in the second:
$$
       \|R_b^U\|_2\le\|U\|_2,\qquad
       \|R_b^U\|_*\le\sqrt{k}\,\|U\|_2.                          \tag{7}
$$
In the second estimate one may also multiply each column by any real scalar of magnitude at most one. For the first estimate use the distinct $c$ coordinates and Cauchy–Schwarz in the sum at each $p,s$. For the second, take an orthonormal basis $v_i$ of the row space of $U$ on $Z$ in uniform probability. Put $U(p,c)=\sum_{i\le k}u_i(p)v_i(c)$, with unused directions omitted. For fixed $b$ write $R_b^U(p,s)$ as an inner product of arrays on $(i,a)$, with counting measure in $i$ and uniform probability in $a$:
$$
   1_{A_b}(p)u_i(p)g(a,P_b p),\qquad
         1_{\{a\ {\rm used\ at}\ b,s\}}v_i(c_{bs}(a)).
$$
The mean squared norms of these arrays over $p$ and $s$ are at most $\|U\|_2^2$ and $k$ respectively. The second uses injectivity of $c_{bs}(a)$. The nuclear norm bound follows by factoring through the indicated Hilbert space and multiplying the Hilbert–Schmidt norms of the factors. In particular only the **first** input $U$ has been truncated. The other input may have full rank.

## 4. Recovering the adjacent signs

Assume (2). Write $W=g(p,c)g(a,P_b p)$ on each test $p\in A_b$. By [missing paths (2)](../missing-paths.md), up to $o(n^4)$ errors,
$$
 W=V_b(p,s)+g(p,t)\big(h(s,P_b p)-f(p,s)\big)/2.                 \tag{8}
$$
Consequently
$$
 \mathbb E_b\|R_b^g-\mu_{b\cdot} V_b\|_2^2=o(1),\qquad
               |D_{bs}|/n=2\mu_{bs}+o_{L^1(b,s)}(1),            \tag{9}
$$
where multiplication by $\mu$ is on columns. For the first assertion the angle and path errors cost $o(1)$ in normalized mean absolute error, hence also in mean square by boundedness. At each $b,s$, the average of $g(p,t)$ with normalization $1/n$ over the triangle list tends to zero in row $L^2$ uniformly, by cut discrepancy and injectivity in $t$. The second assertion follows from [reverse words §5](../reverse-words.md): the $11$ and $00$ sizes agree up to vanishing normalized mean error, and the $11$ choices give precisely the triangles up to discarded angles.

On averaging over **all** matchings one has
$$
   \|\mathbb E_b V_b-f/4\|_2=o(1),\qquad
   \|\mathbb E_b (P_b)_*V_b-h^\top/4\|_2=o(1),                    \tag{10}
$$
where the pushforward retains the $s$ coordinate and is zero off $B_b$. For the first, the term in $f$ uses degree concentration, and the other term is $\tfrac12\mathbb E_z G(p,z)h(s,z)=o_{L^2(p,s)}(1)$ by the cut bounds. Interchange $X,Z$ for the second.

Let $U$ be the first $k$ singular terms of $g$ in original scaling. Use the approximants $1_{\mu_{bs}\ge u}R_b^U(p,s)/\mu_{bs}$ interpreted as zero on discarded columns. Their nuclear norms are at most $\sqrt k/u$ and their common root mean squared distance from $V_b$ is at most
$$
                    \sqrt{2u}+\sqrt{T_g(k)}/u+o_u(1).
$$
Indeed use (9) on both parts, and (7) for $g-U$ on retained columns. Average, with or without the pushforward, using convexity of the nuclear norm. A kernel of nuclear norm $D$ has $L^2$ distance at most $D/\sqrt j$ to rank $j$, by summing the squares of its remaining singular values. Apply (10) to obtain (4). In particular no inverse triangle density is used without a cutoff.

## 5. Detecting a nonvanishing head

Suppose $B_f(k)+B_h(k)=o(1)$ but, on a subsequence, $B_g(k)\ge\beta>0$. For fixed $C\ge1$ the same vanishing holds at $Ck$ by monotonicity of the singular values. We can choose $l\ge k$ with
$$
       B_f(l)+B_h(l)=o(1),\qquad \sqrt l\,\sigma_{l+1}(g/n)=o(1).
                                                                    \tag{11}
$$
Indeed allow $k,2k,\ldots,2^q k$ with $q$ increasing sufficiently slowly for vanishing on the adjacent signs. The sum of $l\sigma_{l+1}^2$ over these scales is at most two by using successive disjoint blocks ending at $l$, with the first block starting at one. Take the smallest value of this product. Padding handles the top endpoint.

Take $U$ to be the first $l$ terms of $g$. Consider the real number
$$
                  I=\mathbb E_b\langle V_b,R_b^U\rangle .
$$
We have $I=o(1)$. Indeed at fixed $J$ split $f,h^\top$ after $Jl$ singular terms before forming $V_b$. The head pieces give $o(1)$ by the first bound of (7) and (11), since restriction or partial relabelling of rows cannot increase the norms. The residual piece of $V_b$ has operator norm at most $1/\sqrt{Jl}$ by the square sums and the factor $1/2$. Against (7) it costs at most $1/\sqrt J$. Send $J$ to infinity.

On the other hand, (8) gives $V_b(p,s)W=1_{D_{bs}}(p)$ on all but $o(n^4)$ tests. Since $|U(p,c)|$ has squared mean at most one in the $n^{-4}$ counting measure by injectivity at $b,s$, Cauchy–Schwarz allows the replacement also for this unbounded test. It gives
$$
            I=\mathbb E_{p,c}L(p,c)U(p,c)g(p,c)+o(1)
             =\mathbb E_{p,c}L(p,c)U(p,c)^2+o(1).                \tag{12}
$$
For the second equality, $L$ is an **average of rectangles**. Restricting $U$ to each rectangle has nuclear norm at most $\sqrt l$ by rank and $L^2$ norm. Pair against $g-U$ using (11). Thus no pointwise nonnegativity of the product $Ug$ is assumed.

Finally $\langle U,g\rangle=\|U\|_2^2\ge\beta$. For any $u>0$ this gives
$$
     \beta\le \Pr(L\le u)^{1/2}
                      +u^{-1/2}\big(\mathbb E LU^2\big)^{1/2}.
$$
By (1) choose fixed $u$ so the first term has upper limit below $\beta/2$. This contradicts (12) and proves the version assuming the sum of the two heads vanishes. No uniform integrability of the approximating matrices is needed.

## 6. Either adjacent matrix suffices

Use the switch discovered in [p1157 §12.184, opposite centres §2](../opposite-centres.md). Its role here is to cancel the mixed quadrants **after a one-sided singular truncation**. The switch identity below uses neither (2) nor any centre hypothesis.

Write $\int$ for the sum over triangles and $p\in A_b$ divided by $n^4$. On that space write $z=P_b p$, $I=F(p,s)$, $J=H(s,z)$, $g_1=g(p,c)$, $g_2=g(a,z)$ and similarly $U_1,U_2$. Keep the leading $l$ terms $U$ of $g$ with $\sqrt l\,\sigma_{l+1}(g/n)=o(1)$. For any quadrant $ij$,
$$
       \int_{ij} U_1 g_2
            =\int_{ij} U_1 U_2+o(1)
            =\int_{ij} g_1 U_2+o(1).                            \tag{13}
$$
Indeed at fixed $b,s$ we have a rectangle of test rows and triangle indices. Both coordinate pairs $(p,c)$ and $(a,z)$ are obtained by **separate injective** relabellings on this rectangle, allowing transpose. Thus each replacement costs at most $\sqrt l\,\sigma_{l+1}(g/n)$ in the $n^{-2}$ normalization per rectangle, by nuclear versus operator norm. We never need to put two unbounded factors on an exceptional set.

Pair the original triangle with its opposite at the same two labels:
$$
      (a,s,t),(r,b,t),(r,s,c),\qquad
      (k,b,u),(i,s,u),(i,b,w).
$$
A $10$ test $p=i$ on the first gives the second by $u=P_s i$, $w=P_b i$, $k=T_b u$. Indeed $H(s,w)=0$ forces $H(b,u)=1$ by the flip at $i$, and the flips at $u,b$ give the other holes $F(k,s)=G(k,w)=0$. This accounts for all $10$ tests except $o(n^4)$: each failure determines an angle of two real edges, the occupied cross determines the remaining edge when needed, and the original triangle costs at most $n$ choices after fixing the labels. Conversely a $01$ test $a$ on the second triangle recovers the first via $t=P_s a$, $r=T_b t$, $c=P_s r$. The flip at $t$ gives $F(r,s)=1$ from $F(a,b)=0$, then the flips at $r,s$ give the other holes, with the same error count. Thus the two types are in bijection up to negligible exceptions. On these pairs $g(i,c)=g(k,t)$ up to $o(n^4)$ errors by the flips at $s,b$ through $-g(r,u)$, as in opposite centres (6).

In (13) use the last expression for $10$. The switch preserves the **unbounded** factor $U(a,w)$ exactly and switches only the bounded sign. Consequently
$$
          \int_{10}U_1g_2=\int_{10}g_1U_2+o(1)
                         =\int_{01} U_1g_2+o(1).                 \tag{14}
$$
Cauchy–Schwarz bounds the errors since each single $U_i$ has squared integral at most one. Notice that an unrestricted entrywise mark could not have been switched by (13).

Now $V_b$ is the average of $f(p,s)$ and $h(s,z)$ on the test domain. These two signs agree on $11,00$ and are opposite on the other two quadrants. By (14),
$$
       \mathbb E_b\langle V_b,R_b^U\rangle
            =\int f(p,s)U_1g_2+o(1)=\int h(s,z)U_1g_2+o(1).     \tag{15}
$$
If the minimum in (3) vanishes, restrict to a subsequence on which the same adjacent matrix has vanishing head. Choose $l$ by the argument of (11) using only this matrix. The argument after (11) gives $o(1)$ for its individual pairing in (15), and (12) gives the same contradiction as before under (2). This proves the full (3).

## 7. A squared difference on the double missing quadrant

Suppose only $\min(K_+,K_-)=o(1)$, with arbitrary $Q_*$. Then
$$
  \boxed{\quad
     \mathbb E_b\langle V_b,R_b^U\rangle
                       =\tfrac12\int_{00}(U_1-U_2)^2+o(1).
       \quad}                                                     \tag{16}
$$
To check the diagonal terms, for each $i=1,2$,
$$
              \int_{11}U_i^2=\int_{00}U_i^2+o(1).
$$
First replace $U_i^2$ by $U_i g_i$ on either rectangle as in (12). For $i=1$ the difference is the pairing of $Ug$ (entrywise) with the kernel
$$
         \mathbb E_b\mathbb E_s V_b(p,s)1_{C_{bs}}(c).
$$
At each fixed $b$ the operator norm of $V_b$ tends uniformly to zero by the cut bounds on $f,h$ and the partial row relabelling. The indicator kernel in $s,c$ has $L^2$ norm at most one. Thus the displayed kernel tends to zero in $L^2$, which suffices since $\|Ug\|_2\le1$. For $i=2$ push forward the rows and use the $a$ list. This proof also shows that both the $11$ and $00$ covers equal $L/2+o_{L^2}(1)$, where the subscript refers to the difference kernels. Both satisfy (1).

On $11$ we have $g_1=g_2$ up to $o(n^4)$ errors by [centre split (3)](../centre-split.md) and the flip at $b$, taking the sign of smaller count. Therefore
$$
       \int_{11} U_1g_2
          =\tfrac12\int_{11}(U_1^2+U_2^2)+o(1)
          =\tfrac12\int_{00}(U_1^2+U_2^2)+o(1),
$$
using (13) before exchanging positions and the diagonal replacements. Subtract the $00$ term of (13) to obtain (16). Equivalently $\int_{11}(U_1-U_2)^2=o(1)$ by (13). If just one adjacent matrix has negligible head at $l$, (15) forces this equality on **both** agreement quadrants. This consequence does not presume small path error on $00$. In particular it leaves open a macroscopic part of $g$ whose leading component obeys equality there while the full sign need not.

[JOINT, conditional] At $N=O(n^2)$ and $D_4M=o(1)$ a vanishing missing bit would force, by [fibre descent §5](../fibre-descent.md), a fixed amount of squared mass at a common rank $n^{o(1)}$ on $g$, and hence by (3) on **all three** signs. The occupied bit has the lower bound of [centre split (1)](../centre-split.md). Thus under these two extra hypotheses, negligible mass at rank $n^\alpha$ on any one of the three signs for some fixed $\alpha>0$ suffices for positive lower limits at both bits. This is separate from the $o(n^3)$-count transfer in (3) and from the bounded-scale tail in [missing energy](missing-energy.md). Neither the general two-sign claim nor a strict half gap is proved.


[DATA] [check_agreement_cover.py](check_agreement_cover.py) tested 342 truncations on 114 boards, 2,052 factorizations, 164,160 rectangular bounds and 26,595 records with the error terms retained. Of 2,144 opposite pairs, 55 sign switches failed, all with failed angles. The 216 unmatched $10$ and 210 unmatched $01$ tests were checked for the corresponding failed extensions. The calculation does not assume the boards satisfy a limiting angle law.

