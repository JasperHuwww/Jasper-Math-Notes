# Alternating returns forced by one Gram matrix per actual matching

[PROOF, provisional hand proof, 2027-01-01 UTC] This combines the order comparison of [short triangle reversal](../short-triangle-reversal.md) with the signed tests of [transported spectrum](../transported-spectrum.md). The earlier bounds in [transported rank](../transported-rank.md) use only short missing targets. The improvement here allows an actual-witness alternative. No positive lower bound on the common mass in [transported fourth](../transported-fourth.md) is assumed.

## 1. A measured test on partial Latin tables

Let $T$ be a partial Latin table on three $n$-sets, $n\ge1$. Write $F,G,H$ for its Boolean pair shadows on $XY,XZ,YZ$, and $f,g,h$ for twice those shadows minus one. For each $z$ index the actual entries through it by $i=(x_i,y_i,z)$ and let $d_{ik}=f(x_i,y_k)$ within that matching. Set
$$
 q=\sum_z\sum_{i\ne k}1_{\{d_{ik}=d_{ki}=1\}},\qquad
 b=1/n+q/n^3.
$$
Both crosses give actual new entries, distinct from each other by pair uniqueness and different from the two on the matching. They use at most two new vertices. Thus $q\le12N$ for the number $N$ of unordered four-entry sets on at most seven physical vertices. We keep the cost of coincident indices in $b$.

Let $P,Q$ be symmetric entrywise nonnegative substochastic positive semidefinite matrices on $X,Y$. Restrict both to each actual matching in row and column coordinates respectively. Denote the two block diagonal matrices by $A,B$, acting on all the actual entries. In particular $A_z(i,j)=P(x_i,x_j)$ and $B_z(j,k)=Q(y_j,y_k)$. Put
$$
 D=AB,\qquad
 e=n^{-2}\sum_{z,i,k}D_z(i,k)1_{\{d_{ik}=-1\}},\qquad
 k_0=\operatorname{tr}P,\quad r_0=\operatorname{tr}Q^2 .
$$
Here and below ordinary traces have no normalization. Let $W$ be any block diagonal positive semidefinite real symmetric matrix on the same entries, with $W_{ii}\le1$. It may have negative off-diagonal entries. Assume
$$
       \operatorname{tr}(DW)\ge a n^2,\qquad
       \operatorname{tr}W^2\le l n^3,\qquad a>0.                  \tag{1}
$$
In this setting $a\le1$ and $l>0$. Then
$$
 \boxed{\quad 1\ll_a l\left(k_0^{2/3}r_0^{1/3} e^{4/3}
                                  +k_0^2 r_0 b^2\right).\quad}   \tag{2}
$$
The reversed order gives the same conclusion with the two roles swapped if the signs are also transposed. For example, at $k_0,r_0\le K$ and fixed $a$, either $e\gg_a (lK)^{-3/4}$ or $b\gg_a (lK^3)^{-1/2}$. The latter gives actual four-sets if the diagonal term can be absorbed.

## 2. A lower bound stable under restriction

For any set of remaining vertices take **principal restrictions of the two factors** $A,B$ and of $W$, reusing their letters. Recompute $D=AB$ on that set. A deleted vertex costs at most three in the trace in (1). Indeed it can be the first, middle or last vertex of a path $A_{ij} B_{jk}$, each role of total mass at most one by the row and column bounds. Also $|W_{ik}|\le1$. Thus after at most $a n^2/6$ deletions, $\operatorname{tr}(DW)\ge a n^2/2$.

Let $t=\operatorname{tr}(D^2)/n$. At every such stage
$$
       t\ge a^4/(16l).                                           \tag{3}
$$
Indeed, Hilbert--Schmidt Cauchy on $W^{1/2},W^{1/2}D$ gives
$$
 |\operatorname{tr}(DW)|^2
   \le \operatorname{tr}W\,\operatorname{tr}(W A B^2 A)
   \le \operatorname{tr}W\,\operatorname{tr}(W A B A).
