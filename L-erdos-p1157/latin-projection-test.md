# A dimension test for projections and a border rank bound by substitution

[PROOF, provisional hand proof] Use [the Gaussian tree comparison](latin-gaussian.md) and its notation, including the bounded entry and $\nu=o(1)$ assumptions on the original partial Latin tensor. No invertibility or exact balance is required. The dimension test is on ordinary subspaces, with a quantitative squared-energy threshold. All trace normalizations on the two parts are by $n$.

## 1. Statement

For orthogonal projections $U$ on $X$ and $W$ on $Y$ put
$$
          \mathcal E_R(U,W)=\tau(W\Phi(U))
                             ={1\over n}\sum_l\|WB_l U\|_F^2 .
$$
Let $0\le \zeta<1$ be fixed. Suppose for every fixed $\epsilon>0$ the pairs with
$$
                   \tau U+\tau W\ge1+\zeta+\epsilon
$$
have $\mathcal E_R(U,W)$ bounded below by a positive constant depending on $\epsilon$, for all sufficiently large $n$. Then for the Gaussian matrices in (2) of the comparison note,
$$
        \limsup_n {\mathbb E\dim\ker G\over bn}\le\zeta .           \tag{1}
$$
In particular the complex border rank of the tensor with slices $B_l$ is at least $(2-2\zeta-o(1))n$ by the exterior tests below. The hypothesis may hold uniformly over a family of contractions $R$. In that case the conclusion is uniform over the same family. Only positivity above the indicated threshold is assumed.

## 2. A positive recursion

For fixed $t>0$ define
$$
        D=\mathcal V\big((I-i\sqrt t\,H_0)^{-1}\big)
          =\mathcal V\big((I+t H_0^2)^{-1}\big).
$$
The equality holds because changing signs according to word length negates $H_0$ and fixes the root. The root is attached to one copy of the full tree per index $i$, by an edge with operator $C_i$. In the prepend convention the copies are the nonempty words with prescribed **last** letter. The Schur complement at the root gives
$$
                        D=(I+t\sum_i C_i D C_i)^{-1}.              \tag{2}
$$
The inverses exist by self-adjointness, also on the disjoint subtrees. In fact $D=\operatorname{diag}(Y_t\otimes I_b,X_t\otimes I_b)$ with
$$
           Y_t=(I+t\Phi(X_t))^{-1},\qquad
           X_t=(I+t\Phi^*(Y_t))^{-1},\qquad 0<X_t,Y_t\le I.         \tag{3}
$$
To see the block form, apply (2) from the leaves of finite-depth trees starting at $I$. Each step preserves it by the two identities for the $D_j$. Root compressions converge since each fixed polynomial stabilizes and the spectra of all trees lie in $[-2\sqrt C,2\sqrt C]$. For example, approximate the even inverse using the geometric series in $t(4C-H_0^2)/(1+4Ct)$, whose norms are bounded strictly below one at fixed $t$.

For each fixed $t$,
$$
                    {\mathbb E\dim\ker G\over bn}
                                 \le \tau D+o(1).                  \tag{4}
$$
Indeed $(1-u^2/(4C))^{2m}$ is nonnegative on the whole real axis and equals one at zero. On the tree spectral interval it is at most $(1+t u^2)^{-1}$ for $2m\ge4Ct$, by the exponential bound. Apply the moment comparison to this fixed polynomial and note that $H$ has twice the nullity of the square matrix $G$.

## 3. Finding a pair of projections

Use eigenbases of $X_t,Y_t$ with eigenvalues $x_i,y_j$. In these bases put $a_{ji}=\sum_l |(B_l)_{ji}|^2$. Both row and column sums are bounded by $C$. By (3) the nonnegative matrix
$$
                           P_{ji}=t\,y_j a_{ji} x_i
$$
has column sums $1-x_i$ and row sums $1-y_j$. In particular $\tau X_t=\tau Y_t=\tau D$.

Choose $0<\epsilon<1$ and suppose $\tau D\ge\zeta+2\epsilon$. Choose a large fixed integer $m$ with $1/m\le\epsilon/4$. For some $l\in\{1,\ldots,m\}$ the interval
$$
                    [t^{-b},t^{-a}),\qquad
      a={1\over4}+{l-1\over2m},\quad b=a+{1\over2m}
