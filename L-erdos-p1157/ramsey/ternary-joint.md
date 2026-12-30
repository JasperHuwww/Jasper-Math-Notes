# A joint bound for ternary tables with a changing missing colour

[Local proof modulo the two-hit limit and the binary-line estimate. Provisional, priority independent review.]

## 1. Statement

Use the full binary projective Latin lift, arbitrary states, shared ternary readings and original-law errors of [ternary surjective §1](ternary-surjective.md). A table may vary with the two base points and both states. Allow the following sorted multiplicities of its three colours, independently at every ordered pair.

* All tables of types $045,144,225,234,333$.
* Type $135$ if the three cells of the middle colour meet at least two rows and two columns and do not form a permutation.

Here $045$ means the three colours have counts $0,4,5$ in some order. Then, for sufficiently large binary dimension,
$$
                        s+e+\overline\Delta\ge\eta>0                    \tag{1}
$$
for an absolute $\eta$. In particular vanishing mean prediction error and mean within-state pair-reading TV error force $\Omega(M^3b^3)$ distinct monochromatic sails, with $M$ base points and fibre size $b$. There is no state count bound. A vanishing mass of exceptional tables can be changed first. The proof allows combinations outside both [ternary surjective](ternary-surjective.md) and [ternary missing §6](ternary-missing.md). It retains the full lift and shared reading assumptions.

## 2. Row scores

Suppose the left side in (1) tends to zero. Reverse tables by transposition using the more accurate orientation for each pair. Use [ternary pair kernels §§1–4](ternary-pair-kernels.md) without a surjectivity restriction. The limiting pair distribution of tables is transposed on reversal. Write $M_d,N_d,R_d$ for the individual counts of entries, occupied columns and repeated columns of colour $d$, and $B_d$ for the occupied row count. The respective means of the first three at $h,i$ are $m_d(h,i),n_d(h,i),r_d(h,i)$. The symmetric true-colour triple law $\nu_d$ has each pair projection $(m_d/9)\mu^2$. Under the product of $\mu(dh)$ and $\nu_d(di,dj,dk)$,
$$
     r_d(h,i)>0\quad\Longrightarrow\quad n_d(h,j)+n_d(h,k)\le 3           \tag{2}
$$
in all three orders simultaneously, up to null sets. We shall also use [ternary missing §§5,6.1](ternary-missing.md). Their arguments do not need either of the table tests of that note. On a positive subset of any positive set of vertices we may require that almost every ordered internal pair has at most one colour with $r_d(h,i)=0$. This uses the all-inactive exclusion, then the comparison at $n=3$.

Define the individual score $p_d(T)=\min(M_d/2,N_d)$. Call a table striped if its rows are three constant rows of different colours or its columns are three constant columns of different colours. Put $z(T)=0$ for striped tables and $1$ otherwise. Write
$$
 \begin{split}
 P_d(h)&=\int \mathbb E_{T\mid h,j}p_d(T)\,d\mu(j),\qquad
 \rho(h)=\int \mathbb E_{T\mid h,j}z(T)\,d\mu(j),\\
 W_d(h)&=\int m_d(h,j)(n_d(h,j)-3/2)\,d\mu(j),\qquad
 P(h)=\sum_d P_d(h).
 \end{split}
$$
The score is averaged **after** taking the minimum on each table. In $W_d$ the two means are multiplied **after** averaging over the table distribution. No joint factorization of the three-hit law is assumed.

For every allowed table,
$$
 \frac12\sum_d\big(p_d(T)+p_d(T^\top)\big)\ \ge\ 15/4+z(T)/2.             \tag{3}
$$
This is one of the finite inequalities in §7. Transposition therefore gives $\int P\ge 15/4+\int\rho/2$. We prove the reverse strict inequality row by row.

## 3. Varying the occupied-column threshold

For one colour omit its index. On almost every pair $h,i$ set
$$
 u=3-n(h,i),\qquad
 L=\begin{cases}
 \max(3/4,u) & r(h,i)>0,\\
 \max(3/2,u) & r(h,i)=0.
 \end{cases}