$$
The second step uses $0\le B^2\le B$ in operator order. Another Cauchy bounds the square of the last trace factor by $\operatorname{tr}W^2\,\operatorname{tr}((A B A)^2)$. The second factor equals $\operatorname{tr}((B^{1/2}A^2B^{1/2})^2)\le\operatorname{tr}(D^2)$ by $A^2\le A$ and monotonicity of the squared trace norm on positive semidefinite matrices (expand the trace of the difference of squares). Principal restrictions cost nothing in $\operatorname{tr}W^2$ and $\operatorname{tr}W\le n^2$. This proves (3). In particular it is the return sum $\sum_{i,k}D_{ik}D_{ki}$ that is bounded below, even for noncommuting factors.

## 3. Repeated restriction at the current return scale

First discard the vertices with $A_{ii}>L=12 k_0/(an)$. Their number is at most $a n^2/12$ since $\operatorname{tr}A\le n k_0$. Positivity in (1) ensures $k_0,r_0>0$. Throughout, $\operatorname{tr}B^2\le n r_0$ by the matching property.

At a given stage and for $0<p<1$ remove all vertices $k$ with
$$
                (BAB)_{kk}>\frac{\sqrt{r_0t}}{pn}.
$$
This costs at most $pn^2$ vertices since
$$
 \operatorname{tr}(BAB)
  =\operatorname{tr}((B^{1/2} A B^{1/2})B)
  \le\sqrt{\operatorname{tr}(D^2)\operatorname{tr}B^2}
  \le n\sqrt{r_0t}.
$$
On the remaining set, every new entry of the product is at most
$$
              M=\left(\frac{L\sqrt{r_0t}}{pn}\right)^{1/2}.
$$
In fact the old entry satisfies $(AB)_{ik}^2\le A_{ii}(BAB)_{kk}$ by Cauchy in the $A$ inner product. Removing middle vertices only decreases entries. In the new return sum charge pairs with one negative direction to that direction and bound the other factor by $M$. A negative direction has total product weight at most $n^2 e$ even after all restrictions. There are at most $n^2+q$ ordered pairs with two positive signs, counting repeats. Therefore
$$
 t_{\rm new}\le 2nMe+n^2M^2 b
     \ll_a k_0^{1/2}r_0^{1/4} e\,t^{1/4}p^{-1/2}
                             + k_0\sqrt{r_0}\, b\,t^{1/2}p^{-1}.   \tag{4}
$$
This uses the actual signs in the original table throughout.

Take $c=a(1-2^{-1/2})/12$ and
$$
      T_0=C_a(k_0^{2/3}r_0^{1/3}e^{4/3}+k_0^2 r_0 b^2)
$$
with $C_a$ sufficiently large. Whenever $t>T_0$ choose $p=c\sqrt{T_0/t}$. The two terms in (4), divided by $t$, are bounded up to constants depending on $a$ by $C_a^{-3/4}\sqrt{T_0/t}$ and $C_a^{-1/2}$ respectively. Hence $t_{\rm new}\le t/2$. For any finite prefix of these operations the fractions removed sum to at most $c/(1-2^{-1/2})$ by reading backwards from the last pre-removal value $t>T_0$. The total budget in §2 is respected. The procedure reaches $t\le T_0$ in finitely many steps since $T_0>0$. Equation (3) gives (2). The changing threshold avoids a factor logarithmic in the initial trace.

## 4. A Gram matrix from just one extra label

Use the raw page tests of [transported degree §§1–2](../transported-degree.md) and [transported overlap §§1–4](../transported-overlap.md). Set
$$
     v=\Delta+S_0+S_1,\qquad u=S_2+S_*,\qquad
     \Delta=(1/2-|T|/n^2)_+ .