$$
contains at most $n/m$ of the $x_i$, since these intervals are disjoint when $t>1$. Put $h=(a+b)/2$. Let $U$ retain $x_i\ge t^{-a}$ and $W$ retain $y_j\ge t^{h-1}$. On this pair $P_{ji}\ge t^{h-a}a_{ji}$, so
$$
                    \mathcal E_R(U,W)\le t^{-1/(4m)}.              \tag{5}
$$
Here and below the sums of entries in a rectangle of $P$ are divided by $n$.

The column mass on $U$ is at most $\tau U-\tau D+t^{-1/4}$. It supplies the row mass on $I-W$ apart from the intermediate interval, of mass at most $1/m$, and the entries with $x_i<t^{-b}$ and $y_j<t^{h-1}$, of total mass at most $Ct^{-1/(4m)}$. The required row mass there is at least $1-\tau W-t^{-1/4}$. Consequently
$$
        \tau U+\tau W\ge1+\tau D-2t^{-1/4}-1/m-Ct^{-1/(4m)} .
$$
Choose $t$ large enough, independent of $n$, to make the sum of errors less than $\epsilon$ and (5) smaller than the assumed positive lower bound at $\epsilon$. This contradicts the hypothesis for all sufficiently large $n$. Thus (4) proves (1).

In fact, if for **one** $\zeta_0>0$ a uniform lower bound holds on $\tau U+\tau W\ge1+\zeta_0$, the same argument gives the upper bound $\zeta_0$ on the limiting expected kernel fraction. In that case take $\tau D\ge\zeta_0+\epsilon$ and the same choice of errors.

## 4. Substitution

For fixed $a\ge0$ use the exterior maps of [Catalan moments §5](latin-catalan.md) divided by $\sqrt{a+1}$ as $D_j$. Each realization of (2) in the Gaussian note has rank at most $\binom{2a}a$ times the border rank of the tensor with slices $B_l$. By (1) some realization has rank at least $(1-\zeta-o(1))bn$. Increasing the fixed $a$ after the order limit gives the claimed factor $2(1-\zeta)$.

In the original tensor suppose the test holds uniformly whenever $R$ has orthonormal columns spanning **any** coefficient space of codimension $k=k_n$ in the label space. Then
$$
          \boxed{\quad \underline{\operatorname R}(T)
                       \ge k+(2-2\zeta-o(1))n .\quad}              \tag{6}
$$
Indeed in an approximating sum of $r$ simple tensors, kill the label forms of any $k$ terms by choosing that many independent linear constraints, completing the span if necessary. The surviving coefficient space may be chosen of codimension $k$. If $r<k$ kill all terms. Pass to a convergent subsequence of orthonormal frames at each fixed $n$. The limiting contracted tensor has border rank at most $(r-k)_+$ by the same approximation. This contradicts the uniform lower bound unless (6) holds. The only case of interest is $k$ below the label dimension and a strictly positive limiting lower bound on the contracted rank. This is a border rank statement in the complex Euclidean closure convention.

A useful special case with $n$ labels is the uniform estimate
$$
 \mathcal E_R(U,W)=\tau U\,\tau W\,\tau(RR^*)+o(1)
$$
over all three projections. Then for fixed $\eta>0$ one may take $k=\lfloor(1-\eta)n\rfloor$ and $\zeta=0$ in (6). Indeed $uv\ge u+v-1$ on $[0,1]^2$. It follows that the original border rank is at least $(3-o(1))n$ by decreasing $\eta$. This three-projection estimate is an additional condition. Pairwise balance by itself does not give it.

## 5. Checks and dependencies

The [path and regularization checker](code/check_codex_latin_catalan.py) tested 18 kernel polynomials, 2,670 isotropy entries, 48 wedge ranks, 21,840 cut inequalities on small complete blocks, 240 planar sums and 948 sums with interlaced pairs. The [operator checker](code/check_codex_latin_gaussian.py) tested 162 complex pair projections, 18 four-vertex contractions, 54 tree traces and 200 dimension comparisons. It distinguished a wrong transpose in 17 cases. These are local calculations, with floating-point tolerances for the complex matrices. The uniform limits, the selection of large blocks and the border rank substitution are hand arguments.

The [thinning application](latin-thin-rank.md) gives an unconditional consequence of ordinary scarcity on a dense actual subtable. Deriving ordinary scarcity from the witness budget uses the separate inputs specified in [ordinary scarcity §1](ordinary-scarcity.md).
