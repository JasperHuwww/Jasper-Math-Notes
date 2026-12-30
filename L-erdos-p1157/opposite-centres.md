# Comparing the two central edges of opposite overlay types

[PROOF, provisional hand proof] We use [fibre descent](fibre-descent.md) and [marked reversals](marked-reversals.md) to prove a missing-centre analogue of [centre split §8](centre-split.md) under a spectral assumption. We also obtain a sufficient condition for **both** centre signs without a bound on the prism moment. There is a distinction between the signs at linear multiplicity. For the occupied sign, [occupied diagonal §8](occupied-diagonal.md) already excludes a positive mass of intermediate correlations there. Here we obtain several necessary dense rectangles for the missing sign.

**Continuation.** [Reverse masks](reverse-masks.md) upgrades the linear multiplicity conclusion under (b) to tightness of $n/m$ on the whole triangle law, and gives a strict bound on the mean correlation.

## 1. Statements

Use the single-colour half regime and notation of [fibre descent §1](fibre-descent.md), with $N=O(n^2)$. Put $\lambda_i=\sigma_i(g/n)$. Consider the two conditions
$$
 \begin{array}{ll}
 \text{(a)} &\sum_{\lambda_i>n^{-\alpha}}\lambda_i^2=o(1)
                                  \text{ for some fixed }\alpha>0,\\
 \text{(b)} &\displaystyle\lim_{L\to\infty}\limsup_n
                       \sum_{\lambda_i>L/\sqrt n}\lambda_i^2=0 .
 \end{array}                                                       \tag{1}
$$
In particular $D_4=O(n^{-1})$ implies (b), which implies (a). Any polynomial decay of $D_4$ implies (a).

Suppose $K_-=o(1)$ and (a). For **every** $S\subset Y$ with $|S|\ge\delta n$ there is positive mass of intermediate correlations even with both labels in $S$. More precisely for some $\epsilon>0$ depending only on the sequence and $\delta$,
$$
          \#\{\tau:b,s\in S,\quad\epsilon\le Q_\tau\le1-\epsilon\}
                                        \ge\epsilon n^3 .            \tag{2}
$$
Under (b) we may also insist on $m\ge\epsilon n$ in (2), after decreasing $\epsilon$.

Here is one consequence. Use the zero-padded matrices of [centre descent §§5–6](centre-descent.md)
$$
 \begin{split}
   U_a(p,s)&=1_{A_s}(a) f(p,s)g(p,P_s a),\\
   V_{ab}(p,s)&=1_{A_b}(p)1_{A_s}(a)g(p,P_s a)h(s,P_b p),\\
   J_b(p,s)&=1_{A_b}(p) f(p,s)h(s,P_b p).
 \end{split}
$$
Here $J_b$ denotes a sign product, unrelated to the matching matrix of centre split §3. Also use the three dual matrices on interchanging the input parts $X,Z$.

Under (b) and $K_-=o(1)$, for $\Omega_\delta(n^2)$ pairs $a,b$ with $b\in S$, there is a rectangle of side sizes $\Omega_\delta(n)$ with columns in $S$ on which
$$
                   U_a=+1,\qquad V_{ab}=J_b=-1                     \tag{3}
$$
up to $o(n^2)$ exceptions. The repeated assertions and their dual versions refer to the **same triples** $(a,b,c)$, with the rows of the dual rectangle obtained by applying $P_b$. In particular, under (b),
$$
 \boxed{\quad\liminf_n\min(K_+,K_-)>0\quad}                        \tag{4}
$$
if any one of these six families has vanishing mean normalized cut norm. It also suffices that any one of the four octahedral averages in centre descent §6 tends to zero. We require no hypothesis on $M$. The zero-mean-norm hypotheses can be weakened to exclusion of the indicated almost constant rectangles. The result also allows a single dense subset of output labels as explained below.

## 2. A switch on a pair of triangles

Fix labels $b,s$, and pair any two triangles with opposite order of these labels,
$$
 \begin{array}{lll}
       (a,s,t),&(r,b,t),&(r,s,c),\\
       (k,b,u),&(i,s,u),&(i,b,w).
 \end{array}                                                       \tag{5}
