# Mixed transpositions and the lower half of the multiplicity law

[PROOF, provisional hand proof, 2026-12-28] Assume the subcubic half regime at $P\to1/128$ as in [switching moment](switching-moment.md). Use its nearly complete Latin square $Q$ and the all-angle sign rule [rectangle labels (2)](rectangle-labels.md) on all three axes. The conclusion below concerns the triangles **outside** the linear-multiplicity half. It uses no estimate for the exceptional angles beyond $o(n^3)$.

Write $Q_i x$ for the symbol of a completed cell and $T_i r,N_r x$ for the row at label $i$, symbol $r$ and the label at row $x$, symbol $r$, respectively, all in $Q$. An undefined coordinate in a test counts as an error. On a completed cell its three incident shadow signs coincide. A block means $X_0,Y_0,Z_0$ of fixed vertex signs whose product is positive. Write $X_1,Y_1,Z_1$ for their respective opposite halves, irrespective of the numerical values of the vertex signs.

**Update.** [Strict prism](strict-prism.md) uses §§1–4 directly to exclude this endpoint without the earlier additional hypotheses in §§5–6. The spectral route below is retained separately.

## 1. One transposition and simultaneous arrays

For $x\in X_0,i\in Y_0,r\in Z_1$, put
$$
     t=Q_i x,\quad y=T_i r,\quad k=N_r x,\quad
     A=g(x,r),\quad B=h(i,r),\quad D=f(x,i).
$$
If at least two of $A,B,D$ are positive, then
$$
                Q_k y=t,\qquad f(y,k)=-ABD                         \tag{1}
$$
apart from $o(n^3)$ choices. The two positive cells form an occupied mixed angle, whichever two are chosen. The mixed entry assertion of switching moment §4 identifies the missing corner of the intercalate, using uniqueness at the third cell, and the skew at $r$ gives its sign. Each initial occupied angle determines the indices $x,i,r$ by Latin uniqueness. The sign equality by itself holds even without this activation condition.

Fix integers $h,l\ge1$. For almost every ordered choice of $h$ rows $x_d$ and $l$ labels $i_e$ inside $X_0,Y_0$, the following holds for $(2^{-h-l}+o(1))|Z_1|$ choices of a **single** $r\in Z_1$ with $G(x_d,r)=H(i_e,r)=1$ at every vertex:
$$
          Q_{N_r x_d}(T_{i_e}r)=Q_{i_e}x_d,\qquad
          f(T_{i_e}r,N_r x_d)=-f(x_d,i_e)\quad\text{for every }d,e.  \tag{2}
$$
The common activation size follows by exposing the rows and labels in order. With the previous intersection held fixed, the cut of $G$ or $H$ gives half the remaining size up to $o(n)$ in absolute mean. Errors of (1) at any slot have at most $n^{h+l-2}$ extensions. This proves (2), and also allows any fixed positive-density subset of $Z_1$ in place of $Z_1$. The ordered images for different $r$ are distinct since any original label and its image recover $r$. The copies have the same symbols, transposed positions and opposite membership signs. In particular (2) produces many repeated same-block rectangles. It does not assert such repetition for rectangles using both label halves.

## 2. A positive correlation on the opposite strip

Keep $x\in X_0$ and take $i,j\in Y_0$ with $F(x,i)=F(x,j)=1$. Set
$$
          t=Q_i x,\qquad u=Q_j x,\qquad a=T_i u,\qquad b=T_j t .
$$
Thus the two crosses of this angle have rows $a,b$ in $Q$. For $r\in Z_1$ let $A=g(x,r), B=h(i,r), C=h(j,r)$. Then
$$
  A=+1\quad\text{or}\quad B=C=+1
             \quad\Longrightarrow\quad g(a,r)=g(b,r)               \tag{3}
$$
with $o(n^4)$ exceptions in all. Indeed put $y=T_i r,z=T_j r,k=N_r x$. Under this condition (1) gives
$$
        Q_k y=t,\quad Q_k z=u,\quad f(y,k)=-AB,\quad f(z,k)=-AC.
