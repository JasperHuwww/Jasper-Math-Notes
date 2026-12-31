# Signed crossing operators on the whole board

[PROOF, provisional hand proof] The one-axis move of [crossing Hall](crossing-hall.md) lifts the path bound of [Catalan moments §2](latin-catalan.md). This gives an almost full-rank result on the occupied input space and improves the dimension of [the two spectral lifts](opposite-lifts.md) under the additional ordinary-scarcity hypothesis.

## 1. One sign per actual pivot

Write $N=n^2$, $D=X\times Y$ and $E\subset D$ for the occupied cells. Assume $\nu=\mathcal N_E/n^5=o(1)$ for the underlying partial Latin table. Number the board coordinates on both sides by $D$. On a prescribed subset of the nonloop directed moves put any prescribed unit phases. Write $A_s$ for the move matrix at label $s$, with inputs indexing columns, phases divided by $\sqrt n$ and all other entries zero. The choice need not be symmetric. Let
$$
      G=\sum_s \epsilon_s A_s,\qquad
      H=\begin{pmatrix}0&G\\G^*&0\end{pmatrix}
$$
for independent fair signs on the $n$ labels. There are $N$ coordinates but at most $n$ moves per input or output. Let $b_n(\lambda)$ count singular values of $G$ at most $\lambda$, divided by $N$. Put
$$
       d_n(e)=\max_{\#\{\text{retained moves }U\to W\}\le e nN}
                         (|U|+|W|-N)_+/N ,
                                                                    \tag{1}
$$
where $U,W$ are arbitrary board subsets. Then for fixed $e,\lambda>0$
$$
                       b_n(\lambda)\ge d_n(e)-e/\lambda^2 .         \tag{2}
$$
For each $0<e<1$ there is $\lambda_e>0$ depending only on $e$ such that with probability tending to one
$$
                        b_n(\lambda_e)\le d_n(e)+e .               \tag{3}
$$
This gives both limiting equalities of [small singular values (4)](latin-small-singular.md) with (1). The analogue of (9) there uses deletion budgets $enN$ and the matching number between the two copies of $D$. Indeed the Frobenius cost squared of deleting $enN$ moves is at most $eN$ for **every** signing, which proves (2) by the same zero-block argument. The square dimension here is $n^2$, so the dense entry hypothesis from that note would not suffice.

## 2. Interlacing after projection to one coordinate

Let $C_s$ be the self-adjoint dilation of $A_s$ and $H_0=\sum_s C_s\otimes(L_s+L_s^*)$ on the word tree as in [the Gaussian comparison](latin-gaussian.md). Its norm is at most two because $\sum_s C_s^2\le I$ by the degree bound. For fixed $k$,
$$
        \tau H^k=\tau\mathcal V(H_0^k)+o_{\mathbb P}(1),            \tag{4}
$$
where $\tau$ is normalized trace and $\mathcal V$ is compression to the empty word.

For expectation at $k=2h$, a trace path surviving the signs uses each label evenly. Words on fewer than $h$ labels cost $O_h(1/n)$ in normalized trace, since from the start and the labels there is at most one path and the weights cost $n^{-h}$. The contribution from pairings with no interlacing is exactly the tree trace up to this same error by adding back repeated labels in distinct pairs.

For any interlacing pairing, both a move and its reverse take
$$
                   (x,y)\longmapsto (M_s^{-1}y,M_s x).
$$
Track the first initial coordinate, successively in the first, second, first and subsequent alternating slots. It follows a closed path on $X,Y$ via the original matching matrices, with the original pairing. The bound (3) of [Catalan moments](latin-catalan.md) allows at most $\nu^{1/4}n^{h+1}$ such labelled paths. There are at most $n$ possibilities for the other initial coordinate and two starting sides. No later choices are needed. Thus the normalized contribution is at most $\nu^{1/4}$. Both odd traces are zero by bipartiteness.

For the variance expand two traces of length $2h$. A nonzero covariance requires all label multiplicities even in total and some label with odd multiplicity in each trace. Fewer than $2h$ labels cost $O_h(1/n)$ by the preceding count with two starting vertices. At exactly $2h$ there is a label appearing once in each trace. Fix the two starting vertices and every other label. In the first trace run forward to the missing step and backward from the start to its end. These paths are unique when defined because the moves are partial injections. The two endpoints determine the missing label by the Latin property. This again saves a factor $n$, proving variance $O_h(1/n)$. This argument works with every prescribed mask and phase assignment, with constants independent of both.

## 3. From moments to (3)

For fixed $t>0$, approximate the even resolvent $(1+tu^2)^{-1}$ by a polynomial on $[-3,3]$. Outside this interval the expected normalized trace of the absolute polynomial and the unit tail both tend to zero by the even moment bound in §2, taking any larger fixed order before passing to the limit as in [small singular values §3](latin-small-singular.md). Thus $\tau(I+tH^2)^{-1}$ is within $o_{\mathbb P}(1)$ of its empty-word tree counterpart. The root recursion and extraction in [the projection test §§2–3](latin-projection-test.md) use only the two bounds on the sums of squared matrices. Both have constant one here. All iterates are diagonal. The resulting coordinate energy is exactly the number of retained moves divided by $nN$. Taking $m$ and then $t$ large there, the normalized root trace is at most $d_n(e)+e/3$. Taking $t\lambda_e^2\le e/3$ proves (3).

## 4. A nearly injective map on occupied inputs

Apply this first with the actual moves restricted only to inputs in $E$. Even after any prescribed $o(n^3)$ move deletions, for every $\epsilon>0$ there is $\gamma_\epsilon>0$ such that with probability tending to one the matrix from $E$ into $D$ has at least
$$
                 |E|-\epsilon N
                  \quad\text{singular values above }\gamma_\epsilon .    \tag{5}
$$
Indeed, the graph after a sufficiently small fixed additional deletion budget still has a matching of size at least $|E|-\epsilon N/2$ by [crossing Hall §3](crossing-hall.md). Thus $d_n(e)\le1-|E|/N+\epsilon/2$ at some $0<e<\epsilon/2$ by (8) of [small singular values](latin-small-singular.md). Now (3) proves (5) after dropping zero columns. If $Q^\circ=o(n^3)$ we may keep only moves into holes as well.

For the same signs (5) with $\epsilon$ replaced by $\epsilon/2$ implies the bound with $\epsilon$ and half the threshold under **all** additional perturbations of squared Frobenius norm at most $\epsilon \gamma_{\epsilon/2}^2 N/8$. Indeed at most $\epsilon N/2$ new directions can have perturbation norm above $\gamma_{\epsilon/2}/2$. This includes adaptive deletion of any $o(n^3)$ moves. It also gives the lower bound on every subset of occupied columns, by intersecting the good singular space with that coordinate space. Randomness comes solely from the label signs.

## 5. Both signs lift almost the entire occupied space

Now use the real symmetric full-board signed crossing matrix $B=\sum_s\epsilon_s B_s/\sqrt n$ where $B_s$ are the loop-deleted involutions. Assume also $Q^\circ=o(n^3)$. Let $P$ project onto the occupied space and $B=B_+-B_-$ be the positive and negative parts. For each fixed $\epsilon>0$, with probability tending to one there exist $V\le\operatorname{ran}P$ and linear maps $L_\pm:V\to\operatorname{ran}B_\pm$ with
$$
 \begin{split}
 \dim V&\ge |E|-\epsilon N,\qquad \|L_\pm\|\le C_\epsilon,\\
 P(L_++L_-)v&=2v,\qquad
                    \|PL_\pm v-v\|=o(1)\|v\| .                     \tag{6}
 \end{split}
$$
Both errors in (6) are **zero** if the tested pivot has no witnesses. The absolute signed Rayleigh quotients on the two images are bounded below by a positive constant depending on $\epsilon$, with the prescribed sign.

To prove this choose the good right space of (5) at loss $\epsilon N/4$ and threshold $\gamma>0$ for the occupied columns of $B$. Intersect with the spectral space of $|B|$ at most $K$ where $K^{-2}<\epsilon/4$. The loss is at most $N/K^2$ since $\operatorname{tr} B^2\le N$. Also restrict to right singular vectors of $PBP$ at most $\alpha_n=(Q^\circ/n^3)^{1/4}$, losing at most $\alpha_n^2 N$ directions since $\|PBP\|_F^2=Q^\circ/n$. When $\alpha_n=0$ no such loss is necessary. Write $U$ for the intersection. For $w\in U$,
$$
     \langle w,P|B|Pw\rangle\ge \|Bw\|^2/K\ge(\gamma^2/K)\|w\|^2.
$$
Thus the map $w\mapsto v=P|B|Pw$ has a bounded inverse on its image $V$. Put $L_\pm v=2B_\pm w$. Then $PL_\pm v=v\pm PBPw$ and the norm bounds follow. Finally $\|B_\pm w\|\ge\|v\|/4$ for large $n$. Spectral Hölder gives
$$
          {\langle w,B_\pm^3w\rangle\over\|B_\pm w\|^2}
                      \ge {\|B_\pm w\|\over\|w\|}\ge\gamma^2/(4K),
$$
proving the Rayleigh claims.

The hypothesis $\nu=o(1)$ follows at $O(n^2)$ witness budget in one orientation subject to [ordinary scarcity §1](ordinary-scarcity.md). The conclusion in (6) also applies under the two separate small-count hypotheses stated above. These images can coexist at densities below half. This result gives no contradiction at arbitrary fixed positive density.

## 6. Checks

The [finite checker](code/check_codex_crossing_tree.py) compared projected path counts for 10,566 paired words, including 6,882 interlaced words. It checked the signed permutation bound with 32,768 small mask pairs and made 180 signed matrix restrictions, of which 56 had zero occupied block. These checks cover path projection and local cut and restriction calculations. They do not prove the regularity or spectral limits.