$$
Here $S_j$ is the maximum one-shift success in a page after $j$ fresh matching transports, and $S_*$ is the seven-slot target with one independent eight-slot shift, all with the actual hits included. Take $P,Q,C$ to be $J/n^4$ on $X,Y,Z$ respectively. For instance $P=n\mathbb E_D\lambda_D\lambda_D^\top$ for the raw $X$ page $\lambda_D$ with uniform three-letter key $D$. All three matrices satisfy the hypotheses for $P$ in §1. They have trace $K=\mathcal N/n^4$, where $\mathcal N$ counts ordinary ordered cubes with repetitions. Write $r$ for the maximum of their squared Frobenius norms, so $r\le K$.

Here are the precise prior hand-proof inputs, with all axes allowed.

* The mean absolute degree error from half is $O(v)$ on each part. For any restriction of the raw law to a fixed set, the mean square of its signed degree against a uniform opposite letter is $O(v)$. This follows from [transported degree (1)–(2)](../transported-degree.md) by restricting both draws, bounding the signed correction by the mean absolute degree error, and using monotonicity of the positive test. Write $V$ for the maximum such signed mean square. No factor $1/2$ is included in our signs.
* For a raw transition on one part from the corresponding coordinate of an actual entry, the signs of its new endpoint against the two unchanged coordinates are opposite outside mass $O(v)$, with the original entries weighted by $1/n^2$. The total mass of a negative four-corner product on any shadow, using its two raw transitions with uniform starting pair, is $O(\sqrt v+u)$. The row sum of each transition is bounded below by an absolute positive constant outside $o(n)$ letters as $v\to0$. See [transported overlap §§2,4](../transported-overlap.md), multiplying the pair matrices there by $n$.

The following verification is in the regime $v+u=o(1)$ and needs no hypothesis on $q$.

First, the $e$ of §1 is $O(\sqrt v+u)$. On a path $i,j,k$ the first cross $d_{ij}$ is negative except on mass at most $S_0$ since $G(x_i,z)=1$ and the middle entry is actual. The other cross $d_{jk}$ similarly costs $S_0$ since $H(y_k,z)=1$. Failure of $d_{ik}=d_{ij}d_{jk}$ costs at most the $XY$ four-corner defect. Indeed $x_j,y_j$ fix $z$ and the other row and column then determine the two endpoints, exactly as in [transported fourth (4)](../transported-fourth.md). These are bounds under the same path weights.

Define on each matching
$$
  w_i(a)=\sqrt{C(z,a)}g(x_i,a),\quad
  \widetilde w_i(a)=-\sqrt{C(z,a)}h(y_i,a),\qquad
  W_z(i,k)=\langle w_i,w_k\rangle .
$$
Use their direct sum for $W$. Every squared norm equals $m_z=\sum_a C(z,a)\le1$. The sum of $\|w_i-\widetilde w_i\|^2$ over entries is $O(vn^2)$ by the opposite-sign input. Also
$$
       \sum_{z,i,j} A_z(i,j)\|w_i-w_j\|^2
                      \ll (\sqrt v+u)n^2.
$$
This is at most four times the unnormalized $XZ$ four-corner defect since $g(x_i,z)=g(x_j,z)=1$. The corresponding $B$ estimate uses $\widetilde w$ and $YZ$. By the row and column sum bounds and the squared triangle inequality, along the full paths we obtain
$$
       \sum_{z,i,k} D_z(i,k)\|w_i-w_k\|^2
                     \ll(\sqrt v+u)n^2.                          \tag{5}
$$
This uses the **same** alternative label $a$ at both ends and when changing axes.

For the total norm contribution, write $m^P_x=\sum_s P(x,s)$. The row sum of $A$ at an entry $(x,y,z)$ is $\sum_s P(x,s)G(s,z)$. Its difference from $m^P_x/2$ has mean square $O(v)$ in $1/n^2$ units on the entries. To see this extend the nonnegative square to all $x,z$. Cauchy with the weights $n\lambda_D(x)$ of mean at most one gives
$$
 \mathbb E_{x,z}\left(\sum_s P(x,s)g(s,z)\right)^2
 \le \mathbb E_{D,z}\|\lambda_D\|_1
             \left(\sum_s\lambda_D(s)g(s,z)\right)^2\le V .
