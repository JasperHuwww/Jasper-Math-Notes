# Rigidity at the minimum positive square parity

[PROOF, provisional, 2026-12-30] This uses [group crossing §§1–3](group-crossing.md) and the example in [quarter words](quarter-words.md). All probabilities use the full group including identity steps. The conclusions also hold for a fixed finite equality case by passing to the constant sequence.

## 1. Statement

Let $G$ vary through finite groups with signings $f$ for which $e\to1/16$. Then for all sufficiently late groups there is a surjection $\pi:G\to V=\mathbb F_2^4$ such that
$$
      \Pr_{x,y,g}\big[S(x,y;g)\ne 2\,1_{\pi g=0}-1\big]=o(1).      \tag{1}
$$
There is a further constraint on triple commutators, proved in §§5–6. In particular there is an absolute $\epsilon>0$ with $e\ge1/16+\epsilon$ on **every** finite group of nilpotency class at most two. The example of class three therefore has the least possible class among nilpotent examples, even allowing limiting sequences. No value for this gap is used here.

## 2. Two equalities in the moment argument

Use the notation $M,U,R,A_s$ of group crossing. Take the universal spectral bounds $-1/2\le M\le1$ and put $\lambda=1/8$, $q=1/16$, $J=1\otimes1$. Write $B_s=(J+A_s)/2$ for the positive edges. All operators on a label use the uniform probability measure. The test with $J$ in group crossing (4) tends to its upper bound $1-\lambda$. Equality in the two norm comparisons there implies
$$
 \mathbb E_s\|A_s^2-\lambda A_s-(1-\lambda)J\|_{\rm HS}^2=o(1),
 \qquad
 \mathbb E_s\|B_s1-q1\|_2^2=o(1).
$$
Indeed expand the square for the first assertion. For the second, the Jensen loss is exactly $\mathbb E_s\|A_s1-(2e-1)1\|^2$. Expanding $A_s=2B_s-J$ now gives
$$
                    \mathbb E_s\|B_s^2-q B_s\|_{\rm HS}^2=o(1).    \tag{2}
$$
Here products with $J$ can be replaced using the row means, and $2\lambda=4q$. Thus in three independent positions the event of **exactly two** positive edges has probability $o(1)$ in mean over the label. For any specified missing edge this follows by testing (2) against $J-B_s$.

Write $P$ for averaging the two base points conditionally on $w=\bar x\bar y$ in the abelianization $G_{\rm ab}$, keeping the directions fixed. This is the projection onto the eigenvalue one space of $M$. Indeed by the interchange computation in group crossing the only contributions with eigenvalue one are identical linear characters on the base points. Every remaining eigenvalue is at most $1/2$. Likewise every eigenvalue is at least $-1/2$. The loss in group crossing (3) at $\kappa=1/2$ tends to zero by the first equality above. Its two summands are nonnegative, so
$$
     \|R_+-P R_+\|_2=o(1),\qquad \|P R_-\|_2=o(1),               \tag{3}
$$
where $R_\pm=(R\pm UR)/2$. For the second use the gap of $M+I/2$ on the range of $P$. One way to sample independently over a common $w$ is to take independent uniform $x,y$ and an independent uniform pair $(u,v)$ in
$$
                H=\{(u,v)\in G^2:\bar u\bar v=1\}
$$
and compare $(x,y)$ with $(ux,vy)$. Left multiplication will be important when changing the column below.

## 3. Propagation from one column to all columns

Let $b(x,y;i)=1_{S(x,y;i)=+1}$ and $b_i=\mathbb E_{x,y} b(x,y;i)$. The identity at $t=1$ in group crossing (2) reads $R\,UR$ as the product of the three signs on $y,yi,yj$ in label $s=xy^{-1}$. Thus $|R_+|$ indicates an odd number of positive edges. In mean absolute error over $x,y,i$,
$$
            \mathbb E_j |R_+|=2q+(1-2q)b(x,y;i)+o_{L^1}(1).       \tag{4}