$$
Write $\tau$ for the top triangle, $\rho$ for the bottom one. The two test records at $i$ and $a$ respectively have
$$
          W_\tau(i)=g(i,c)g(a,w)
             =g(a,w)g(k,t)=W_\rho(a)                              \tag{6}
$$
up to $o(n^4)$ exceptions in all. Indeed the angles at $s$ with rows $r,i$ and at $b$ with rows $r,k$ give $g(i,c)=-g(r,u)=g(k,t)$. A fixed first failed angle leaves at most $n$ choices of $b$, and a fixed second failed angle at most $n$ choices of $s$. This also accounts for coincident rows by including diagonal angles as exceptions.

The tests at the first triangle have $F(i,s)=1$, $H(s,w)=0$ **exactly**, the latter by the missing outer pair of the second triangle. Thus when $K_-=o(1)$ and $Q_\tau=o(1)$ on a given family,
$$
                         W_\tau(i)=-g(i,t)                         \tag{7}
$$
except for $o(n^4)$ pairs with the first triangle in that family. This follows from [fibre descent (3)–(4)](fibre-descent.md) because $i$ determines the second triangle given the two labels. Similarly $Q_\rho=1+o(1)$ forces $W_\rho(a)=+1$ up to negligible exceptions, since $a$ determines the first triangle at fixed $s,b$ and $|A_s|=n/2+o(n)$ in triangle mean. Both assertions need only mean absolute errors in the respective families.

For any two triangle families $\mathcal L,\mathcal P$ let $L_{bs},P_{bs}$ denote their counts at ordered labels $b,s$. We have shown
$$
 \sum_{\tau\in\mathcal L}|Q_\tau|+
 \sum_{\rho\in\mathcal P}|1-Q_\rho|=o(n^3)
       \quad\Longrightarrow\quad
                    \sum_{b,s}L_{bs}P_{sb}=o(n^4)                 \tag{8}
$$
under $K_-=o(1)$. In fact (6) and (7) would force $g(i,t)=-1$ on all but $o(n^4)$ such pairs, whereas $i$ and $t$ vary independently and injectively in the two triangle lists at fixed $b,s$. The cut discrepancy of $G$ gives the result. For $K_+=o(1)$ the same argument gives the other sign in (7), with the same conclusion (8). This switch needs only $N=o(n^3)$ before the application below.

## 3. The two extreme correlations cannot suffice

Suppose (2) fails along a subsequence and sets $S$ with $|S|\ge\delta n$, taking the tolerance to zero slowly. The restricted family splits up to $o(n^3)$ deletions into $\mathcal L$ with $Q=o(1)$ and $\mathcal P$ with $Q=1+o(1)$ in mean absolute error. Indeed $Q$ has negligible negative part by fibre descent (4) and $Q\le 2|A_b|/n$. The assumption (a) gives [fibre descent (15)](fibre-descent.md) after decreasing its exponent if necessary. Thus all but $o(n^3)$ records of $\mathcal L$ have $d_{bs}<-\eta_n$ for a slowly decreasing $\eta_n\to0$. Choose it so that $|d_{bs}+d_{sb}|\le\eta_n$ off $o(n^2)$ pairs of labels, by [reverse words (7)](reverse-words.md).

At those negative pairs the reverse triangle count is at least $n/8-o(n)$ outside a further $o(n^2)$ pairs, since $d_{sb}\ge0$. Both labels still belong to $S$. By the same fibre estimate the total number of reverse low triangles there is $o(n^3)$. Therefore
$$
                  \sum_{b,s} L_{bs}P_{sb}
                         \ge (n/8)|\mathcal L|-o(n^4).
$$
By (8) the low family is negligible. Hence all restricted triangles have $W=1$ up to $o(n^4)$ test errors. This contradicts [marked reversals (1),(3)](marked-reversals.md), taking the row set to be all of $X$ and marking exactly the edges whose label belongs to $S$. There are $\Omega_\delta(n^2)$ such edges by degrees. This proves (2). In particular the proof avoids assuming that $d_{bs}$ has small absolute mean or that the low class itself has growing multiplicity.