$$
Use $Q,H$ on the other side. Outside $o(n^2)$ entries both row sums and $m_z$ are bounded below. There are at least $(1/2-o(1))n^2$ entries. Thus the product of those three quantities sums to $\gg n^2$. This sum is $\sum D_z(i,k)m_z$ by summing first around the middle vertex. Subtract half (5) to obtain the first bound of (1) with an absolute constant $a>0$.

For the second bound of (1), put $r_{xs}(a)=g(x,a)g(s,a)$. Extending the sum of squares to all $x,s,z$ gives
$$
 \operatorname{tr}W^2
   \le \sum_{x,s} r_{xs}^\top C^2 r_{xs}
   \le \sum_{x,s} r_{xs}^\top C r_{xs}
   = n\sum_{x,s}\mathbb E_E
         \left(\sum_a\lambda_E(a)g(x,a)g(s,a)\right)^2
   \le 4 V n^3 .
$$
Here $E$ is a $Z$ key. For each fixed $s$ split its law by $g(s,a)=\pm1$ and apply the restriction input to the two pieces. This is the covariance estimate of [transported spectrum §3](../transported-spectrum.md) on just the required coordinates, with no row normalization. In particular $l\ll v$. We need neither the punctured term of its Laplacian nor an additional seven-slot success estimate.

## 5. Consequences with distinct targets

Combining (2) and §4, for sufficiently small $v+u$,
$$
  \boxed{\quad 1\ll v\left(K^{2/3}r^{1/3}(\sqrt v+u)^{4/3}
                                + K^2 r (1/n+q/n^3)^2\right).\quad}       \tag{6}
$$
In particular for $K v(\sqrt v+u)^{4/3}=o(1)$, $v+u=o(1)$ and $K^3 v=o(n^2)$, one has $N\gg n^3/(K^{3/2}\sqrt v)$. The conclusion applies at every choice of pivot orientation. Each orientation can use its own $r_0$ and measured $e$ in (2).

Let $R=1+K$ and $U_l$ count distinct missing targets with all three pairs occupied and with cost at most $l$ in the unpinned free-group presentation of [transported overlap §5](../transported-overlap.md). Its Cauchy bounds and [transported rank §4](../transported-rank.md) give
$$
 v\ll\Delta+K/n+\sqrt{rU_{11}/n^3},\qquad
 u\ll K/n+\sqrt{rU_{15}/n^3}.
$$
Consequently, unconditionally on partial Latin tables,
$$
 \boxed{\quad R^{3/5}\Delta+\frac{R^{8/5}}n+
 \frac{R^{11/5} U_{11}+R^{8/5} U_{15}+R^{6/5} N}{n^3}\gg 1 .\quad}       \tag{7}
$$
Indeed, were the left side tending to zero, we would have $v=o(R^{-3/5})$, $u=o(R^{-3/10})$ and $b=o(R^{-6/5})$, contradicting (6). In particular when $\Delta=o(R^{-3/5})$ and $R=o(n^{5/8})$, either $U_{11}\gg n^3/R^{11/5}$, or $U_{15}\gg n^3/R^{8/5}$, or $N\gg n^3/R^{6/5}$, with the alternative allowed to depend on the table. At $N=O(n^2)$ the third contribution in (7) is absorbed by the second term. Only the $N$ alternative guarantees actual fourth entries here. The other two give loose triangles with short proofs, without a pair between their tips.

The earlier inequality without $N$ remains useful for arbitrary counts and when the measured punctured second moment is small. Neither bound proves a strict half gap or general BES.

## 6. A stronger bound for nonnegative factors

[PROOF, provisional] Suppose in addition that $P,Q$ have completely positive factorizations, i.e. real Gram representations with **entrywise nonnegative** factors. This holds for the raw pages. Put
$$
     s=n^{-2}\sum_{z,i,k} B_z(i,k)1_{\{d_{ik}=1\}},\qquad
     k_1=\operatorname{tr}Q,\qquad \epsilon=e+s.