$$
If the first pair is positive the only failures have exactly two positive edges. If negative, use the two row means in §2 and subtract twice the common positive neighbourhood, negligible by (2) on negative pairs. By (3), the left side is invariant up to $o(1)$ in mean under the random $(u,v)$ above. Since $1-2q>0$, so is $b$. In particular
$$
                \mathbb E_{i,x}|\mathbb E_y b(x,y;i)-b_i|=o(1).   \tag{5}
$$
For example $P b$ depends only on $w,i$, and averaging $w$ over $y$ at fixed $x$ is uniform.

By (4) the weighted mass $b\,1_{|R_+|=0}$ has mean $o(1)$. Equation (3) then gives
$$
      \mathbb E b(x,y;i)\,1_{R(x,y;i,j)\ne R(ux,vy;i,j)}=o(1).
$$
Indeed where $b=1$ the first $R_+$ is almost always a sign and equality of the two $R_+$ then suffices. Apply the last display also with $jk$ in place of $j$, using an independent uniform $k$. The identity
$$
             R(x,yj;i,k)=R(x,y;i,j)R(x,y;i,jk)
$$
holds also at the new base, where $(vy)j=v(yj)$. Thus the same weighted estimate holds for the discrepancy at $(x,yj;i,k)$ versus $(ux,vyj;i,k)$. Conditional on $x,i,u,v,k$, the old $y$ and new $yj$ are independent uniform. We can replace the weight by $b_i$ at cost $o(1)$ by (5). In squared norm this states
$$
               \mathbb E_i b_i\|(I-P)R(\cdot,\cdot;i,\cdot)\|^2=o(1).
$$
By (3), $PR$ is within $o(1)$ of $R_+$ in full mean square, so the last display implies $\mathbb E b_i |R_-|^2=o(1)$. Since $|R_-|^2=1-|R_+|$, (4) gives
$$
                         \mathbb E_i b_i(1-b_i)=o(1).              \tag{6}
$$
Hence $S(x,y;i)$ agrees up to $o(1)$ in probability with $2\,1_A(i)-1$ where $A=\{i:b_i>1/2\}$. This set has density $q+o(1)$ and is inverse closed since replacing the base by $(xi,yi)$ reverses the step.

## 4. Recovering a subgroup and its quotient

Use §2 on the three positions $y,yi,yj$. The three steps are $i,j,i^{-1}j$, each uniform and independent of its own uniform starting cell. By (6), if $i,j$ are uniform independent in $A$, then $i^{-1}j\in A$ with probability $1-o(1)$. It follows that $A$ differs from a subgroup $K$ on $o(|G|)$ elements. Here is a direct proof. For $g\in G$ put $d(g)=|A\mathbin{\triangle}gA|/|G|$. By averaging take $A'\subseteq A$ missing $o(|G|)$ elements of $A$ with $\sup_{a\in A'}d(a)=o(1)$. Uniformly for every $g$ either $A'\cap gA'$ is nonempty, implying $d(g)=o(1)$ by subadditivity and inversion, or $d(g)=2q+o(1)$. Thus $K=\{g:d(g)<q\}$ is a subgroup eventually, containing $A'$. Summing $|A\cap gA|$ over all $g$ gives $|A|^2$, so $|K|/|G|\le q+o(1)$. The index is eventually 16.

We show this subgroup is normal and the quotient has exponent two. The crossing identity with $t$ uniform gives in mean absolute error over $i,j$
$$
 \mathbb E_{x,y,t} R(x,y;i,j)R(xt,yt^{-1};j,i)
     = \mathbb E_t(-1)^{1_K(t)+1_K(tj)+1_K(i^{-1}t)+1_K(i^{-1}tj)}
                         +o_{L^1}(1).                             \tag{7}
$$
The four indices are $v,vi,vt,vtj$ in the proof of group crossing (2). All step substitutions are tested before restricting $i,j$. When $i,j\notin K$ and $i^{-1}j\notin K$, the $t=1$ formula gives $UR=-R$ up to $o(1)$ error in aggregate on these directions. The left side of (7) there is at most $1/2$ in mean positive excess by the spectral lower bound on $M$, applied separately to the two-base sign at each $i,j$.

