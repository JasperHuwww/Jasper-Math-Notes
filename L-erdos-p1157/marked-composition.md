# All four arms in a dense mark from one input rectangle

[PROOF, provisional hand proof for independent audit] This strengthens the signed conclusions of [marked octahedra §§4–7](marked-octahedra.md) by using its first three sections directly. It also removes the quadratic bound for the missing sign here. The other main ingredients are the two baseline tests of [centre split §2](centre-split.md) and the overlap matrices of [prism overlap §1](prism-overlap.md).

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square, each part of order $n$, $|E|=(1/2+o(1))n^2$, and $N=o(n^3)$ unordered four-edge sets on at most seven points. Use the cut and angle conclusions of [half cap §7](half-cap.md), with the Wu–Peng cap and equality comparison credited there. Fix $D\subseteq E$ with $|D|\ge\delta n^2$, where $\delta>0$ is fixed. Let $I\times J\subset X\times Z$ contain its projection. Use the input shadow $G$ of $E$, its sign $g=2G-1$, and $L=1_I g1_J$. Write $B_L(k)=\sum_{j\le k}\sigma_j(L/n)^2$.

In this note $P_b:A_b\to B_b$ and $T_b=P_b^{-1}$ are the partial matchings **of $D$**. With $Y$ the output part let
$$
 K_\sigma^{[4]}(D)=n^{-4}\sum_{p,t:g(p,t)=\sigma}
          \sum_{b,s:p\in A_b\cap A_s,\ t\in B_b\cap B_s}
                 G(T_b t,P_s p)G(T_s t,P_b p).
$$
All four arms are marked. The two crossed edges and the status of the centre refer to $E$.

Let $\nu_D=\mathcal N_D/n^5$ count ordered pairs of ordered rectangles in $D$ having the same entries, allowing repetitions. We show
$$
 \boxed{\quad \min_\sigma K_\sigma^{[4]}(D)=o(1)
      \ \Longrightarrow\ \nu_D=o(1),\qquad
       \liminf B_L(\max\{1,\lceil n\nu_D\rceil\})>0 .\quad}        \tag{1}
$$
In particular if $B_L(k_n)=o(1)$ for every $k_n=o(n)$, then both signs have positive lower limits. This spectral condition is square-root uniform integrability on the indicated rectangle. The assumption $N=o(n^3)$ suffices throughout, with no bound on $N/n^2$.

## 2. A positive signed average from a vanishing bit

Put
$$
       C_{bs}=A_b\cap A_s,\qquad
       R_{bs}=\{r\in C_{bs}:P_b r\in B_s\}.
$$
For $r\in R_{bs},p\in C_{bs}$ write
$$
       t=P_b r,\quad a=T_s t,\quad c=P_s r,\quad z=P_b p,\quad
       W=g(p,c)g(a,z).
$$
There are $\Omega_\delta(n^3)$ choices of $(b,s,r)$ as above. Indeed graph triangles in the three pair shadows of $D$ are precisely the choices $(r,s,t)$, with $b$ recovered from $r,t$. The $|D|$ marked triples give edge-disjoint triangles. Apply graph triangle removal. In particular
$$
             n^{-4}\sum_{b,s}|R_{bs}|^2\ge c_\delta>0             \tag{2}
$$
by Cauchy. No typical degrees in $D$ are required.

For either $\sigma$ set
$$
      S=n^{-4}\sum_{b,s}\sum_{r\in R_{bs},p\in C_{bs}} W .
$$
We claim
$$
             S\ \ge\ n^{-4}\sum_{b,s}|R_{bs}|^2
                         -8K_\sigma^{[4]}(D)-o(1).                \tag{3}
$$
First, $W=1$ on $g(p,t)=\sigma$ apart from $2K_\sigma^{[4]}(D)n^4+o(n^4)$ errors. Indeed the arms at $(p,t)$ are marked, and the two crosses have signs $g(r,P_s p)=-g(p,c)$ and $g(a,z)$. Thus $W=-1$ means equal signs, and the double-negative count differs from the double-positive count by $o(n^4)$, by the cut of $g$ on the two injectively parametrized sides at each fixed centre. The map to ordered arms is injective. The failed angle at $s$ leaves at most $n$ choices of $b$. Coincident rows cost $O(n^3)$.