For (b), replace the left factor $g$ in $Q_b=(2/n)gP_b^\top g$ by the modes with $\lambda_i\le L/\sqrt n$, writing $P_b$ here for the zero-one matching matrix. The squared sum over $a$ at each $b,c$ is at most $4L^2$. The remaining term has magnitude at most twice the normalized high row norm at $a$. Using the $O(1/n)$ row marginal in the triangle law, we get
$$
  n^{-3}\sum_{\tau:m\le u n}Q_\tau^2
                 \le 8uL^2+8\sum_{\lambda_i>L/\sqrt n}\lambda_i^2. \tag{9}
$$
Here at most $n^2$ triangles have a specified $a$. Choose $L$ large and then $u>0$ small to keep at least half the mass of (2) above $u n$. This gives the linear-multiplicity version.

## 4. Simultaneous rectangles and the octahedral tests

Take the family of §3 with $m\ge\epsilon n$ and let $S_\omega$ be the set of its internal labels at an outer triple $\omega$. Keep only triples with $|S_\omega|\ge\theta n$ for a sufficiently small fixed $\theta>0$. Indeed at most $n^2/\epsilon$ triples can have $m\ge\epsilon n$, so at most $\theta n^3/\epsilon$ records are lost. We retain $\Omega_\delta(n^2)$ outer triples and each gives a rectangle
$$
     B_\omega\times S_\omega,\qquad
             B_\omega=\{p\in A_b: W_\omega(p)=-1\} .
$$
For typical retained triples $|B_\omega|\ge\epsilon n/5$ by the degree bound and (2). At most $1/\theta$ retained triples have any fixed $a,b$, and likewise any fixed $b,c$.

Write $I=F(p,s)$, $L'=H(s,P_b p)$, $D=G(p,P_s a)$. The two missing-centre baseline tests give
$$
                  I(1-D)=L'D=0
$$
on the displayed rectangles except for $o(n^4)$ entries over the triples, by [centre split (3)](centre-split.md) and the angle at $b$. A rectangle cell determines its triangle and its extra test row when the root is included. Each of the three bits has mean $1/2+o(1)$ there, uniformly by the three cut bounds, since $s\mapsto P_s a$ and $p\mapsto P_b p$ are injective. By trimming $o(n^2)$ triples the error is uniformly $o(n^2)$ per rectangle. Consequently
$$
          f(p,s)=g(p,P_s a)=-h(s,P_b p)= -g(T_s c,P_b p)           \tag{10}
$$
outside that error, where the last equality uses the flip at $b$ with $r=T_s c$. This proves (3). With $z=P_b p$, the dual test rectangle is $P_b(B_\omega)\times S_\omega$. In the dual order $h(s,z)=g(T_s c,z)=-f(p,s)$, as required.

In particular the means of the normalized cut norms of all six matrices are bounded below at fixed $\delta$, even restricting their column index to $S$ and $b$ to $S$ where present. For one parameter $a$ or $b$ this uses the positive density of the pair set. A matrix of vanishing normalized fourth singular sum has vanishing normalized cut norm by the operator bound. Thus [centre descent (14)](centre-descent.md) applied to $V_{ab}$ and its dual forces both octahedral averages in each orientation to be bounded below. For columns in $S$ apply the same inequalities after multiplication by $1_S(s)$, keeping all denominators unchanged. Equivalently one can rule out just one required rectangle family on one such $S$. Along a subsequence with $K_+\to0$, (b) already contradicts [occupied diagonal §9](occupied-diagonal.md). This proves (4).

The conclusions are conditional tests on a half-density sequence. They do not prove that the input products are small, or that a large octahedral average alone forces an actual four-edge configuration.


## 5. Actual octahedra under uniform integrability