Each of the four events on the right has measure $1/16$, so the right side is at least $1/2$ and any overlap of two events increases it by at least four times the overlap measure. If $i\in KjK$ there is overlap between $K$ and $iKj^{-1}$. If $i\in Kj^{-1}K$ there is overlap between $Kj^{-1}$ and $iK$. Any nonempty such intersection has measure at least $1/256$ since it is a translate of the intersection of subgroups of index 16. Thus for all but $o(1)$ of the nonidentity-coset choices of $j$, both $KjK$ and $Kj^{-1}K$ are contained in $jK$. Indeed each extra coset costs $1/16$ in the choice of $i$. The first inclusion means $j$ normalizes $K$, so the normalizer, having density tending to one, is eventually the whole group. The second now gives $j^2\in K$ on a fraction tending to one, hence on every coset eventually. A group of exponent two is abelian. This proves (1) with a choice of basis on the quotient.

## 5. A vanishing cyclic derivative for almost positive signings

Use additive bits for the exponents of all signs in §§5–8. For a signing on any finite group $L$ with square sign positive on a $1-o(1)$ fraction, let $B_{x,y}(a,c)$ denote the bit of its rectangle $R(x,y;a,c)$. By the crossing identity at the identity step and at an independent uniform step, the rectangle sign is almost symmetric in the directions and almost invariant under $(x,y)\mapsto(xt,yt^{-1})$. To justify the second assertion, first apply the four-square identity with the directions exchanged at the translated base. Then undo this exchange there using the first assertion. The exceptional costs use only uniformly distributed individual squares. By the upper spectral gap used in §2 there is a symmetric bit $b_w(a,c)$ with
$$
                  B_{x,y}(a,c)=b_w(a,c),\qquad w=\bar x\bar y,     \tag{8}
$$
up to probability $o(1)$ on independent uniform $x,y,a,c$. Take the more frequent sign at each fibre, symmetrizing on unordered direction pairs. In particular **any** prescribed multiplier from $[L,L]$ on the left of the first base point leaves the rectangular bit unchanged up to $o(1)$ error, uniformly in the multiplier.

Write $\Delta_d b_w=b_{w\bar d}+b_w$ for differences in this base parameter, and $[a,b]=aba^{-1}b^{-1}$. On independent uniform $x,y,a,b,c,d$,
$$
 B_{x,y}([[a,b],d],c)=
      \Delta_d\big(\Delta_b b_w(a,c)+\Delta_a b_w(b,c)\big)        \tag{9}
$$
up to probability $o(1)$. Indeed traverse $aba^{-1}b^{-1}$ in the first base point with column direction $c$ fixed. The four rectangle bits telescope. Reverse each inverse step and use (8) at the beginning of each resulting positive step. Their parameters are $w,w\bar a,w\bar b,w$, in this order. This gives the expression in parentheses. For the outer commutator the two $d$ terms agree in (8) because the inner commutator is trivial on the abelianization. Use the same inner formula at $w$ and $w\bar d$. Every application of (8) has one of the original uniform directions and the independent $c$. The base, even after a shift depending on the directions, is uniform given all of them. The argument does not insert a commutator into an estimate requiring a uniform direction.

In particular
$$
  B_{x,y}([[a,b],d],c)+B_{x,y}([[b,c],d],a)
                 + B_{x,y}([[c,a],d],b)=0                         \tag{10}
$$
up to probability $o(1)$. Each term on the right of (9) occurs twice by the symmetry of $b_w$.

## 6. The determinant test at parity equality

Let $G_0$ be the fourteen-bit example of [quarter words §§2–4](quarter-words.md), with quotient map $\pi_0:G_0\to V$. For a sequence as in §1 use the fibre product
$$
          L=\{(g,g_0):\pi(g)=\pi_0(g_0)\}\ \le G\times G_0.
$$
Both projections are onto. On $L^2$ multiply the two pulled-back signs. By (1) and the exact example, the new signing satisfies §5. No independence of the two projections is needed.