$$
Then
$$
          P_d(h)\le L+\tfrac12\|m(i,\cdot)-m(h,\cdot)\|_1 .             \tag{4}
$$
Write $m_j=m(h,j)$ and likewise for $n,r$. Set $q_j=\min(m_j/2,n_j)$, an upper bound on the conditional mean of $p_d$. Use
$$
 f_j=\max(-1/2,(q_j-L)/m_j)\quad(m_j>0),\qquad f_j=-1/2\quad(m_j=0).
$$
We have $|f_j|\le1/2$ and $m_j f_j\ge q_j-L$. On the triple law at this independent centre, $f_j+f_k\le0$.

* If $r_j,r_k>0$, then $n_j,n_k\le u$, so both weights are nonpositive.
* If just $r_j>0$, then $m_k=n_k\le u$, so $f_k=-1/2$. The reverse case is identical.
* If both vanish, $m_j=n_j$ and $m_k=n_k$. When $r(h,i)=0$ both $q$ are at most $3/2$. Otherwise $m_j+m_k\le3$ by (2). If neither weight is clipped at $-1/2$, the sum is at most $1-L(1/m_j+1/m_k)\le0$. A clipped weight suffices by itself.

Multiply by arbitrary nonnegative tests of $h,i$ and use the two equal pair projections to get $\int m(i,j)f_j\,d\mu(j)\le0$. The row replacement gives (4). In the same way (2) yields
$$
             r(h,i)>0\quad\Longrightarrow\quad
                 W_d(h)\le\tfrac32\|m(i,\cdot)-m(h,\cdot)\|_1 .         \tag{5}
$$
This proof is valid even if $m$ vanishes on a positive part of the pair space.

Another useful pointwise bound is
$$
                     W_d(h)\le0\quad\Longrightarrow\quad P_d(h)\le1.52.  \tag{6}
$$
Indeed $2q_j\le m_j\le3q_j$. With $x=q_j$, we have $m_j(n_j-3/2)\ge kx(x-3/2)$, where $k=3$ below $3/2$ and $k=2$ above. The two quadratics $x-(4/15)kx(x-3/2)$ have maxima $121/80$ and $243/160$ respectively. Integrate and use $W_d\le0$.

## 4. A comparison for the three colours together

We claim
$$
                  P(h)\le 27/8+1.01\rho(h)+\frac1{12}\sum_d W_d(h).     \tag{7}
$$
For an individual table put $w_d=N_d-M_d/2$, and write $w^\circ$ for its component orthogonal to the all-ones vector in $\mathbb R^3$. For the mean vectors on a fixed pair put $v=m-3\mathbf1$. Since $\sum m_d=9$,
$$
 \begin{split}
 \sum_d m_d(n_d-3/2)
  &=3\sum_d n_d-27/2+\|v\|^2/2+\langle v,\mathbb E w^\circ\rangle\\
  &\ge\mathbb E\big[3\sum_d N_d-27/2-\|w^\circ\|^2/2\big].
 \end{split}
$$
This is square completion followed by Jensen. The maximum over individual tables of
$$
       \sum_d p_d(T)-\frac1{12}\big(3\sum_d N_d-27/2-\|w^\circ\|^2/2\big) \tag{8}
$$
is $27/8$ for stripes and $631/144<27/8+1.01$ for the others by §7. Integrating gives (7). The square completion is important because (8) alone concerns individual tables.

## 5. Rows with no positive test

Suppose a positive set of vertices has $P\ge15/4+\rho/2$ and $W_d\le0$ for all colours. For each integer $l$ restrict to a positive subset where the three $m_d$ rows have pairwise $L^1$ distances below $1/l$ and all $P_d,\rho$ oscillate by less than $1/l$. This uses the separability in [ternary surjective §5](ternary-surjective.md) and a finite subdivision of bounded scalar ranges. Restrict further by the at-most-one-zero assertion in §2. Choose a pair in the resulting square with all almost-everywhere properties in both directions. Pass to a subsequence on which the scalars converge to common values at both ends, the pair laws converge and each directed zero pattern is fixed. Here and below a positive $r$ need not stay positive in the limit. The $3/4$ case in (4) is applied **before** passing to the limit.