$$
Under (1) we have
$$
          \boxed{\quad 1\ll_a l k_1 \epsilon^2(1+k_1 b).\quad}      \tag{8}
$$
There is no trace of $P$ in (8). It uses the disagreement of the desired direction signs for one step and two steps. The pairing takes place **before** forgetting the common column key.

Write the restriction of $Q$ as $B=\sum_v b_v q_v q_v^\top$, where $q_v$ is a probability vector, $b_v>0$, and each vector is supported on just one matching. This follows by copying the factors separately into each matching and absorbing each nonzero column sum squared into its coefficient. Use
$$
       \sum_v b_v\|q_v\|_2^2=\operatorname{tr}B\le n k_1,
       \qquad \sum_v b_v q_v=B{\bf 1}\le{\bf 1}.
$$
For $L=16 k_1/(a n)>0$ set to zero the individual coordinates $q_v(i)>L$. The lost mass with weights $b_v$ is at most $nk_1/L$. Drop columns retaining mass below $1/2$. For the others divide the retained vector by its remaining mass and multiply $b_v$ by the square of that mass, reusing $q_v,b_v$ for the updated values. Then $q_v(i)\le 2L$ and the new matrix $B_0$ is bounded entrywise by $B$. The loss in total matrix mass is at most $2nk_1/L=a n^2/8$, since losing mass $\delta$ from a probability vector costs $1-(1-\delta)^2\le2\delta$ or costs one when $\delta>1/2$. The loss from $D$ to $D_0=AB_0$ is at most the same by the column sums of $A$.

With the same $v,i,k$ the two weights for $B_0$ and $D_0$ are respectively
$$
                 b_v q_v(i)q_v(k),\qquad b_v(A q_v)_i q_v(k).
$$
When $d_{ik}=1$ charge their minimum to the first, and otherwise to the second. Summing out $k$ gives the exact bound
$$
            \sum_v b_v\sum_i \min(q_v(i),(Aq_v)_i)
                       \le (s+e)n^2.
$$
The two arguments are at most $2L$ by the row sum bound. Consequently
$$
                \operatorname{tr}(AB_0)
             =\sum_v b_v\langle q_v,Aq_v\rangle
             \le 2L\epsilon n^2.                                 \tag{9}
$$
This avoids a square root from comparing two paths restricted to the common part of $A,B$.

## 7. Removing just the costly pairs of keys

Write $A=UU^\top$ and $B_0=VV^\top$, with columns $\sqrt{a_u}p_u,\sqrt{b_v}q_v$ as in §6, and put $S=U^\top V$. Both $U,V$ are Euclidean contractions by symmetry and the row bounds on $A,B_0$. We have
$$
        D_0=USV^\top,\qquad
        \|S\|_{\rm F}^2
       =\sum_{u,v}a_u b_v\langle p_u,q_v\rangle^2
       =\operatorname{tr}(AB_0).
$$
The last quantity is positive since otherwise $D_0=0$, contradicting (1) and the loss bound. Put $M=16 L\epsilon/a>0$ and set $S_{uv}$ to zero whenever $\langle p_u,q_v\rangle>M$. Call the result $S'$ and put $D'=US'V^\top$. Each original pair contributes total mass $a_u b_v\langle p_u,q_v\rangle$. Therefore removing these pairs costs at most $\|S\|_{\rm F}^2/M\le a n^2/8$ by (9). Also
$$
       0\le D'_{ik}\le M
          \left(\sum_u a_u p_u(i)\right)
          \left(\sum_v b_v q_v(k)\right)\le M.