$$
The completed sign rule at $k$ gives $g(y,u)g(z,t)=-BC$. Apply it at $i$ and $j$ as well:
$$
        g(y,u)g(a,r)=-B h(i,u),\qquad
        g(z,t)g(b,r)=-C h(j,t).
$$
The ordinary flip at $x$ gives $h(i,u)h(j,t)=-1$. Multiplication proves (3). For the error at $k,y,z$, specifying $r$ recovers $x,i,j$. For the error at $i,y,a$, specifying $x$ recovers $r,u,j$, and the other orientation has the same bound. The original angle at $x$ leaves $r$ free and each use of (1) leaves only one label free. All bounds hold before any restrictions to the retained triangles.

Take any $D\subset Z_1$ of size at least $\delta n$ for fixed $\delta>0$. Write
$$
       K_D(a,b)=|D|^{-1}\sum_{r\in D}g(a,r)g(b,r).
$$
The union on the left of (3) has relative size $5/8+o(1)$ in $D$ in absolute mean over $x,i,j$, by the same repeated cut test as in §1. It is legitimate to restrict the result afterwards to the actual angles since we use the full denominator. Therefore
$$
         \mathbb E_{x,i,j}1_{\rm actual\ block\ angle}
                        (1/4-K_D(a,b))_+=o(1).                    \tag{4}
$$
In particular this is a signed lower bound. The error is uniform over the choice of the strip, but that strip must be fixed before taking the mean.

## 3. Multiplicities on the lower half

Use the orientation $H(i,u)=1$, so $H(j,t)=0$ apart from the flip errors. We have the actual triangle
$$
                (x,i,t),\quad (x,j,u),\quad(a,i,u)
$$
of tip $(a,j,t)$ and a cell $(b,j,t)\in W$. For the latter, membership follows from $H(j,t)=0$ and definedness in $Q$. Let $m=m(a,j,t)$ be the full number of representations in $E$. Count these triangles in units $n^3$. Their mass is $1/64+o(1)$ per block. Indeed $F(x,i)F(x,j)$ has mass $1/32+o(1)$ there and the flip picks one orientation. Equivalently, on the internal vertices $x,i,u$ this is the shadow triangle count in the block with density $1/8+o(1)$ relative to its volume. The four blocks have total mass $1/16+o(1)$, half of all triangles.

These are precisely the positive internal vertex-product triangles up to negligible mass. By switching moment §§1,3 the negative internal product holds on almost every representation at tips of multiplicity at least $\epsilon n$, for every fixed $\epsilon>0$. Thus $m/n\to0$ in the present occurrence law. This statement concerns the full multiplicity even though only one block was retained.

Fix $0<\theta<1/4$ and let $d_D(a)$ count $b\in X_0$ with $K_D(a,b)>\theta$, **including** $b=a$. In the block occurrence law we have
$$
               \lim_{\lambda\downarrow0}\limsup_n
               \Pr\big[m d_D(a)\le \lambda n\big]=0.              \tag{5}
$$
In fact, off the errors of (4), for a fixed $a$ there are at most $d_D(a)$ choices of $b$. Each $b$ allows at most $n$ choices of $(j,t)$ since $(b,j,t)\in W$. Each such tip has at most $\lambda n/d_D(a)$ occurrences in the indicated event. Summing gives at most $\lambda n^3$ occurrences before normalizing. This also proves (5) with $d_D(b)$ by fixing $b$ first.

By the cut of $G$ on $X_0\times D$, $d_D(a)=o(n)$ in mean over the rows. For example, fix $a$ and test $g(b,r)$ against $1_D(r)g(a,r)$ and the indicator of its high partners. This even gives $\sup_a d_D(a)=o(n)$. Thus $m\to\infty$ in probability. Conversely $m/n\to0$ and (5) imply that both partner counts diverge in occurrence probability. The $a$ marginal gives positive mass to any fixed-density subset of $X_0$, since for typical $a$ the actual $(a,i,u)$ in the block number $n/4+o(n)$, each with $n/8+o(n)$ choices of $x$ in mean over these edges by the two cuts. The $b$ marginal has the analogous property. Each typical $b$ has $n/4+o(n)$ missing $(b,j,t)$ in the block. The number of choices of $x$ with $G(x,t)F(x,j)=1$ is $n/8+o(n)$ in mean over these pairs, and the flip then supplies $H(i,u)=1$ for $i=N_t x,u=Q_j x$. Hence $d_D(a)$ tends to infinity for a uniform $a\in X_0$ too.