Second, restrict also $p\in R_{bs}$. This makes $z\in B_s$, so $(r,z)$ has both labels eligible, with the same four-mark requirement. Its crosses have signs $g(p,c)$ and $g(T_s z,t)=-g(a,z)$, the last flip at $s$. Again the map to ordered arms is injective. The angle at $b$ gives $g(r,z)=-g(p,t)$. This time $W=1$ on $g(p,t)=-\sigma$ with the same error budget. The flip at $b$ leaves $s$ free. For the other flip $s,t,z$ and $b$ recover $r,p$, so it also costs $o(n^4)$.

Hence apart from the two error sets we have
$$
           W\ge \sigma g(p,t)+2\,1_{\{p\in R_{bs}\}}
                                          1_{\{g(p,t)=-\sigma\}} .
$$
On $C_{bs}\times P_b R_{bs}$ the first term sums to $o(n^2)$ uniformly by cut. On $R_{bs}\times P_b R_{bs}$ the second sums to $|R_{bs}|^2+o(n^2)$. This proves (3). Keeping the larger set $C_{bs}$ in the definition of $S$ is essential for the next step.

## 3. Squaring a composition

This finite inequality needs only a partial Latin square $D$, the mark support on $I\times J$, and bounded $g$. Take any real matrix $U$ on $XZ$ and replace **only** $g(a,z)$ by $U(a,z)$ in $S$, calling the result $S(U)$. Use unnormalized Frobenius and operator norms and let $\|g\|_\infty\le1$. Then
$$
           |S(U)|^2
                \le \sqrt{\nu_D}\,
                   \frac{\|U\|_{\rm op}}{\sqrt n}\,
                   \frac{\|U\|_F}{n}.                            \tag{4}
$$
For fixed $s,r,p$ the factor $1_{r,p\in A_s}g(p,P_s r)$ is independent of $b$. Remove it by Cauchy and drop the outer restrictions:
$$
 |S(U)|^2 \le n^{-5}\sum_{s,r,p}
          \left(\sum_{b:r,p\in A_b,\ P_b r\in B_s}
                         U(T_s P_b r,P_b p)\right)^2.              \tag{5}
$$
Crucially $P_b p\in B_s$ is **not** required in this inner sum.

