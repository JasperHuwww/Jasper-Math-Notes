# Angularly invariant supports meet every rectangle

[Provisional hand proof] The sign chain and its last insertion are [three-input paths §§2–3](ramsey/three-input-paths.md). We localize the actual path count using the matched coordinates of an invariant kernel. The compactness argument is related to [angular factor §3](ramsey/angular-factor.md). It requires neither an affine atom nor a finite host quotient.

## 1. Statement

Let $E\subset X\times Y\times Z$ be partial Latin with $|E|=(1/2+o(1))n^2$ and $N=o(n^3)$ as in [reverse words](reverse-words.md). Use $M_t x=i$, $T_i t=x$, $P_i x=t$ at an actual cell $(x,i,t)$, and
$$
     \theta_t(x,i)=(T_i t,M_t x),\qquad
                   A=n^{-1}\sum_t\theta_t^*
$$
with pullbacks zero off their domains. Let $S\subseteq Y$ have density at least a fixed $\rho>0$. Use **all** triangles of [local discrepancy §1](local-discrepancy.md) with $b,s\in S$, with unmasked discrepancy
$$
 W(p,s)=n^{-2}\sum_{\tau:\ s\ {\rm fixed}}1_{\{p\in U_\tau\}},
 \qquad
 U_\tau=\{p\in A_b:g(p,c)\ne g(a,P_b p)\}.
$$

Let $L$ be an arbitrary indicator on $X\times Y$ satisfying
$$
 \mathbb E W(1-L)=o(1),\qquad
 \mathbb E_{x,i,t:\ \mathrm{defined}}
             |L(x,i)-L(\theta_t(x,i))|=o(1).                      \tag{1}
$$
All expectations with restrictions use the full denominator. Then for each fixed $\gamma>0$,
$$
  \boxed{\quad\liminf_n
     \inf_{|D|,|B|\ge\gamma n}\mathbb E_{x,i}1_D(x)1_B(i)L(x,i)>0.\quad}
                                                                    \tag{2}
$$
No rate beyond $N=o(n^3)$ is needed. The analogous statement holds after exchanging $X,Z$. The proof will not require $K(S)=o(1)$. For the spectral application in §6 that assumption supplies both active tests.

A contrary rectangle can be taken to have $B\subseteq S$. Indeed at each $t$ the image of its defined part contains $M_t^{-1}B\times(M_t D\cap S)$. The first factor has size $(|B|/2)+o(n)$ in absolute mean by the cut of $H$, and the second has mean $n^{-1}\sum_{x\in D,i\in S} F(x,i)=|D||S|/(2n)+o(n)$. Thus both are large at a positive proportion of $t$. By (1) and injectivity the average mass of $L$ in the image is negligible. Select one image and restrict the second factor as indicated, decreasing the fixed minimum size if necessary.

## 2. A compact kernel and its coordinates

Work along a contrary subsequence with $B\subseteq S$. By [step transfer (4)](ramsey/step-transfer.md) extract $0\le K\le1$ with $\|K-L\|_\square=o(1)$ and with approximation in probability $L^2$ to each fixed tolerance by rectangular steps of bounded complexity. Then
$$
  \langle K,AK\rangle
      =\langle K,AL\rangle+o(1)
      =\tfrac14\langle K,L\rangle+o(1)
      =\tfrac14\|K\|_2^2+o(1).
$$
The first and last replacements follow by cut contraction under $A$ and step testing. The middle identity uses $AL=L A1+o_{L^1}(1)$ and $A1=1/4+o_{L^1}(1)$ by the shadow cuts. Expanding the square therefore gives
$$
 n^{-3}\sum_{t}\sum_{(x,i,t),(x',i',t)\in E}
                 |K(x,i')-K(x',i)|^2=o(1).                       \tag{3}
$$