$$
In particular $\operatorname{tr}(D'W)\ge a n^2/2$. The matrix $S'$ need not arise from principal restrictions or from a new incidence table.

We need a return inequality that survives this particular operation. Two applications of Cauchy as in §2 give
$$
 \begin{split}
 (\operatorname{tr}(D'W))^2
   &\le \operatorname{tr}W\,\operatorname{tr}(W U S' V^\top V S'^\top U^\top)
    \le \operatorname{tr}W\,\operatorname{tr}(W U S'S'^\top U^\top),\\
 (\operatorname{tr}(D'W))^4
   &\le (\operatorname{tr}W)^2 \operatorname{tr}W^2
                     \operatorname{tr}((S'S'^\top)^2).
 \end{split}
$$
The last inequality uses $\|U S'S'^\top U^\top\|_{\rm F}\le\|S'S'^\top\|_{\rm F}$. By **entrywise** comparison on the remaining two factors,
$$
        \operatorname{tr}((S'S'^\top)^2)
              \le \operatorname{tr}(S'S^\top S'S^\top)
              = \operatorname{tr}((D')^2).
$$
Thus the original endpoints still suffice even though the middle pairs have been restricted. Summing by actual signs as in §3 and using $D'\le D$ entrywise proves
$$
     \frac{a^4 n}{16l}\le \operatorname{tr}((D')^2)
                          \le 2n^2 e M+n^3 b M^2 .
$$
Substitution gives (8). One may keep $e\epsilon$ in place of $\epsilon^2$ in its first term.

## 8. The square-root scale for actual pages

In §4 the raw laws give the required nonnegative factors, and $s\le S_0$ since $H(y_k,z)=1$ in the matching of $i$. The bound $e\le\eta_{XY}+2S_0$ uses the raw $XY$ four-corner defect $\eta_{XY}$. Consequently when $v+u$ is sufficiently small we have
$$
     \boxed{\quad 1\ll vK(\sqrt v+u)^2
                  \big(1+K/n+K q/n^3\big).\quad}                  \tag{10}
$$
This also holds with $\eta_{XY}+3S_0$ in place of $\sqrt v+u$ up to an absolute constant. If $v+u=o(1)$ and $K v(\sqrt v+u)^2=o(1)$, the conclusion is
$$
               N\gg \frac{n^3}{K^2v(\sqrt v+u)^2}.
$$
Here $K/n\le1$ by the substochastic trace bound. This implication uses no separate hypothesis about the size of the intersection of two restricted kernels.

Using the target estimates of §5, on **all** partial Latin tables
$$
 \boxed{\quad R^{1/2}\Delta+\frac{R^{3/2}}n+
 \frac{R^2 U_{11}+R^{3/2} U_{15}+R N}{n^3}\gg 1 .\quad}           \tag{11}
$$
If the left side tends to zero then $v=o(R^{-1/2})$, $u=o(R^{-1/4})$, and $K q/n^3=o(1)$, contradicting (10). The contradiction also works with the last term merely bounded, with constants in the remaining lower bound depending on that bound. The two coefficients on $U_{11},U_{15}$ can be replaced by $Rr,\sqrt R\,r$ using the measured $r$ in §5. In particular at $N=O(n^2)$, $\Delta=o(R^{-1/2})$ and $R=o(n^{2/3})$, either $U_{11}\gg n^3/R^2$ or $U_{15}\gg n^3/R^{3/2}$. These are distinct missing targets in the original host. A general conversion of those targets into actual four-sets remains open.

## 9. Comparison and checks

The information argument in [pin logarithm](../pin-logarithm.md) gives a stronger asymptotic short-target scale than (7) or (11) in terms of $K$. See also [shared key](shared-pin.md) for a raw-transition information criterion without a separate $U_7$ term. The measured tests (2) and (8) here apply to the stated general kernels, with no information or page hypotheses. The temporary common-minimum estimate using two steps is superseded by (9).

[Integer checks of §§1–5](check_alternating_gram.py) include 556 tables, 1,668 orientations, 15,230 principal restrictions (2,019 noncommuting), 44,880 cutoffs and 12,618 ordered genuine hits. [Factor checks](check_alternating_factors.py) cover 1,344 page blocks and 700 generic blocks with 2,717 coordinate cuts and 5,425 factor-pair cuts. The inequality comparing the two fourth traces was strict on 1,131 trials. The checks are finite tests of the identities and estimates. Neither the asymptotic claims nor the prior inputs have been formally certified here.
