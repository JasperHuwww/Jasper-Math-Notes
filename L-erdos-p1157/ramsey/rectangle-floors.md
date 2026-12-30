# An absolute coefficient for every outer rectangle

[JOINT PROOF, provisional hand proof] We sharpen the path bound of [pivot transfer §2](pivot-transfer.md) and localize the resulting numerical bounds by [single sign factors](single-sign-factors.md). The coefficient in [local centres §1 (2)](../local-centres.md) could depend on the sequence and the minimum side density. Here the coefficient of area is absolute. This statement concerns the outer sign at the given output. See [simultaneous ranks](../simultaneous-ranks.md) for a qualitative result also covering the adjacent signs under a stronger count hypothesis.

## 1. Statement

Use the half regime, a partial Latin square of order $n$ with $(1/2+o(1))n^2$ edges, $N=o(n^3)$ four-edge sets on at most seven points, and $K_\sigma^Y=o(1)$ for either one fixed sign in [centre split §1](../centre-split.md). Write $g=2G-1$ on $X\times Z$, $\lambda_j=\sigma_j(g/n)$, $B_A(l)=\sum_{j\le l}\sigma_j(A/n)^2$, always padding by zero. Use probability on the **original** triangles
$$
      (a,s,t),(i,b,t),(i,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0,
$$
and let $m$ count their full multiplicity at $(a,b,c)$. For $1\le l\le n$ suppose $\sqrt l\,\lambda_{l+1}=o(1)$. Write $D$ for the first $l$ terms of $g$ in entry scale. The rows below give sufficient hypotheses and coefficients.
$$
\begin{array}{c|c|c}
 \text{vanishing sign} & \text{extra hypotheses} & \beta\\ \hline
 + & m=O_{\Pr}(l) & 1/3+1/150000\\
 - & m,\ n/m=O_{\Pr}(l) & (\sqrt5-1)^2/36\\
 - & m=O_{\Pr}(l),\ N=O(n^2) & 1/1032
\end{array}
$$
The first row includes the improvement in [cycle projection §§1–5](cycle-projection.md). In the second row both random variables divided by $l$ are tight. Uniformly on all moving rectangles $R=I\times C\subseteq X\times Z$,
$$
 \boxed{\quad B_{1_Rg}(l)\ \ge\ \mathbb E 1_R D^2-o(1)
                \ \ge\ \beta\, |R|/n^2-o(1).\quad}               \tag{1}
$$
The errors are additive in the full denominator. In the first two rows some such $l=o(n)$ always exists. At a prescribed possibly unseparated rank $j$ satisfying the tightness condition, the lower bound on $B_{1_Rg}$ holds at $\lceil A j\rceil$ for every $A\to\infty$.

## 2. Two pairings on the full law

For the proof put $B=B_g(l)$, and use [pivot transfer §§1–2](pivot-transfer.md) with its normalization
$$
 W=g(p,c)g(a,z),\quad z=P_b p,\quad Q_\tau=2\mathbb E_p1_{A_b}(p)W,
 \quad Q_*=n^{-3}\sum_\tau Q_\tau .
$$
If $m=O_{\Pr}(l)$, then
$$
       n^{-3}\sum_\tau(|Q_\tau|-B)_+=o(1),\qquad
                   |Q_*|\le B/8+o(1).                            \tag{2}
$$
In pivot transfer (1) truncate to $m\le H l$ at fixed $H$. Each telescoping error has second moment there at most $4H l\lambda_{l+1}^2=o(1)$. Outside use the bounded score and send $H\to\infty$ after the limit. The squared row and column estimates of its (2) are unchanged. For the occupied sign this gives $1/3$ by centre split (1). Apply [cycle projection (1)](cycle-projection.md) for the stated improvement. Its grid argument uses the telescoping comparison above and does not depend on §4 here. For the third row use [two report deletion (1), §3](two-report-deletion.md). On at least $1/2-o(1)$ of the original law the agreement fraction is at least $1/2$ and $Q_\tau\ge1/1032-o(1)$ in mean deficit there. Thus (2) suffices for that row too.

For the second row keep both orientations and all occurrences. Write $\int$ for the sum over $\tau,p\in A_b$ divided by $n^4$, and put
$$
  I=F(p,s),\qquad J=H(s,z),\quad X_0=g(p,t),\quad X_1=g(i,z),
  \qquad U_a=F(a,s)f(p,s)X_0,\quad U'_c=H(s,c)h(s,z)X_1.
$$
On this domain $X_1=-X_0$ up to negligible mass. By centre split (3),
$$
      K_+-K_-=\int I X_0 1_{\{W=-1\}}+o(1)
              =\int J X_1 1_{\{W=-1\}}+o(1).
$$
The integrals of $I X_0,J X_1$ vanish by the cut of $g$ at each $b,s$, using that $t$ and $i$ each occur without repetition at that pair. Therefore
$$
           -\frac12\int W(U_a+U'_c)=4(K_+-K_-)+o(1).             \tag{3}
$$
This avoids a separate estimate for the exceptional mixed probes.

## 3. Averaging the auxiliary label

Assume only $n/m=O_{\Pr}(l)$ for this step. Choose the columns in [scale transfer §3](../scale-transfer.md) for the selection $m\ge n/(Hl)$ at fixed $H\ge1$. Thus $C^{ab}(p,s)$ equals $1_{A_b}(p)W$ at a selected triangle with key $a,b,s$ and is zero otherwise. The key determines the triangle. At fixed $a,b$ the number of $c$ is at most $Hl$ since each uses at least $n/(Hl)$ of the at most $n$ original occurrences. In particular the matrix has rank at most $Hl$. Put
$$
                 C_a(p,s)=\mathbb E_b C^{ab}(p,s).
$$
We have the important bound
$$
       |C_a(p,s)|\le F(a,s)/8+o_{L^1(a,p,s)}(1)                 \tag{4}
$$
in mean positive excess. Indeed for $t=P_s a$ the absolute value is at most
$\mathbb E_b H(b,t)(1-F(a,b))F(p,b)$. At fixed $a,s$ remove $F(p,b)$ at its factor $1/2$ in absolute mean over $p$ by cut. The remaining common-neighbour count is $1/4+o_{L^1(a,t)}(1)$ by cut again. Each $a,t$ has at most one $s$. All terms are bounded and the estimate is uniform over the selection.

Use the path with independent label $j$ from pivot transfer (4), with variables $a,j,p,s$, $u=P_j a,z'=P_j p,x=T_s u$, $F(a,s)=1,G(p,u)=0$. Write $\int_{\rm path}$ for its $n^{-4}$ integral. By (5)–(7) of that note,
$$
 \int_{\rm path}1=1/32+o(1),\qquad
 \int_{\rm path}D(x,z')^2=B/32+o(1).
$$
To pair $C_a$ against $g(x,z')-D(x,z')$ expand the $b$ average first. Each fixed $a,j,b$ gives a restricted test of rank at most $Hl$ on separately injected axes, so the cost is at most $\sqrt{Hl}\lambda_{l+1}=o(1)$. We require no rank bound for $C_a$ itself. Now (4) gives $\int_{\rm path} C_a^2\le1/(64\cdot32)+o(1)$, hence
$$
             \left|\int_{\rm path} C_a g(x,z')\right|
                            \le\sqrt B/256+o(1).
$$
The mean error of (4) has bounded load on paths, since each $a,p,s$ has at most $n$ choices of $j$. Replacing $g(x,z')$ by $U_a(p,s)$ costs at most $E_X/4+o(1)$ because each path error costs twice the absolute test value. Here $E_X,E_Z$ are as in scale transfer (4).

The path weight is $F(a,s)(1-m_a(p))/16$ up to vanishing absolute mean error, where $m_a(p)=2\mathbb E_s U_a(p,s)$. Multiply by 16. Removing the bias costs at most
$$
      \mathbb E_{a,p,s}|m_a(p) C_a(p,s) U_a(p,s)|
       \le \mathbb E_{a,p}|m_a(p)|/16+o(1)
       \le 4E_X+o(1)
$$
by (4), degree concentration at $a$ and [missing paths §4](../missing-paths.md). Thus the selected pairing is bounded in absolute value by $\sqrt B/16+8E_X+o(1)$. The omitted mass tends to zero as $H\to\infty$ after the host limit. The dual computation exchanges $X,Z$ including all tester data. By (3) and [scale transfer (4)](../scale-transfer.md) we obtain
$$
   4|K_+-K_-|\le \sqrt B/16+4(E_X+E_Z)+o(1)
               =\sqrt B/16+Q_*+16K_-+o(1).                       \tag{5}
$$
For $K_-=o(1)$, centre split (1) and (2) above now yield
$$
        \frac1{48}\le\frac{\sqrt B}{16}+\frac32 Q_*+o(1)
                    \le\frac{\sqrt B}{16}+\frac{3B}{16}+o(1).
$$
The positive solution of $3x+9x^2=1$ is $(\sqrt5-1)/6$. This proves the second row on the whole grid.

## 4. Induced blocks and the rank comparison

After subsequence extraction take $L$ as in [single sign factors §1](single-sign-factors.md), with $J=Dg$ entrywise, so $\|J-L\|_\square=o(1)$. For any fixed $\epsilon>0$ its §5 gives balanced types in a fixed group of size $q=2^d$ (possibly one) such that $L$ has normalized $L^2$ distance at most $\epsilon+o(1)$ to a table on the type rectangles. Apart from $o(n^2)$ edges we have $u(x)+v(y)+w(z)=0$.

For each fixed $a_0,b_0$ in the group take the induced host on
$$
                 X_{a_0},\quad Y_{b_0},\quad Z_{a_0+b_0}
$$
padding by isolated vertices to the largest class size $n'=n/q+o(n)$. Let $R_0$ be the corresponding rectangle on $X,Z$. Each shadow agrees with the original on its rectangle outside $o(n^2)$ cells by the type equation. These hosts still have density tending to half by cut, satisfy the same count hypothesis and have $K'_\sigma=o(1)$. Indeed all occupied crosses in a reversal were occupied originally, and a changed centre costs at most $n^2$ choices for the other two labels. This also handles the missing sign.

Use $m'$ for the multiplicity in this block. Only $o(n^3)$ of its triangles have a formerly occupied outer pair since each changed pair has at most $n$ lifts in that role. On every other triangle $m'\le m$ because all other block representations of those same three holes are original as well. Thus upper tightness passes at any $l'\ge l$. For reciprocal tightness first omit the triangles with $m<n/(Cl)$ for fixed large $C$. There are at most $Cl n^2$ distinct original tips at the remaining multiplicities. Those with $m'<n/(Hl)$ contribute at most $(C/H)n^3$ block triangles. Since $q$ is fixed, first choosing $C$ large and then $H$ large proves reciprocal tightness in the block at any $l'\ge l$. When $l>n'$ simply use full rank there, for which both tightness conditions are automatic.

Choose $a_n\to\infty$ slowly with $a_n l\lambda_{l+1}^2=o(1)$. If $n'\le a_n l$ take full rank. Otherwise choose a separated block rank $l'\in[l,a_n l]$ by dyadic subdivision for the sign $g'$ in the block. Indeed the sum of $k\sigma_{k+1}(g'/n')^2$ over dyadically spaced $k$ is bounded by twice the total squared norm. The whole-grid estimate of §§2–3 in the block now gives
$$
       \sqrt\beta-o(1)\le\sqrt{B_{g'}(l')}
              \le \frac{\|1_{R_0}D\|_{\rm F}}{n'}
                     + \frac n{n'}\sqrt{l'}\,\lambda_{l+1}+o(1).
$$
Here $\|\cdot\|_{\rm F}$ uses raw sums. In the last inequality use the triangle inequality for the norm of the first $l'$ singular values in Euclidean norm. The restricted residual has raw operator norm at most $n\lambda_{l+1}$, and the changed shadow and padding cost $o(n')$ in raw Frobenius norm. In particular we did not multiply the error in the changed shadow by $\sqrt{l'}$. Thus the average of $D^2$ on each such rectangle is at least $\beta-o(1)$.

We have $\|D^2-J\|_\square\le\sqrt l\,\lambda_{l+1}$ by testing the residual against a restricted head. The same lower bound on each block average therefore holds for $L$. Projection onto the block means is the best squared approximation by this table, so
$$
               \mathbb E(\beta-L)_+\le \epsilon+o(1).
$$
Send $\epsilon$ to zero after the host limit. All rectangles are now covered by the cut bounds, including any rectangle chosen before extraction. Finally the rank of $1_R D$ is at most $l$. The variational bound
$$
    B_{1_Rg}(l)\ge 2\mathbb E1_R Dg-\mathbb E1_R D^2
                 =\mathbb E1_R D^2+o(1)
$$
proves (1). The argument on subsequences suffices by contradiction.

## 5. Choosing one rank

Given tightness at $j$, the dyadic argument above supplies a separated rank between $j$ and $\lceil A j\rceil$, or full rank if the upper endpoint reaches $n$. In the first row one can take $j=\max(1,\lceil M\rceil)$ where $M=n^{-3}\sum m^2$. The same choice works in the third row. In the second row take
$$
            j=\max(1,\lceil M\rceil,\lceil B_\#/n^2\rceil),
            \qquad B_\#=\#\{(a,b,c):m(a,b,c)>0\}.
$$
Indeed the two means on original occurrences are $(8+o(1))M$ and $(8+o(1))B_\#/n^2$, respectively. By [octahedron diamonds (6)](octahedron-diamonds.md) we have $M=o(n)$ and by [two representation tests §4](../two-representation-tests.md) we have $B_\#=o(n^3)$. This justifies $j=o(n)$ and one may take $A\to\infty$ slowly enough to retain a sublinear rank. A lower bound on $B_{1_R g}(\lceil A j\rceil)$ with the stated absolute coefficient need not automatically hold at $j$.

For each fixed $L_0>0$ the sum of $\sigma_i(1_R g/n)^2$ over singular values greater than $L_0/\sqrt n$ is therefore at least $\beta |R|/n^2-o(1)$, uniformly in $R$. The omitted contribution to the first $l$ terms is at most $lL_0^2/n$. This is conditional on a vanishing centre sign and gives no strict half gap.


[DATA] [Finite checks](check_single_sign_factors.py) keep the sign defects and the linear cut terms in (3) on 8,865 records, verify 19,243 auxiliary column envelopes before the cuts, reorder the averages on 10,125 path terms and check 1,140 rectangular rank comparisons. The exact bracket for the second-row coefficient is $(.042440,.042442)$. See also [cycle projection](cycle-projection.md) for the numerical test in the first row. No finite grid computation certifies the cut limits.