For example, write $D_4=\mathbb E_{a,b\in X_0} K_D(a,b)^2$. Then $m D_4$ is bounded away from zero in the iterated lower tail by (5) and Markov on $d_D(a)/n$ using the bounded density of the marginal of $a$. Indeed $\mathbb E_{a\in X_0}d_D(a)\le |X_0|D_4/\theta^2$. The same triangle supplies all six corresponding estimates by changing the order of the parts. Any fixed finite list of strips can be imposed simultaneously.

Consequently, at a putative endpoint **half** the triangles have $m/n$ near $1/8$ and the other half have $1\ll m\ll n$ in the probabilistic sense above. In particular a positive limiting mass at bounded multiplicity, in any subcubic half sequence, excludes convergence to this endpoint. Neither this conclusion nor the strip correlation establishes the strict moment inequality for all such sequences.

## 4. A second transposition removes the block restriction from the active test

For the **same** original actual angle, we have
$$
          G(x,r)=1\quad\Longrightarrow\quad g(a,r)=g(b,r)          \tag{6}
$$
apart from $o(n^4)$ choices of $x,i,j,r$, now with $r$ in **either** half. The first lift (3) handles $Z_1$. We give the remaining lift with the missing cell kept explicit.

First observe that the calculation of (3) works for any two cells at $x$ of signs $D_1,D_2$, whenever the two transfers in (1) apply. The two products $g(y,u)g(z,t)$ and $h(i,u)h(j,t)$ become $-BC D_1D_2$ and $-D_1D_2$ respectively, giving the same cancellation. In particular with one missing cell and one actual cell we only require activation at $x$ and at the label of the missing cell.

Orient as in §3. Choose an extra row $s\in X_1$ with
$$
              f(s,i)=f(s,j)=g(s,t)=+1,\qquad g(s,u)=-1 .           \tag{7}
$$
The number of choices divided by $n$ stays away from zero in probability on the original angles. Indeed on $X_1$ set $U_{xi}=f(\cdot,i)g(\cdot,t)$ and $U_{xj}=f(\cdot,j)g(\cdot,u)$. The proportion in (7) relative to $X_1$ is
$$
                  (1-\langle U_{xi},U_{xj}\rangle)/16+o_{L^1}(1).
$$
All terms of orders one to three vanish by the cut argument of [complementary angles §3](complementary-angles.md). For example for three factors keep the complete cell fixed and use injectivity in the remaining coordinate. If the proportion had a positive mass tending to zero, the profiles would be close on a positive fraction of pairs. Picking the best neighbour at each $x$ would contradict [rectangle labels §2](rectangle-labels.md) on $X_1$, using $E$ as the second table. Thus we may trim to at least $\eta n$ choices, first for fixed small $\eta>0$ and finally letting it decrease.

Apply (1) with the row part in place of the fresh symbol part. Put
$$
              I=N_t s,\quad J=N_u s,\qquad T=Q_i s,\quad U=Q_j s.
$$
The following four transfers keep the row unchanged. The last column indicates the signs before and after transfer.

| Original | Transferred | Signs |
| --- | --- | --- |
| $(x,i,t)$ | $(x,I,T)$ | $+\to-$ |
| $(x,j,u)$ | $(x,J,U)$ | $+\to+$ |
| $(a,i,u)$ | $(a,J,T)$ | $+\to+$ |
| $(b,j,t)$ | $(b,I,U)$ | $-\to+$ |

In each case at least two of the three activation signs are positive, including for the last, originally missing, cell. A failed transfer costs $o(n^4)$ choices of the original angle and $s$. For the last two transfers the original cell and $x$ recover $i,j$ using $u$ or $t$. At the new angle the row is still $x$, but the labels and symbols are in the opposite halves. The opposite rows are now $b,a$. For $r\in Z_0$ with $G(x,r)=1$ it thus suffices to have $H(I,r)=1$ by the mixed-sign form of (3) above. Each bad test on $(x,I,J,r)$ has at most $n$ lifts, since $s$ gives $t,u$, hence $i,j$. Total exceptions over the five variables are $o(n^5)$.