Denote the common limits again by $P_d,\rho,P$. We show $P\le4.04$. If $\min P_d\le1$ this follows from (6). Otherwise for every direction with positive $r_d$ in the fixed pattern we have $P_d\le3-n_d$ in the limit, with $n_d$ the limit column mean in that direction.

* If neither direction has a zero, add all six inequalities and use $\sum_d(N_d+B_d)\ge10$ to get $P\le4$.
* If only one colour $c$ occurs among the zeros, the other colours $a,b$ have four inequalities. In the direction with the zero each table has $M_c=N_c\le3$. Then $N_a+B_a+N_b+B_b\ge7$, giving $P_a+P_b\le5/2$. Apply (6) to $c$.
* If distinct colours have zeros in the two directions, the remaining colour $a$ has $M_a\ge3$ because each of the other counts is at most three. Hence $N_a+B_a\ge4$ and $P_a\le1$, already covered.

These cases give the asserted bound. If $\rho\ge3/5$ then $15/4+\rho/2\ge4.05$. If $\rho\le3/5$ use (7) and $27/8+1.01\rho<15/4+\rho/2$. Both cases contradict the assumed inequality. None of the choices requires a value of a kernel on a measure-zero diagonal.

## 6. Rows with a positive test

Suppose a positive set of vertices has $P\ge15/4+\rho/2$ and some $W_c>0$. Fix this colour and a common positive lower bound for $W_c$ on a positive subset. By (5) restrict to a fixed positive set $J$ with $r_c(h,i)=r_c(i,h)=0$ almost everywhere on $J^2$. Thus the mask of $c$ is a partial permutation there, with the empty case included. For the other colours $a,b$ the finite tests give $p_a+p_b\ge2$ everywhere and at least $5/2$ when $c$ is a partial permutation. Hence
$$
                P_a(h)+P_b(h)\ge2+\mu(J)/2\qquad\text{a.e. on }J.      \tag{9}
$$

As in §5 choose successively smaller positive sets inside $J$ with negligible row distances and scalar oscillations, and with at most one zero in either orientation. On these squares both $a,b$ have positive $r$ almost everywhere in both directions. Take a subsequence so the common row scalars converge. For each colour let $t_d$ be the limit of the mean of $n_d$ over the whole selected square in its own probability normalization. Equivalently this is the limit of the means of $(N_d+B_d)/2$ there. Pass also to the limit $S$ of the probability of $M_c\ge2$ in these same samples. On every such table,
$$
      N_a+B_a+N_b+B_b\ge8,\qquad
      N_d+B_d\ge4-1_{\{M_c\ge2\}}\quad(d=a,b).
$$
Also $N_c=B_c=M_c$. We obtain
$$
          t_a+t_b\ge4,\qquad t_a,t_b\ge 2-S/2,\qquad t_c\ge2S.         \tag{10}
$$

For $d=a,b$, if the common limit $P_d>3/4$, (4) gives $P_d\le 3-t_d$. Indeed the first branch of the maximum is then excluded uniformly on each sufficiently late square, before averaging. Likewise $P_c\le\max(3/2,3-t_c)$. This order avoids averaging a convex maximum in the wrong direction. By (9) and (10), at least one of $P_a,P_b$ is at most $3/4$. Relabel so $P_a\le3/4$. Since $p_a\ge1-z$, we have $\rho\ge1/4$. Now
$$
        5/4<P_b\le1+S/2,\qquad S>1/2,\qquad
        P\le7/4+S/2+\max(3/2,3-2S)\le4.                              \tag{11}
$$
If $\rho\ge11/20$ this is strictly less than $15/4+\rho/2$. For $S\ge13/20$ the middle bound for $P$ in (11) is at most $151/40$, again strictly less than $15/4+\rho/2$.

In the remaining case use the individual inequality
$$
                 p_c\le1+3z/2+(p_a+p_b-2)/2.