Take a singular expansion $K(x,i)=\sum_j \sigma_{j,n} u_{j,n}(x)v_{j,n}(i)$ in probability norm. Extract limits $\sigma_j$ and keep the indices $J$ with $\sigma_j>0$. Their tails capture the kernel in the following precise sense. After the first $m$ retained indices, the limsup of the squared error is at most $\sum_{j\in J,\ j>m}\sigma_j^2$, tending to zero. This follows by the uniform rank approximation at each tolerance and convergence at fixed rank. If $J$ is empty then $\int L=o(1)$, already impossible by [three-input paths (1)](ramsey/three-input-paths.md).

Each retained coordinate is eventually bounded by $2/\sigma_j$ by its singular equation and $|K|\le1$. Use compact product coordinate spaces with these bounds, assigning arbitrary bounded coordinates where a given finite-order index is not yet available or has singular value below $\sigma_j/2$. This convention affects no fixed initial segment eventually. Write $u(x),v(i)$ for the resulting vectors. Use, for example, the metric
$$
       d(u,u')^2=\sum_{j\in J} 2^{-j}\sigma_j^2|u_j-u'_j|^2
$$
on either side, with the same weights on equal-singular-value blocks if rotations are to be used. More explicitly take weight $2^{-\max I}\sigma_j^2$ for all $j$ in a maximal block $I$ of equal $\sigma_j$. These blocks are finite and the new weights still have uniformly negligible tails on the product boxes.

Pass to limits of the laws of $(u(x),1_D(x))$ and $(v(i),1_B(i))$ at uniform vertices. Denote the vector marginals by $\mu,\nu$. Their coordinate systems are orthonormal in probability $L^2$. The limiting kernel
$$
                k(u,v)=\sum_{j\in J}\sigma_j u_jv_j
$$
exists in $L^2(\mu\times\nu)$ and is in $[0,1]$ almost everywhere, by the finite truncations and the tail bound. At independently sampled vertices we can pair $K$ against any bounded continuous test in the vectors and marks and pass to $k$. The same is true on rectangles defined by continuity sets, using the product marginal laws. In particular there are measurable sets $D_*,B_*$ of positive marginal measure with
$$
 k=0\quad\text{a.e. on }D_*\times B_* .                            \tag{4}
$$
Take the sets where the limiting conditional probabilities of the two marks given their own vectors are positive. Indeed the integral with the product of those probabilities vanishes by the contrary rectangle and cut approximation. The original marks are independent at independently sampled vertices.

## 3. Transport is by blockwise orthogonal involutions

For uniform $t$ let $\pi_{t,n}$ be the law of $(u(x),v(i))$ on a uniform actual edge at that symbol, arbitrary on an empty matching. Take a subsequential limit of the **law of this measure** on the compact space of probability measures. Denote a draw by $\pi$. Its marginals are $\mu,\nu$ almost surely. For example, the average of any fixed continuous test of $u$ on the matching tends in probability to its full average by cut of $G$ and degree concentration. Use a countable dense set of tests, and likewise $H$.

For two independent pairs $(u,v),(u',v')$ of law $\pi$,
$$
                         k(u,v')=k(u',v)\quad\text{a.s.}          \tag{5}
$$
for almost every $\pi$. To justify the limit, use fixed truncations in (3). The cross law in the full denominator is dominated by the uniform product since at any $x,i'$ there are at most $n$ choices of $t$. Matching-size weights converge in mean to $1/4$, so each fixed bounded continuous truncation passes to the paired law with this factor. Then let the truncation grow. In the limit each cross has law $\mu\times\nu$.

Here is a direct proof of the required rigidity. On $L^2(\pi)$ take the Hilbert-Schmidt operator $T$ with kernel $k(u,v')$. Its left and right singular functions are $u_j,v_j$. Equation (5) says $T=T^*$, hence $TT^*=T^*T$. Thus each nonzero eigenvalue $\sigma_j^2$ has the **same** eigenspace on both sides. On each block $I$, $u_I=O_I v_I$ for an orthogonal matrix $O_I$ with entries $\int u_j v_l\,d\pi$. Self-adjointness on this block gives $O_I=O_I^\top$, so $O_I^2=1$. These countably many identities hold simultaneously. Write $O$ for the resulting random blockwise isometry. It pushes $\nu$ onto $\mu$ and $\mu$ onto $\nu$. It bijects their compact supports by continuity. On $\mu\times\nu$ one has
$$
                k(Ov,Ou)=k(u,v) \quad\text{a.e.}                 \tag{6}
$$
by the finite block expansions and $L^2$ approximation.

The mixture of the measures $\pi$ is exactly $\mu\times\nu$ by the cut of $F$, since the uniform-symbol and uniform-edge averages differ by $o(1)$ on bounded tests. It follows that for **every** $v\in\operatorname{supp}\nu$ the random $Ov$ has law $\mu$, and for every $u\in\operatorname{supp}\mu$ the random $Ou$ has law $\nu$. First obtain this almost everywhere by conditioning in the mixture, since all couplings have the same marginals. Then extend by continuity of the averaged continuous tests on the compact supports.

We also have in the original systems
$$
  n^{-3}\sum_{t}\sum_{(x,i,t),(x',i',t)\in E}
          |d(u(x),u(x'))-d(v(i),v(i'))|=o(1).                    \tag{7}
$$
This uses only bounded continuous testing on two draws of the same matching and the almost sure isometry. It will allow us to localize the paths without selecting a finite quotient.

## 4. Obtaining an open zero set

Let $\mathcal A$ act on the two compact supports by averaging $(u,v)\mapsto(Ov,Ou)$. Each map preserves the product law and is an involution. Hence $\mathcal A$ is self-adjoint, positive in the order sense and preserves constants. Set $Z=1_{D_*}\otimes 1_{B_*}$ and put
$$
                          \psi=\mathcal A^2 Z .
$$
This has a continuous representative. Indeed the formula with two independent draws is
$$
                   \mathbb E_{O,O'}1_{D_*}(O'O u)1_{B_*}(O'O v).
$$
For each fixed pair of arguments the two random images have their full respective marginal laws by §3. Replacing the two indicators by continuous $[0,1]$ approximations costs at most the sum of their marginal $L^1$ errors **uniformly** on the supports. Each approximating average is continuous by dominated convergence. No independence of the two images is used.

Equations (4) and (6) imply $\langle k,\psi\rangle=0$, whereas
$$
            \langle Z,\psi\rangle=\|\mathcal A Z\|_2^2
                              \ge(\mu(D_*)\nu(B_*))^2>0.
$$
Consequently the open set $\{\psi>0\}$ has $k=0$ almost everywhere and meets the original positive conditional mark sets in positive product measure. In particular there are points $u_0,v_0$ in the supports of the two **marked** submeasures and a fixed $\delta>0$ such that
$$
            k=0\quad\text{a.e. on }
                 B(u_0,10\delta)\times B(v_0,10\delta).          \tag{8}
$$
The second step ensures that the open set meets the required label mark, even if a single step moves it elsewhere. Decrease $\delta$ to avoid any atoms of the two distance laws at the finitely many radii used below. Write $X_j,Y_j$ for the vertex sets with distances less than $j\delta$ from $u_0,v_0$ respectively. Then $X_1$ and $S_1=B\cap Y_1$ have positive lower densities, and by testing $K$ on the larger rectangle and using cut approximation,
$$
          \mathbb E 1_{X_{10}\times Y_{10}}L=o(1),\qquad
          \mathbb E 1_{X_{10}\times Y_{10}}W=o(1).                \tag{9}
$$
The last implication uses (1) and $0\le W\le1$.

## 5. All tests fit inside the rectangle

We verify the localized supply and errors of [three-input paths (3)–(7)](ramsey/three-input-paths.md). Use its letters and require all seven labels $j,k,o,i,l,d,e$ in $S_1$. The original paths in row-label-symbol order are
$$
 \begin{array}{llllll}
   xju & you & yiz & xdz & rit & rov \\
   xkU & YoU & YlZ & xeZ & Rlt & RoV .
 \end{array}                                                       \tag{10}
$$
We will require also $x\in X_1$ and $r,R\in X_4$. The extra vertex $Y$ in (10) is a row name. The letter $R$ in this display denotes the other primed row.

In [coloured paths §3](ramsey/coloured-paths.md) begin with the active labels of $S_1$ only at $x\in X_1$, using just one colour. These sets have positive total mass by the cut of $F$. For every positive subfamily of the oriented arcs $x,j,o$ there is positive total completion mass even with the new restriction $r\in X_4$. Indeed at fixed $j,o$ take two arcs of this subfamily with rows $x,x_1$. They give $y=T_o P_j x$ and $r=T_o P_j x_1$. Both $y,r$ have distance less than $4\delta$ from $u_0$ except on negligible mass by (7), since $d(v(j),v(o))<2\delta$. The bad triples $(x_1,j,o)$ have $o(n^3)$ choices by injectivity at $j$, with at most $n$ choices of $x$. Preserve $r\in X_4$ at this stage. As in that proof the records inject into $(x,y,r,o)$. Doubling $o$ at fixed $x,y,r$ gives the independent $i$ and retains $r$ unchanged. The cut inserting $H(o,P_i r)$ at these fixed vertices is unchanged. This establishes the assertion for the restricted completion counts.

Use these counts for both branches in coloured paths §4. In one colour the two incoming labels $j,k$ can still be taken with the prescribed orientation at $x$, since the large sets of incoming labels are tournaments up to $o(n^3)$ exceptions summed over $x$. The restrictions $x\in X_1$ and $r,R\in X_4$ cause no change in §§4–5 there. Before choosing completions the last two restrictions are already inside the conditional counts. At the two cut insertions they restrict $i$ and $l$ separately or are fixed. In the later moving tests they are unary restrictions on vertices already computed on an allowed face. In particular in the final insertion of three-input paths §2, freezing $c,k,t$, $r$ and $R$ are computed on the position $(o,z,R)$ and $x=T_j u$ is a function of $j$. Thus all the tests of that note, including $H(j,Q)=1$, survive on $\Omega(n^7)$ records with the new restrictions. This is a fixed positive mass after the radii have been chosen.

Here are the additional rows that matter for the signs. The table shows two matched rows at a common symbol and the two labels, in order. All labels lie in $S_1$.
$$
 \begin{array}{c|c|c|c}
 \text{rows}&\text{symbol}&\text{labels}&
       \text{free indices controlling the comparison}\\ \hline
 x,y&u&j,o& x,j,o\\
 x,Y&U&k,o& x,k,o\\
 x,c&u&j,k& x,j,k\\
 r,J&v&o,j& t,i,o,j\\
 R,K&V&o,k& t,l,o,k\\
 R,a&V&o,i& t,l,o,i\\
 r,I&Q&l,j& t,i,l,j
 \end{array}                                                       \tag{11}
$$
For every line in the full seven-index count the common symbol and two labels have at most $n^4$ lifts. Indeed in the last four lines keep the extra displayed label $i$ or $l$ and use injectivity in $t$, and in the first three use injectivity in $x$. By (7) the rows in each pair are at distance at most $3\delta$ except on $o(n^7)$ records. Thus all these rows belong to $X_{10}$ on the remaining records.

For precision, (9) gives full active agreement on the triangles with $b,s\in S_1$ whenever the **test row** lies in $X_{10}$, in the $o(n^4)$ error convention. The scalar swap in [three-input paths (2)](ramsey/three-input-paths.md) follows on the same labels when its meeting row belongs to $X_{10}$. In its derivation the meeting row itself is the test row of the triangular comparison, in either orientation of the occupied cross. The angle errors are unrestricted. In the chain (7) of that note the five meeting rows are $x,y,r,a,R$. The ten testing rows are
$$
                         r,J,J,I,I,c,c,y,K,Y .
$$
These are precisely within the bounds above. The original upper bounds on all error loads remain valid on the restriction. In particular the two equalities at $I$ use $j,o,w,I$ or $j,k,u,I$ as their four comparison indices. Given $i,l$ and the remaining label $k$ or $o$, the four indices recover the path, using $Q=P_j I$. The two comparison errors each have at most $n^3$ lifts. Thus the same five negations give a contradiction on positive mass, proving (2).

## 6. Consequences at subcubic count

Now assume also $K(S)=o(1)$. Write $R=1+N/n^2$. The full discrepancy has positive lower mass by three-input paths. We have $R\to\infty$ by [weighted descent §6](weighted-descent.md). Discard tips of multiplicity exceeding $M=\min(n,\lceil R\log(2+R)\rceil)$ in the square, losing $o(1)$ discrepancy as in [angular support §7](ramsey/angular-support.md). Thus its two supports $L,L'$ satisfy (1) for the corresponding **full** weights. Their signed restrictions are approximable at rank $M^{o(1)}=R^{o(1)}$, so the proof of [local discrepancy (7)–(9)](local-discrepancy.md) applies using (2). In particular in this regime
$$
 \boxed{\quad
   \liminf_n\inf_{|D|,|B|\ge\gamma n} B_{1_D f1_B}(R^\xi)>0
                     \quad(\gamma,\xi>0),\quad}                  \tag{12}
$$
and likewise for $h^\top$, where $B_J(k)=\sum_{j\le\lceil k\rceil}\sigma_j(J/n)^2$. Equations (8)–(9) of local discrepancy also give simultaneous positive mass for all four restricted signs on every dense edge mark times every dense label set, and the rank estimate for their separable combinations. Uniformity follows by starting on any contrary subsequence before extracting the supports.

This proof does not give the testing-edge statement (5) of local discrepancy at general subcubic count. It gives the rectangle statement on the **invariant support**. Nor does (2) exclude an invariant complement of positive measure with no empty rectangle in the support. No strict half-density gap follows.

## 7. Checks and the activation issue

[DATA] [Compact models](code/check_codex_angular_rectangles.py) checked 195 returns in cyclic quotient models including 194 nonsymmetric kernels, 22,230 two-axis marginals and 276,900 matched row distances. On 195 thinned boards the square expansion and the cross loads in (3) used 74,642 ordered pairs. [Path checks](code/check_codex_path_faces.py) verified the seven loads of (11), the ten testing rows, the five meeting rows and 30 faces of the final insertion in three-input paths. These are finite bookkeeping tests, not proofs of the limit arguments.

An additional search using keys among the 26 vertices of the two paths and seven indicated extensions checked 162,431 recovering bases. One legal order after the last insertion in three-input paths adds $H(k,Q),F(K,d),H(d,Z)$, by the following reparametrizations. Capital $K$ here is the row, not the kernel. Regard the other six keys as independent position coordinates. The output is injective in each of the coordinates listed in the fourth column when all the others are fixed. Every existing constraint omits the test or one of these coordinates.
$$
\begin{array}{c|c|c|c}
\text{keys}&\text{test}&\text{output}&\text{omittable coordinates}\\\hline
 V,d,i,k,l,o,x& k&Q&V,i,o\\
 Q,U,d,i,l,o,x& d&K&Q,U,i,o,x\\
 R,U,V,d,l,x,y& d&Z&R,U,V,l
\end{array}
$$
This order supplies activations for $(xju,k,I)$, $(xkU,d,K)$ and $(Rlt,d,Y)$ only. The 96 face tests include the earlier activations, with $d$ the test in the third step. The three letters used in the search as additional names for values computed at leaves are $I,J,K$, and the cell $ciP$ records $P=P_i c$. This limited search gives no exclusion of alternative activation routes.