A one-factor truncation strengthens the unweighted transfer in [the parallel count §6](ramsey/isolated-arcs.md) when (b) holds. Let $S\subset Y$ and restrict the partial Latin table to columns in $S$. For $\mathbf u=(u_1,u_2,u_3,u_4)\in Z^4$ let $r_S(\mathbf u)$ count its ordered $2\times2$ rectangles with that array of entries in row-major order. Include all tuples and all index repetitions for the moment. Put
$$
     \mathcal N_S=\sum_{\mathbf u} r_S(\mathbf u)^2,\qquad
     c(\mathbf u)=\mathbb E_p\prod_{j=1}^4g(p,u_j),\qquad
     \mathcal G_S(p,s,a)=1_S(s)1_{A_s}(a)g(p,P_s a).
$$
For any partial Latin square and sign matrix $g$ we have
$$
 \boxed{\quad\mathcal O(\mathcal G_S)
       \le \left(\sum_{\lambda_i>L/\sqrt n}\lambda_i^2\right)^{1/2}
                             + L\sqrt{\mathcal N_S/n^5}.\quad}     \tag{11}
$$
Indeed the octahedral average is $n^{-4}\sum_{\mathbf u}r_S(\mathbf u)c(\mathbf u)^2$ by expanding first on the two $p$ indices. In just one copy of $c$ replace the first factor by the low part of $g$ up to $L\sqrt n$ in unnormalized singular values, obtaining $c_0$. The cost is at most the first term in (11), since there are at most $n^3$ rectangles prescribing the top left entry (at most $n$ positions there, then two free indices). Use $|c|\le1$ for the untouched copy. At each fixed $u_2,u_3,u_4$ we have
$$
                       \sum_{u_1} c_0(\mathbf u)^2\le L^2
$$
by the low operator bound against the three remaining signs. Hence $\sum c_0^2\le L^2 n^3$. Cauchy–Schwarz against $r_S$ proves (11). The estimate does not need bounded entries of the low approximation.

Under (b) and $K_-=o(1)$ we conclude for **every** $|S|\ge\delta n$ that
$$
                            \mathcal N_S=\Omega_\delta(n^5).      \tag{12}
$$
Indeed §4 gives a uniform positive lower bound for the left side of (11). Choose $L$ sufficiently large and fixed. More explicitly $\Omega_\delta(n^4)$ ordered rectangles have $|c(\mathbf u)|$ bounded below by a fixed constant and their ordered tuples represented $\Omega_\delta(n)$ times. To see the refinement, discard rectangles with $|c|$ small and those with $|c-c_0|$ large using the same weighted error estimate, choosing $L$ after the threshold. Only $O_\delta(n^3)$ tuples can have $|c_0|$ bounded below, so those of multiplicity below $\eta n$ contribute $O_\delta(\eta n^4)$ remaining rectangles.

For (12) one may insist that both rectangles have four distinct entries, four distinct rows in union and four distinct columns in union. Rectangles with a repeated row or column, or with a diagonal equality of entries, have $O(n^3)$ choices by linearity. Each fixed tuple has at most $n$ realizations since specifying the first row determines the rest. If the two rectangles share a row, the first rectangle and the position of this shared row in the second determine the second rectangle, up to a bounded choice. The column version is identical. These deletions thus cost $O(n^4)$ pairs. The surviving octahedra have eight distinct actual triples.

In particular, at half density with $N=O(n^2)$ and (b), $\mathcal N_S=o(n^5)$ on even one sequence of positive-density column sets suffices for (4). The condition concerns actual ordered Latin rectangle collisions, with no bound assumed on the missing-tip multiplicities. This does not turn an octahedron into a four-edge witness.

[DATA] [check_codex_opposite.py](code/check_codex_opposite.py) tested 12,219 partial squares, 2,382 opposite pairs, 31,126 negative tests and 3,813 instances of the six product signs. Exactly 1,193 switch failures occurred, always with a failed underlying angle as in (6). The finite checks allow arbitrary failure of the half-regime hypotheses.

[DATA] [check_codex_octatrim.py](code/check_codex_octatrim.py) checked both orientations for 216 truncations on repeated Walsh rows, including ties at the threshold. It checked 42,048 low operator inequalities and counted 1,401,234 ordered rectangle pairs, of which 389,280 survived the distinctness requirements. These tests are separate from the asymptotic arguments.