Use ordered pair indices $d=(b,b'),v=(t,t'),e=(a,a')$. Define zero-one matrices
$$
        V_{dv}=1_{\{\exists r:P_b r=t,\ P_{b'}r=t'\}},
      \qquad
        W_{ev}^{\,0}=1_{\{\exists s:P_s a=t,\ P_s a'=t'\}} .
$$
Every witness in each entry is unique, even when coordinates repeat. The two counts of synchronized rectangles give
$$
          \|V^\top V\|_F^2=\|(W^0)^\top W^0\|_F^2
                          =\mathcal N_D.
$$
Indeed, for $V$ take two row choices at the same pair of labels, then a second such rectangle with the identical four symbols. For $W^0$ instead take two labels at the same pair of rows. Equivalently use [prism overlap (3)](prism-overlap.md) and permutation symmetry. Thus the array $A=V(W^0)^\top$ satisfies
$$
           \|A\|_F^2=\langle V^\top V,(W^0)^\top W^0\rangle
                                          \le \nu_D n^5.         \tag{6}
$$
View row $d$ of $V$ also as an $n$ by $n$ matrix $V_d(z,z')$. This is a partial permutation. Put $B_{d,(a,a')}=(U V_d U^\top)(a,a')$. The right side in (5) equals $n^{-5}\langle A,B\rangle$. Indeed after expanding in $b,b'$, $r$ specifies $v$ and $s$ sends $e$ to $v$. These choices give $A_{de}$. Independently $p$ specifies $(z,z')$, giving exactly the matrix product in $B$. Therefore
$$
             \|B\|_F^2\le n^2\|U\|_{\rm op}^2\|U\|_F^2,
$$
by contraction of every $V_d$. Combine with (6) to get (4). In particular only one operator norm is paid.

## 4. An explicit energy comparison

For $1\le k\le n$ let $U$ be the residual of $L$ after its first $k$ terms. The difference $|S-S(U)|$ is at most $\sqrt{B_L(k)}$ since a pair $(a,z)$ occurs at most $n^2$ times: prescribe $b,s$, recover $p$ from $z$ and $r$ from $P_s a$. We have $\|U\|_F\le n$ and $\|U\|_{\rm op}^2\le n^2 B_L(k)/k$. Thus
$$
     n^{-4}\sum_{b,s}|R_{bs}|^2
        \le 8K_\sigma^{[4]}(D)+\sqrt{B_L(k)}
             +\left(\frac{n\nu_D}{k} B_L(k)\right)^{1/4}+o(1).   \tag{7}
$$
A vanishing bit forces $\nu_D=o(1)$ by [marked octahedra §§1–3](marked-octahedra.md), including the use of graph triangle removal inside the mark. Apply (2) and (7) with $k=\max\{1,\lceil n\nu_D\rceil\}$ to prove (1). In fact if the bit vanishes, $n\nu_D\to\infty$ since the cut bound on $g$ implies every bounded head of $L$ has negligible energy.

The statistic counts six-edge reversals. Neither this proof nor the finite inequality (4) gives an unconditional four-edge configuration or excludes half density.


## 5. A cross-counting lemma at arbitrary density

There is a second use of the same calculation, without the angle rule. Now let $D$ be **any** partial Latin square. Write $\Omega$ for the ordered $p,t,b,s$ with all four arms in $D$, and use
$$
          (r,w)=(T_b t,P_s p),\qquad (a,z)=(T_s t,P_b p).
$$
For real matrices $U,V$ on $XZ$, $\|V\|_\infty\le1$, we have
$$
 \boxed{\quad\left|n^{-4}\sum_\Omega V(r,w)U(a,z)\right|^2
             \le\sqrt{\nu_D}\,\frac{\|U\|_{\rm op}}{\sqrt n}\,
                                   \frac{\|U\|_F}n .\quad}        \tag{8}
$$
In (5) take the outer factor $1_{p\in A_s}V(r,P_s p)$, with no restriction $r\in A_s$. Substitution $t=P_b r$ gives exactly the desired sum. The entire right side of (5) is unchanged. This works also after exchanging the two slots, by interchanging $b,s$.

Here is a version allowing independent restrictions. Let each of the four arms be marked in a possibly different subfamily of $D$, using those marks to restrict $\Omega$. This multiplies the summand by four zero-one weights. At fixed $s,r,p$ the mark at $(p,s,w)$ goes into the outer factor. In the square, the marks at $(r,b,t),(a,s,t)$ replace $A_{de}$ by a smaller nonnegative count depending only on $d,e$, since for each $v$ both $r,s$ are unique. The mark at $(p,b,z)$ restricts the partial permutation $V_d$ in §3. Apply Cauchy with the new arrays. This proves (8) unchanged. Separate real weights of magnitude at most one on the four individual arms also work by the same proof with absolute domination. An additional arbitrary pair weight $w(b,s)$ of magnitude at most one is allowed too: its two factors belong to $A$, since $s$ is recovered from $v,e$. The outer bounded factor can depend arbitrarily on $s,r,p$. For the transposed slot exchange the weights together with the labels.

Take $G$ to be a zero-one target on $XZ$, typically the input shadow of a host containing $D$, and $0\le d\le1$ possibly depending on $n$. Suppose
$$
      \nu_D=o(1),\qquad L=1_I(G-d)1_J,\quad
      B_L(\max\{1,\lceil n\nu_D\rceil\})=o(1).
$$
The second assumption holds in particular under square-root uniform integrability on the support rectangle. The two crosses then behave like independent Bernoulli variables of parameter $d$ in the following counting sense. For **any** product $\Phi$ of the four bounded arm weights and either $\epsilon,\epsilon'\in\{0,1\}$, uniformly,
$$
 n^{-4}\sum_\Omega \Phi\,1_{\{G(r,w)=\epsilon,\ G(a,z)=\epsilon'\}}
           =\Pr_d(\epsilon)\Pr_d(\epsilon')\, n^{-4}\sum_\Omega\Phi
                  +o(1),                                         \tag{9}
$$
where $\Pr_d(1)=d,\Pr_d(0)=1-d$. Subtract the constants one slot at a time and use (8) with the head truncation in §4. In particular this counts three-step reversals even when the four arms are differently marked, provided their eligible mass is bounded below. For a common mark $|D|\ge\delta n^2$ the eligible mass is at least $\delta^4$ by two applications of Cauchy to $\sum_{p,t}|\{b:p\in A_b,t\in B_b\}|^2$. The assertion does not condition on the centre bit, which can depend jointly on $p,t$.

## 6. A threshold without an octahedron hypothesis

Suppose now $|D|\ge\delta n^2$ and $1_I(G-d)1_J$ is flat for $d\ge 1/3+\epsilon$, with $\epsilon>0$ fixed. Even without any count assumption on $D$ or any angle hypothesis,
$$
           \liminf n^{-4}\sum_\Omega G(r,w)G(a,z)>0.              \tag{10}
$$
The target need not even contain the projection of $D$. On a contrary sequence (9) rules out $\nu_D\to0$ along a subsequence. Thus the active repeated rectangles of [marked octahedra §2](marked-octahedra.md) have positive mass. After discarding tuples $\lambda$ with fewer than $\gamma n$ active copies, for small fixed $\gamma$, this remains true since $\sum_\lambda a_\lambda\le n^4$.

Write the three vertices of a copy as $x,y,z$ at $s$ in the convention of that note. On the list of active copies for a fixed entry tuple, each vertex coordinate is injective, since any one of the rows or columns and the entries determine the whole rectangle. For two independent copies from the list consider
$$
          G(x,P_s x'),\qquad G(y,P_s y'),\qquad G(z,P_s z').
$$
Each has mean $d+o(1)$ uniformly, by the cut bound on the supporting rectangle from flatness. Their sum has mean at least $1+3\epsilon-o(1)$. Thus a positive fraction have two or more positives. For example positives in the first two positions are precisely the crossed tests at $(p,t)=(x',P_s y)$ with labels $b,s$, since $T_b t=x$ and $P_b x'=P_s y'$. All four arms are in $D$. The other two pairs use the other two arc colours. Each test extends in at most $n$ ways per placement by the completion count in [marked octahedra §3](marked-octahedra.md). This proves (10).

More generally only cut discrepancy on the supporting rectangle is used in this large-octahedron branch. A sequence with vanishing unsigned count, such cut discrepancy and $d>1/3$ bounded away from $1/3$ therefore requires $\nu_D=o(1)$ and a positive spectral head at rank $\max(1,\lceil n\nu_D\rceil)$ by (8)–(9). For lower densities the three tests can have disjoint positive sets at the level of their individual means.

## 7. Exact checks

[check_codex_marked_composition.py](code/check_codex_marked_composition.py) verified the finite overlap identity, both synchronized sums of squares, load bounds and the two placements in (3) on 11,883 systems. There were 2,115,578 terms in the overlap arrays, 373,639 input records and 94,931 baseline charges after checking the indicated flips. The matrix tests used integer matrices including 50 tests with explicitly known Hadamard operator norms. The weighted expansion in §5 was checked with four signed marks and an arbitrary outer factor, including 11,331 tests with nonzero squared sums. These checks cover finite accounting and do not certify the limiting claims.


## 8. Uniform bounds at almost all label pairs

Return to the half regime, $N=o(n^3)$, and take $D=E$. Write $K_\sigma(b,s)$ for the counts at the fixed ordered pair in units of $n^2$, keeping both rows and symbols free. Assume $\nu_E=o(1)$ and that $g$ is flat. Then in $L^1(b,s)$
$$
 \boxed{\quad K_+(b,s)+K_-(b,s)=1/64+o(1),\qquad
       \big(1/256-\min_\sigma K_\sigma(b,s)\big)_+=o(1).\quad}     \tag{11}
$$
This strengthens [pair centres §5](ramsey/pair-centres.md) for a flat input sign. No quadratic rate on $N$ is used. It retains the external hypothesis on $\nu_E$.

Put $u=|C_{bs}|/n$, $r_0=|R_{bs}|/n$, $r_1=|R_{sb}|/n$, and $v=|B_b\cap B_s|/n$. Then $u,v=1/4+o(1)$ and $r_0+r_1=u+o(1)=v+o(1)$ in $L^1$. Indeed the first two follow by cut, and a common row $p$ satisfies exactly one of $H(s,P_b p),H(b,P_s p)$ by the angle there. The common symbols have the dual property.

By (9) with an arbitrary weight on $b,s$, $K_++K_-=uv/4+o(1)$ in $L^1$. We also have, by (4)–(5) with this same additional weight, using the truncation in §4,
$$
            n^{-2}\sum_{r\in R_{bs},p\in C_{bs}} W=o_{L^1}(1).
$$
Define $m_\sigma(b,s)$ to be the mass in units $n^2$ on this last domain where $W=-1$ and $g(p,P_b r)=\sigma$. Thus $m_++m_-=r_0u/2+o(1)$. On $R_{bs}^2$ interchanging $p,r$ reverses the centre sign by the flip at $b$ and preserves $W$ by two flips at $s$: both $g(p,P_s r)$ and $g(T_sP_b r,P_b p)$ change sign. The errors cost $o(1)$ in $L^1$, since each bad angle leaves at most the other label free and the remaining coordinates are determined. Outside this square, in $R_{bs}\times(C_{bs}\setminus R_{bs})$, each centre sign has available mass $r_0(u-r_0)/2+o(1)$ by cut. Therefore
$$
        |m_+-m_-|\le r_0(u-r_0)/2+o(1),\qquad
        m_\sigma(b,s)\ge r_0^2/4-o(1).                            \tag{12}
$$

For a fixed label pair the common symbols $t$ split by which of $T_b t,T_s t$ is in the common row set, apart from the angle errors. The two orders in (12) therefore give disjoint counts of equal crosses up to negligible error, by the first flip in §2. In particular with $\bar K_\sigma$ counting double negatives,
$$
         K_\sigma(b,s)+\bar K_\sigma(b,s)
             =m_\sigma(b,s)+m_\sigma(s,b)+o(1).
$$
The signed balance of [pair centres §2 (2)–(6)](ramsey/pair-centres.md) gives $K_\sigma-\bar K_\sigma=o_{L^1}(1)$ under the stated assumptions. In brief the constant terms drop by cut. For the remaining product involving the centre sign and one cross, Cauchy in $b,s,p$ followed by the box estimate in $b,p$ bounds its eighth power in absolute-mean testing by $\tau_g(C)+C\sqrt{\nu_E}$, using the same single-factor truncation as [marked octahedra (12)](marked-octahedra.md). Interchange the labels for the other cross. Hence
$$
          K_\sigma(b,s)\ge (r_0^2+r_1^2)/8-o(1)
                          \ge 1/256-o(1).
$$
All inequality errors here mean vanishing mean positive deficit. In particular the assertion holds simultaneously outside $o(n^2)$ pairs with a suitable vanishing tolerance.


[DATA] [check_codex_composition_pairs.py](code/check_codex_composition_pairs.py) checked 281,044 signed pair inequalities with the finite flip, imbalance and orientation errors retained, on 11,919 systems. The earlier order-at-most-three and random tests all had vacuous final lower bounds once the finite errors were subtracted. To check a nonvacuous normalization, the script also uses six single-pair constructions ($n=8m$, $16\le m\le128$) whose two counts are within $1/n$ of $1/256$ and $3/256$. These illustrate only the local accounting. In the construction all coordinates used by the displayed edges lie in proper subsets of the parts. The systems do not meet the global hypotheses of (11). No global sharpness claim follows.