$$
For a stripe all three scores are one or all are $3/2$. Off stripes use $M_c\le5$ and $p_a+p_b\ge2$. Therefore, with $\rho<11/20$ and $S<13/20$,
$$
   P\le 3+3\rho/2+\tfrac32(P_a+P_b-2)
     \le 3+3\rho/2+\tfrac32\cdot\frac3{40}
      < 15/4+\rho/2 .
$$
This is the last contradiction. Thus $P<15/4+\rho/2$ almost everywhere. Integrating contradicts (3), proving (1).

## 7. Exact finite inputs and scope

The [checker](check_ternary_joint.py) enumerates all $3^9$ tables. It computes $N,B$ by nonempty columns and rows, counts repetitions directly and uses rational arithmetic. It verifies (3), the total axis minimum ten, the masks and row bounds in §§5–6 and the following maxima of (8).

| Multiplicities | Tables | Maximum |
| --- | ---: | ---: |
| 045 | 756 | $631/144$ |
| 135 as restricted | 2,592 | $33/8$ |
| 144 | 1,890 | $631/144$ |
| 225 | 2,268 | $631/144$ |
| 234 | 7,560 | $631/144$ |
| 333, striped | 12 | $27/8$ |
| 333, other | 1,668 | $33/8$ |

There are 16,746 allowed tables and 12,186 instances of a distinguished partial permutation, counting the empty mask. There are also 88,298 successful comparisons in the denominator-four sample of mixed laws in §3. Only the finite table assertions rely on enumeration. The test for arbitrary mixtures, transposition after restriction to the same square, and the countably generated limit arguments require the proofs.

A stronger candidate $N_a+N_b+3(B_a+B_b)\ge15$ under $R_c=0$ fails on three constant rows of different colours. The proof uses the unweighted lower bound seven on their combined axes in §5. The $135$ restriction keeps a three-cell stripe from lowering the two smaller scores below two and prevents a permutation in $c$ with a singleton partner from breaking (10). The conclusion does not assert unrestricted three-colour sails or an explicit value of $\eta$.

## 8. Extension to the three-cell permutation in 135

[Further local proof, provisional, priority independent review]

We can drop the exclusion of a permutation in §1. The middle colour in a $135$ table now only has to meet two or more rows and two or more columns. The conclusion and other profiles are unchanged. This adds 216 tables. The enlarged check in [the same script](check_ternary_joint.py) passes 16,962 tables and 12,618 partial masks with the same maxima in (8). This extension uses a global deficit comparison in place of the last row-wise step.

### 8.1. A restriction on the mass of high-degree vertices

Keep §§2–4 and write
$$
 A_d(h,j)=\mathbb E_{T\mid h,j}p_d(T),\qquad
 D_d(i)=\int m_d(i,j)\,d\mu(j).
$$
Do not divide this last quantity by nine. For almost every pair $h,i$ and a fixed colour, suppressing the subscript,
$$
  r(h,i)>0\ \text{or}\ n(h,i)\ge2
       \quad\Longrightarrow\quad D(i)\le 5(5/2-P_d(h)).                \tag{12}
$$
In fact on the coloured triple with independent centre, $A(h,j)+A(h,k)\le3$ on either hypothesis. The first is immediate from (2). For the second, if both $r_j,r_k>0$ then both column means are at most one. If both vanish, each score is at most $3/2$. If only $r_j>0$, then $m_k=n_k\le1$ so $A(h,k)\le1/2$ and $A(h,j)\le5/2$. Use the two equal pair projections as in §3. They give
$$
 D(i)\le\int m(i,j)(5/2-A(h,j))\,d\mu(j)
                \le5(5/2-P_d(h)).
$$

For the two other colours $a,b$ put $E=P_a(h)+P_b(h)-2$. Always $E\ge0$. If $D_d(i)>5(5/2-P_d(h))$, then $r_d(h,i)=0$ and $m_d(h,i)=n_d(h,i)<2$. For individual tables with $R_d=0$ the additional finite inequality is
$$
                           p_a+p_b\ge 4-M_d/2.
$$
Hence $A_a(h,i)+A_b(h,i)>3$ on this set, and
$$
       \mu\{i:D_d(i)>5(5/2-P_d(h))\}\le E.                             \tag{13}