In $G_0$ the element $z=[[a,b],d]$ lies in the central layer. Shifting the first point by $z$ in the example changes its exponent only by $\sum_l U_l(z)y_l$. Hence its rectangular bit in directions $z,c$ is $\sum_l U_l(z)c_l$. The $U_l$ of a triple commutator are trilinear in the three singleton vectors by (1) of quarter words. For three distinct generator indices $i,j,k$ and missing letter $l$, the corresponding $U_l([[i,j],k])$ equals
$$
                   1+[k<i]+[k<j]\quad\text{in }\mathbb F_2.
$$
Indeed $[i,j]$ has both ordered pair bits, and the difference between multiplying by $k$ on the two sides gives the displayed formula. All outputs with a repeated index or a different missing letter are zero. Summing cyclically in $a,b,c$ with $d$ fixed, each comparison with $d$ occurs twice, leaving one on every ordered quadruple of distinct indices. Thus the sum is the determinant in characteristic two.

Let $B^f$ denote the rectangular bit for the original signing. Adding the two sides of the comparison via (10) gives
$$
 \boxed{\quad\sum_{\rm cyc(a,b,c)} B^f_{x,y}([[a,b],d],c)
              =\det(\pi a,\pi b,\pi c,\pi d)\quad}                \tag{11}
$$
on independent uniform $x,y,a,b,c,d$ up to $o(1)$ error. If $[ [G,G],G]=1$ the left side vanishes and the right side is one with probability $(15\cdot14\cdot12\cdot8)/16^4$. This proves the claimed absolute gap by contradiction. This argument uses arbitrary finite groups with the stated class bound, regardless of exponent.

## 7. A six-dimensional quotient of the commutator group

Write $\gamma_2=[G,G]$, $\gamma_3=[\gamma_2,G]$, and similarly for $G_0$. In the example, multiplying the row base point **on the left** by any $z_0\in[G_0,G_0]$ changes the rectangular bit of directions $i,j$ by
$$
              \sum_{a<b,\ \{a,b,k,l\}=D} (z_0)_{ab}\, i_k j_l .   \tag{12}
$$
Here $D=\{1,2,3,4\}$ and $k,l$ are both orders of the two remaining letters. In fact (1) of quarter words changes $U_l(x)$ by $U_l(z_0)+\sum (z_0)_{ab}x_k$. The change in any pair coordinate is constant, and terms independent of the row disappear in the rectangle. The six indicated bilinear forms are linearly independent. Every nonzero combination is one with probability at least $1/4$ on uniform independent $i,j$ since a nonzero linear map has kernel of density at most $1/2$.

Now any element $(1,z_0)\in[L,L]$ acts on the first base point as in (12), leaving the original sign unchanged. By the uniform left invariance after (8), all its pair bits must vanish for all sufficiently late groups. Thus the map on $[L,L]$ giving the six pair bits of the second projection factors through its surjection onto $\gamma_2$. It is a homomorphism since the first layer vanishes and is onto by surjectivity of the second projection on commutator groups. It kills $\gamma_3$ because triple commutators have zero pair layer. Consequently
$$
                   \gamma_2/\gamma_3\twoheadrightarrow
                                      \mathbb F_2^6 .             \tag{13}
$$

## 8. Two independent sign characters on the third layer

For any $z\in\gamma_3$, choose a lift $(z,z_0)\in[[L,L],L]$. Regard the rectangular sign of $f$ in directions $z,c$ as a function $F_z(x,y,c)$ of three independent uniform points. Then uniformly for $z,z'\in\gamma_3$,
$$
     \Pr[ F_{zz'}(x,y,c)\ne F_z(x,y,c) F_{z'}(x,y,c)]=o(1).       \tag{14}