Finally at fixed original angle, $s\mapsto I=N_t s$ is injective. For all but $o_\eta(n)$ choices of $r$ there are at least $\eta n/4$ eligible $s$ with $H(I,r)=1$, by the cut of $H$ tested on this fixed set of $I$ values. Thus failures of (6) on the trimmed family have size $o_\eta(n^4)$. Let $\eta$ decrease. No conditioning of the angular errors on a single choice of $s$ has occurred.

## 5. A spectral obstruction inside two adjacent blocks

Choose one block and use probability-normalized matrices
$$
  V=(g(x,r))_{x\in X_0,r\in Z_0},\qquad
  W'=(g(x,r))_{x\in X_0,r\in Z_1}.
$$
For singular values use division by the square root of the product of the two part sizes. Write $B_V(k)$ for the sum of the first $k$ squared singular values of this normalized matrix. Let $L$ be the number of ordered pairs $a,b\in X_0$ of row correlation $>1/5$ on $W'$, including repetitions, divided by $|X_0|$. We have $1\le L=o(n)$.

**Claim.** At the endpoint
$$
                       \liminf B_V(\lceil C L\rceil)>0             \tag{8}
$$
for some fixed $C$. Here $W'$ may be restricted to any fixed positive-density strip of its symbol half. The assertion holds for every choice of block and axes. In particular the endpoint requires
$$
                \liminf n\,D_4(W')D_4(V)>0,                       \tag{9}
$$
where $D_4$ denotes the sum of fourth powers of normalized singular values.

Suppose (8) fails. After a subsequence and a slow diagonal choose $k\gg L$ in the sense $k/L\to\infty$ with $B_V(k)\to0$. On a same-block actual angle put $R_{ab}(r)=1_{\{g(a,r)\ne g(b,r)\}}$ for $r\in Z_0$. By (6),
$$
               \langle 1+V_x,R_{ab}\rangle=o_{L^1}(1).
$$
The $V_x$ contribution alone is negligible. Its rank-$k$ leading part costs at most $O(\sqrt{B_V(k)})$ by Cauchy and the bounded marginal density of $x$. For the remaining part $V'_x$, keep just the $|X_0|L$ pairs $a,b$ allowed by (4). Each fixed $x,a,b$ has at most $n$ realizations, since $i$ gives $u=Q_i a$ and $j=N_u x$. For each pair the mean in uniform $x$ of $|\langle V'_x,R_{ab}\rangle|^2$ is at most $1/(k+1)$ by the operator bound. Thus the mean square in the angle law is $O(L/(k+1))=o(1)$. This proves
$$
              g(a,\cdot)\simeq g(b,\cdot)\quad\text{on }Z_0       \tag{10}
$$
for almost all actual angles in this block in mean normalized Hamming distance.

To see the contradiction use the block itself as a half host. Its three axes have sizes $n/2+o(n)$ and can be padded to equal order. All shadow cuts, angular errors and subcubic counts persist, with $o(n^2)$ exceptional cells or shadow positions having negligible total cost. On labels $i$, symbols $z$ and test symbols $p$ of this block put
$$
                  Z_p(i,z)=-h(i,z)g(T_i z,p).
$$
Here $T_i$ is still the **completed** inverse. Fill unavailable signs arbitrarily. For $H(i,p)=1$ the sign equals $g(T_i p,z)$ by the completed skew at $i$, with $o(n^3)$ errors. On a simultaneous move at row $x$ between $(i,u)$ and $(j,t)$ the two $h$ signs are opposite by the ordinary flip, while (10) makes the two $g$ factors equal at the independent test $p$ with $o(n^4)$ errors in total. These are precisely the two conditions of [odd extension §1](odd-extension.md) with its axes $(X,Y,Z)$ there replaced by $(Z_0,Y_0,X_0)$ here, using the transposed cell order $(z,i)$. The implication from its condition 2 to condition 3 gives $K_5(Z_0,X_0;Y_0)=o(1)$ in the block. This contradicts [five reversals §1](five-reversals.md). This use does not require the paired metric argument in both directions anew.

Finally $L\le25|X_0|D_4(W')$ by counting the large correlations, and $B_V(k)^2\le k D_4(V)$. This proves (9). In particular $nD_4(g)^2=o(1)$ on a single full shadow excludes the endpoint, since restriction to blocks of fixed positive relative sizes increases $D_4$ by a bounded factor at most. This last assertion follows by taking coordinate compressions before changing normalization.

## 6. A square-root head on every positive strip

In fact for every fixed $\delta>0$ the endpoint forces
$$
      \liminf_n\ \inf_{S\subset Z,\ |S|\ge\delta n}
                   B_{g1_S}(\lfloor\sqrt n\rfloor)>0 .            \tag{11}
$$
In (11) use zero padding and singular values divided by $n$. Either axis of any of the three shadows may be used. This is stronger than the fourth moment implication, since a small number of singular values carrying vanishing total energy could dominate that moment.

Here are two details of the proof. First, the conclusion of (8) holds with $L$ computed **after deleting any $o(n)$ rows on both sides of the correlation test**. Indeed $a,b$ have bounded marginal densities, so only $o(n^3)$ angles are lost. Second, as in [strip supply §2](strip-supply.md), a small singular head on a strip implies a small head on the whole shadow at the same rank. At the endpoint the proof is especially direct. Let $U_i$ be the signed permutation with entry $f(x,i)$ at $(x,Q_i x)$, completing the partial permutation separately for each $i$. Then, with normalized Frobenius error,
$$
          \frac{|S|}{n}g
             =-\mathbb E_i U_i(g1_S)^\top U_i+o_{L^2}(1).         \tag{12}
$$
At $x,z$ the term on the right, with minus sign, is $1_S(Q_i x)g(x,z)$ except at completed-skew errors and arbitrary added positions. Over $i$ the weight averages to $|S|/n$ with $o(1)$ absolute error in row mean by Latin uniqueness and the $o(n^2)$ added positions. All entries are bounded. The square root of the head energy is a norm, by maximizing the Frobenius norm after projection onto a subspace of dimension at most the cutoff. Thus (12) proves the assertion by the triangle inequality and orthogonal invariance.

If (11) failed along a subsequence, take $k=\lfloor\sqrt n\rfloor$. We would have $B_g(k)=o(1)$ and hence the same for every block $V,W'$ by coordinate restriction and the bounded change of normalization. In $W'$ discard $o(n)$ rows so the rank-$k$ leading projection of every remaining row has norm $o(1)$ in the symbol probability measure. With the projection taken on the right, the remainder rows are orthogonal to the projected rows. Every remaining pair with original correlation $>1/5$ therefore has residual correlation $>1/6$ for large orders. For each fixed remaining row the mean squared correlation of its residual with **all** residual rows is at most
$$
                  \lambda_{k+1}(W')^2\le B_{W'}(k)/k=o(1/k).
$$
Consequently the trimmed $L$ in (8) is $o(n/k)=o(\sqrt n)$. The positive head there contradicts $B_V(k)=o(1)$.

In particular vanishing energy in the first $\lfloor\sqrt n\rfloor$ directions on just one dense strip of one sign suffices for $\limsup P<1/128$ in the subcubic half regime. The remaining endpoint problem includes substantial low-rank energy on all signs. This proof supplies neither an occupancy gap nor an unconditional moment gap.

## 7. Finite accounting

[DATA] [Checks](code/check_codex_block_transpose.py), seed 12234, on 96 binary-block tables with arbitrary masks gave 129,992 activated rectangle images, 51,670 activated angles, 18,046 first parity identities after entry tests, 14,336 local load bounds, 3,071 activation expansions, 4,772 row-transfer slots and 84,956 transposed move tests. There were 18 intact four-cell transfers and 50 further second parity tests. Defects were retained and charged. These checks cover the finite identities and injections. The cuts, lower tails, spectral argument and cited five-move theorem remain hand proofs.