$$
In particular this uses the same $h$ in all three scores.

### 8.2. Near equality in the row test

Define the excess
$$
                F(h)=P(h)-15/4-\rho(h)/2,\qquad
                H=\{h:F(h)\ge-.03\}.
$$
Vertices with all $W_d\le0$ lie outside $H$ up to a null set. Indeed §5 gives $P\le4.04$ and (7) gives $P\le27/8+1.01\rho$. Split at $\rho=.65$ to get the strict claim. The finite inputs for §5 remain valid for the enlarged class.

For each colour $c$ consider $H_c=H\cap\{W_c>0\}$. On it, up to null sets, with $a,b$ the other two colours, $x=P_c$ and $E=P_a+P_b-2$, we have
$$
 \begin{split}
      &0<E\le .27,\qquad \rho\ge1/4,\qquad
           x\le\max(3/2,9/4-3E),\\
      & F\le \rho-3/4+3E/2.                                           \tag{14}
 \end{split}
$$

To justify these statements, cover $\{W_c>0\}$ up to null sets by countably many positive sets $J$ as in §6, using the thresholds $W_c>1/l$ and the countable partitions by row distances. On each $J$, (9) holds, in particular $E\ge\mu(J)/2$. The new axis inequality for a partial permutation is
$$
                N_b+B_b\ge 4-2M_c/3
$$
and likewise for $a$. Also the combined lower bound eight still holds. These are finite checks. Thus $t_a+t_b\ge4$ and $t_c\ge3(2-t_b)$ in the common limits. The same choice as in §6 gives $P_a\le3/4$, $\rho\ge1/4$, $P_b>5/4$ and $t_b\le3-P_b$. Both partner tests $W_a,W_b$ are nonpositive almost everywhere on $J$. Indeed a positive subset where either exceeds a fixed positive number would, by (5), have a further positive subset with two zero repetition counts on almost every internal pair, contradicting §2. Therefore (6) gives $P_b\le1.52$ and $E\le.27$. Now $t_c\ge3(P_b-1)\ge3(1/4+E)$, proving the bound on $x$ by (4). These weak inequalities hold almost everywhere on each $J\cap H_c$. If a closed constraint failed on positive mass, take a positive subset separated from it by a fixed distance and carry out the same shrinking-square argument there. The strict lower bound on $E$ still comes from the original $J$. The last bound in (14) follows from the individual inequality at the end of §6.

On $H_c$ the option $x\le3/2$ would give $P\le3.77<15/4+1/8-.03$. Thus also
$$
             F\le 1/2-\rho/2-2E .                                     \tag{15}
$$
For $F\ge-d$, where $0\le d\le.03$, (14) and (15) give
$$
    \rho\ge 3/4-3E/2-d,\qquad
    E\le(1/8+3d/2)/(5/4)\le.136,\qquad
    x\ge7/4+\rho/2-E-d\ge1.842.                                       \tag{16}
$$
In particular $D_c(i)\ge2P_c(i)\ge3.684$ almost everywhere on $H_c$, whereas $5(5/2-P_c(h))\le3.29$ there. Thus (13) gives
$$
                  \mu(H_c)\le E(h)\le .136
                       \quad\text{for a.e. } h\in H_c .               \tag{17}
$$

### 8.3. Closing the global comparison

Take one third of the last bound of (14) and two thirds of (15) to eliminate $\rho$. This gives $F\le1/12-5E/6$. Use (17) on the positive part. With $v_c=\mu(H_c)$,
$$
                \int_{H_c}F_+\le v_c(1/12-5v_c/6)_+\le1/480 .
$$
The union of the three sets covers $H$ up to a null set. Its mass is at most $3\cdot .136$. Consequently
$$
         \int F\le 3/480-.03(1-3\cdot.136)<0 ,
$$
contradicting (3). This proves the extension. The proof uses the actual pair projections in (12), the full original row denominator in (13) and a single choice of colour in each estimate (17). It does not cover a full row or column of the middle colour in type $135$.