$$
Here are the details of the uniformity. On $L$ the almost positive signing of §5 has rectangle bit in directions $\tilde z=(z,z_0),\tilde c$ invariant up to $o(1)$ under right translation of the first base point by any fixed element of $[L,L]$. To see this for arbitrary $\tilde z$, split that direction into $h,h^{-1}\tilde z$ with a fresh uniform $h$. Each has uniform marginal independent of $\tilde c$. Telescope the two rectangles and apply (8) on the original and the translated path. At corresponding points the abelianized products agree, with uniform base given the directions. This bounds the error independently of both fixed elements. The example's corresponding rectangle is independent of the base by §6. Hence $F_z$ has the asserted invariance under any fixed right multiplier from $\gamma_2$. Apply it to the second factor of the rectangle telescoping identity to get (14).

Suppose $\gamma_3$ has at most one nontrivial homomorphism to signs. There are then sign characters $\chi_{x,y,c}$ of $\gamma_3$, possibly trivial, with
$$
             \sup_{z\in\gamma_3}
               \Pr_{x,y,c}[F_z(x,y,c)\ne\chi_{x,y,c}(z)]=o(1).    \tag{15}
$$
For a proof initially average (14) over independent uniform $z,z'$. For typical $x,y,c$ the function $u(z)=F_z(x,y,c)$ has multiplication error $\eta=o(1)$. For every fixed $s$ the predictions $u(sh)u(h)$ from two independent uniform $h,k$ disagree with probability at most $2\eta$. Indeed compare $u(sh)u(h^{-1}k)$ with $u(sk)$ and $u(h)u(h^{-1}k)$ with $u(k)$. Both use independent uniform pairs. Thus the majority $\chi(s)$ errs with probability at most $2\eta$ at each $s$. Comparing the predictions at $s,t,st$ using $th,h,h$, respectively, gives exact multiplicativity when $6\eta<1$. The mean disagreement of $\chi$ with $u$ is at most $3\eta$. Use the trivial character on exceptional triples. To upgrade the average in $z$ to (15), for any fixed $z$ apply (14) with uniform $z'=h$ and compare at $zh$ and $h$, both uniform. This proof of (15) works for any $\gamma_3$.

If the one nontrivial character exists, fix a point $z_*$ where it is negative. Otherwise take $z_*=1$. For fixed $x,y$ let $C_{x,y}$ be the set of $c$ for which $\chi_{x,y,c}$ is trivial. Its mean density is at least $1/2-o(1)$ by (15), because $\mathbb E F_{z_*}=\mathbb E_x(\mathbb E_y f(x,y)f(xz_*,y))^2\ge0$. With probability bounded below over $x,y$, its density is at least $3/8$. On these bases there is probability bounded below that $a,b,c$ all lie in $C_{x,y}$ with independent images in $V$, followed by a fourth independent image for $d$. Indeed at the first three choices the excluded span has density at most $1/16,2/16,4/16$, respectively, and the remaining exclusion is $8/16$. Now each term of (11) has exponent zero except for $o(1)$ total error by (15), since the commutator in it is independent of the last direction and both base points. This contradicts the determinant. Thus
$$
                     \gamma_3\twoheadrightarrow \mathbb F_2^2 .   \tag{16}
$$
Combine (13), (16) and $G/\gamma_2\twoheadrightarrow V$. The group order is divisible by $2^{4+6+2}=4096$ for all sufficiently late members of any extremizing sequence.

## 9. A finite margin for the order constraint

[PROOF, provisional] The following numerical choice is conservative. On any finite group, if
$$
                 e\le1/16+10^{-17},                              \tag{17}
$$
then the group order is divisible by 4096 and the group has all three quotients of §§4,7,8. The square sign is predicted with error at most $2\cdot10^{-6}$ by membership in the kernel of an elementary abelian quotient of order 16. This proof uses [step polynomials §§1–7](step-polynomials.md). Its use of §§5–7 above is confined to the finite identities and error estimates, with no dependence on (17).

Here are details. Write $L=(105/16)(e-1/16)$ and $r=\sqrt L\le10^{-8}$. The sum of the spectral loss in group crossing (3) and $\mathbb E_s\|A_s^2-\lambda A_s-(1-\lambda)J\|_{\rm HS}^2$ is at most $L$. In fact the sum is twice $1-\lambda$ times the gap in the constant test, and with $b_*=1-2e$ this is at most
$$
         2(1-\lambda)\big[1-\lambda-b_*^2-\lambda b_*\big]
                                 \le (105/16)(e-1/16).
$$
Hence $\|(I-P)R_+\|^2+\|P R_-\|^2\le2L$ by the two gaps. Define $h(x,y;i)=\mathbb E_j |R_+|$. There is an exact simplification of (4). On the edge $(y,yi)$ in $s=xy^{-1}$, the probability of positive triangle product is $(1+A_s(y,yi) A_s^2(y,yi))/2$, where the square on the second factor denotes the operator square. Therefore
$$
       \|h-1/8-(7/8)b\|_2\le r/2,\qquad
       \|(I-P)b\|_2^2\le6L .
$$
For the second inequality use $\|(I-P)h\|_2\le\sqrt{2L}$ by contraction of conditional variance under absolute values and averaging, then $(u+v)^2\le2u^2+2v^2$. The loss in (5) is at most $12L$ because $\mathbb E|b-Pb|=2\|(I-P)b\|^2$.

In the first weighted discrepancy in §3 the cost of $b=1$ but $|R_+|=0$ is at most $\sqrt e\, r/2$ by Cauchy. The cost of a change of $R_+$ is at most $4L$ by its integer spacing and the conditional variance formula. After using two directions and changing the weight to $b_i$ at cost $12L$, the disagreement under conditional resampling is at most $20L+\sqrt e\,r$. As $R$ is a sign, this gives
$$
       \mathbb E b_i |R-PR|^2\le40L+2\sqrt e\,r.
$$
Since $|R_-|^2=1-|R_+|$ and $\|PR-R_+\|^2\le 2L$, we get
$$
 (7/8)\mathbb E_i b_i(1-b_i)
    \le 84L+(9/2)\sqrt e\,r .
$$
Here the final replacement of $h$ costs at most $\sqrt e\,r/2$ since $\mathbb E_i b_i^2\le e$. No orthogonality between the two direction types under the weight $b_i$ is used. Thus the majority predictor on steps has error at most $2\mathbb E_i b_i(1-b_i)\le4r$, using $\sqrt e\le0.3$.

By step polynomials §§1,7 its correction to a polynomial has zero set of density at most $e+180r<3/32$. It gives the required quotient of order 16, with prediction error $\eta\le180r\le2\cdot10^{-6}$. The middle quotient follows as in step polynomials §6 or by (12), since $31\eta<1/4$. For the last quotient we give the remaining finite losses explicitly.

* Use the fibre product of §6. The symmetric approximation (8) costs at most $31\eta/2$ as proved in step polynomials §6. Hence (11) has error at most $465\eta$. The fixed-direction comparison of §8 costs four uses of (8), so (14) has error at most $62\eta$ uniformly.
* At conditional multiplication error $u<1/6$ the character repair in §8 costs $3u$ on average, and for $u\ge1/6$ even the trivial choice costs at most $6u$. Thus (15) has error at most $13\cdot62\eta=806\eta$, using two averages and one uniform comparison.
* If there were at most one nontrivial character, the mean density $t$ of the trivial set in §8 would be at least $1/2-806\eta\ge0.49$. At an individual density $v$ the probability of the required independent images is at least
$$
         \tfrac12(v-1/16)_+(v-2/16)_+(v-4/16)_+ .
$$
  This is convex for $v\ge0$, by expanding at $1/4$ on the increasing part. Jensen gives probability greater than $0.018$. But the error from the determinant and three uses of (15) is at most $(465+3\cdot806)\eta<0.006$. This excludes that case.

The same conditioning as in [quarter words §6](quarter-words.md) gives $p\ge1/64-\eta/2$ in this finite range. In fact if the conditional negative probability on kernel steps is $h$, then $8p_{\rm ker}\ge2-4h$ by bounding the change of each of the fourfold product and the other diagonal by $2h$. Finally $h/16\le\eta$.
