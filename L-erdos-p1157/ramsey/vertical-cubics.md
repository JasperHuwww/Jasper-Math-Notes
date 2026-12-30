# A mixed inverse with one nonsplit subgroup direction

[JOINT PROOF mod LIT, provisional hand proof. Priority for independent review.] The fibre-square comparison is [one subgroup §§1–3](../one-subgroup.md). We use the ordinary cubic inverse in [cubic descent](../cubic-descent.md), with the projected-polynomial and partition-rank inputs cited there. The additional step below is descent from the fibre square without a section homomorphism. It only uses bounded exponent, ordinary Fourier analysis and linear algebra.

## 1. Statement

Let $Z$ be finite abelian of exponent dividing a fixed odd $m>1$, $H=3Z$, and $|f|\le1$. Use $e(x)=\exp(2\pi i x)$ on the circle. Write
$$
     \|f\|_*^{16}=\mathbb E_{h\in H}
                            \|\Delta_h f\|_{U^3(Z)}^8 ,
     \qquad \Delta_h f(z)=f(z)\overline{f(z+h)} .
$$
If $\|f\|_*\ge\delta>0$, there is correlation
$$
                  |\mathbb E_z f(z)e(Q(z))|\ge c(m,\delta)>0       \tag{1}
$$
where $Q$ is a circle-valued function taking values killed by $3m$ and
$$
      R(z,k)=Q(z+3k)-Q(z)
$$
is a joint circle polynomial of difference degree at most three on $Z^2$, of degree at most two in $z$ for fixed $k$. The latter degree also follows by differencing in $k$ at zero. There is no bound asserted on the ordinary degree of $Q$. Arbitrary phases on $Z/H$ of the indicated value order meet the difference test.

These readings form an additive group and restrict to translates and subgroups with the same properties. In particular an atom test of several such readings has absolute Fourier expansion cost one, using one exact value per reading. By successively refining at residual correlation, one can approximate a bounded list by conditional expectations on a bounded joint list in $\|\cdot\|_*$. At an offending residual divide by two to use (1) and apply Cauchy to the new projection. The total energy is bounded by the initial list size. The usual coarse and fine version with any prescribed tolerance function of the coarse list size follows by promoting the fine list only on a fixed positive total energy gain.

## 2. A rectangular zero lemma

Let $A,B,C$ be finite abelian groups killed by $m$, and let $T:A\times B\times C\to\mathbb R/\mathbb Z$ be triadditive. If the mean of $e(T)$ is at least $\eta>0$, there are subgroups of bounded index in each argument, depending only on $m,\eta$, on whose product $T$ vanishes.

For $a\in A$ write $N(a)$ for the image size of $B\to\widehat C$ given by $e(T(a,\cdot,\cdot))$. Orthogonality gives $\mathbb E_a 1/N(a)\ge\eta$. The set $S=\{N\le2/\eta\}$ has density $\alpha\ge\eta/2$. There is a bounded-index subgroup $A_0\subseteq 2S-2S$. In fact intersect the kernels of the characters of $1_S$ with normalized magnitude at least $\alpha^{3/2}/2$. There are at most $4/\alpha^2$, and the discarded fourth-power tail is at most $\alpha^4/4$ by Parseval. The normalized representation count on that subgroup is at least $3\alpha^4/4$ by the constant term. Thus $N(a)\le(2/\eta)^4$ throughout $A_0$ by submultiplicativity.

Start with $B,C$. Whenever possible choose $a_i\in A_0$ and $b_i,c_i$ in the current subgroups with $T(a_i,b_i,c_i)\ne0$. Then intersect the current subgroups with the two full radicals of this slice. Both indices cost at most $(2/\eta)^4$, by character orthogonality in either order. If this continues for $r$ steps, take
$$
                        a=\sum_{i=1}^r\epsilon_i a_i
$$
with independent fair bits. Consider the image size of the matrix $(T(a,b_i,c_j))_{i,j=1}^r$ as a map from $r$ coefficients modulo $m$ to $r$ circle entries. Its size is at most $N(a)$. Reveal bits in decreasing order. On the trailing square starting at index $i$, the new bit changes only its top left entry, by a nonzero amount. Earlier bits vanish on the entire square. The image size is at least the previous size after adjoining a row and a column. For at most one bit choice can it stay equal. Indeed the old columns extended by the new row are identical for the two choices and already span at least the previous size, by projection. If equality holds their span projects injectively onto the old image, so the two possible new columns with identical old coordinates cannot both lie in that span. Consequently the expected logarithm to base two of the image size increases by at least $1/2$ at each step. This bounds $r$ and proves the lemma.

We also use the following elementary cut. Given a bounded-index subgroup $K$ of a finite abelian $Z$ killed by $m$, it contains a bounded-index direct summand $Z_0$ of $Z$. Group the cyclic factors by equal prime-power lengths. In each group of coordinates map its basis elements into $Z/K$. For each distinct nonzero image keep one representative basis vector and subtract it from all other basis vectors of that image. These are invertible basis changes on equal-length coordinates. Drop the representatives. The remaining basis elements span the required summand. In particular finitely many bounded-index conditions on $z$ and $3z$ can all be met this way, by taking preimages first.

## 3. From an ordinary cubic on a fibre square to vertical differences

Let
$$
            E=\{(x,y)\in Z^2:y-x\in H\},\qquad
                  F(x,y)=f(x)\overline{f(y)} .
$$
Using $(x,h)\mapsto(x,x+h)$, [one subgroup (1)](../one-subgroup.md) gives $\|F\|_{U^4(E)}\ge\|f\|_*^{16}$. We checked its interpolation as follows. In that proof the Fourier weights of the second vector do not involve the quotient part of the one direction being resampled. Its square coefficient mass after averaging that part is the square of the corresponding slice energy. With multiplier $w/(w+\lambda)$ the kept squared coefficient cost is at most $1/(4\lambda)$ and the discarded mean square at most $\lambda/4$. The $L^2$ triangle inequality thus gives $T_I\le\sqrt{T_{I\cup\{j\}}}$ after optimization. The initial moment dominates the squared mixed average and the fully resampled one is the $16$th power of $U^4$ on $E$. This does not require the quotient to split.

By cubic descent take a circle polynomial $P$ of degree at most three on $E$, normalized by subtracting a constant, such that
$$
                |\mathbb E_E F e(P)|\ge\epsilon>0
$$
with $\epsilon$ depending only on $m,\delta$. The values of $P$ are killed by $3m$. Use additive differences $\partial_h P(v)=P(v+h)-P(v)$ from now on.

Within each common coset the two coordinates are independent. Twice applying Cauchy to remove the two factors, then averaging the coset by the power mean inequality, gives
$$
   \mathbb E_{v\in E,\ h,h'\in H}
           e\big(\partial_{(h,0)}\partial_{(0,h')}P(v)\big)
                                      \ge\epsilon^4 .               \tag{2}
$$
For fixed $h,h'$ the inner polynomial is affine, so averaging over $v$ gives zero unless its linear part vanishes. It follows that
$$
     T(h,h',v)=\partial_{(h,0)}\partial_{(0,h')}\partial_v P(0)
$$
has bias at least $\epsilon^4$. It is triadditive by the degree bound. Apply §2 to get bounded-index subgroups $H_1,H_2,E_0$ killing it. Choose a bounded-index direct summand $Z_0$ of $Z$ such that $3Z_0\subseteq H_1\cap H_2$ and
$$
             E(Z_0)=\{(x,x+3k):x,k\in Z_0\}\subseteq E_0 .
$$
For the latter condition use the preimages under $x\mapsto(x,x)$ and $k\mapsto(0,3k)$. The index of $E(Z_0)$ in $E$ is bounded as well, by the parametrization from $Z^2$.

Select a coset of $E(Z_0)$ on which the correlation still has modulus at least $\epsilon$. In translated coordinates the mixed rectangle of the restricted $P$ for $h,h'\in3Z_0$ is now independent of the base point. It is biadditive in $h,h'$ by the difference addition law, since its translates are identical. Apply (2) anew **on this coset**. The resulting bicharacter has radical index at most $\epsilon^{-4}$ by orthogonality. Choose a further bounded-index direct summand $Z_1$ of $Z_0$ with $3Z_1$ contained in this left radical. Select a subcoset of $E(Z_1)$ preserving the same lower bound on correlation. The mixed rectangle on this subcoset vanishes identically.

Write its offsets as $x_*,y_*$ and the translated polynomial as $P_1(x,y)$. For every coset $C$ of $3Z_1$ in $Z_1$ the rectangle identity on $C^2$ gives
$$
                          P_1(x,y)=Q_1(x)+Q_2(y).
$$
Indeed use one reference point of $C$ and the three values with at least one entry equal to that point. All resulting values are killed by $3m$. The key identity is
$$
     Q_1(x+3k)-Q_1(x)
               =P_1(x+3k,x)-P_1(x,x),\qquad x,k\in Z_1.           \tag{3}
$$
This has the required joint and fixed-parameter degrees, even with no control of the reference points.

Let $a_C=\mathbb E_{x\in C} f(x_*+x)e(Q_1(x))$. The correlation gives $\mathbb E_C|a_C|\ge\epsilon$ by dropping the other conditional mean. On each $C$ add a constant to $Q_1$ in $\frac1{3m}\mathbb Z/\mathbb Z$ to make the real part of this mean at least $|a_C|/2$. This preserves (3). Extend the resulting phase to $Z$ by first subtracting $x_*$ and projecting to $Z_1$ along a direct complement. Its vertical differences still satisfy (3) after the affine substitution. On $x_*+Z_1$ we have correlation at least $\epsilon/2$. Multiply by the indicator of this coset on the full group and expand the indicator in characters with absolute cost one. One term gives correlation at least $\epsilon/(2[Z:Z_1])$. Incorporate its character into $Q$. This proves (1).

## 4. How the sampler sees the reading

Although $Q$ need not be an ordinary cubic, the two-variable $R$ is one. On a current subgroup $W$, apply [cubic descent §1](../cubic-descent.md) to $R$ on $W^2$ to obtain its bounded primary cubic readings. In the cubic restriction of [the BES session](../cubic-restriction.md) put these readings on the invariance list. If the new subgroup is $W'$ and its required correction subgroup is $K\le W'$, invariance on inputs in $(W')^2$ under $K^2$ gives
$$
                       R(z,k)=R(z,0)=0\quad(z\in W',\ k\in K).
$$
Thus the same $Q$ is invariant under **$3K$** there. This uses the shared vertical difference function with the correction as a variable. It does not enumerate its possible values in the old centre. The mixed norm of a residual can itself be protected as a bounded observable on $W^5$, using three ordinary increments and $3k$ for a uniform fourth input $k$. On the restricted domain this samples exactly the new mixed norm. The graph application is in [paired four](paired-four.md).

## 5. The class of readings can be larger than cubics times quotient phases

On $Z=(\mathbb Z/9)^2$ take
$$
          Q(x,y)=\frac{(x\bmod3)^2\lfloor y/3\rfloor}{3}\pmod1
$$
with standard representatives. Its difference under $(3a,3b)$ is $b x^2/3$, a joint cubic and quadratic in the base. It cannot be an ordinary circle cubic plus a function on $Z/3Z$. In such a sum the third differences at $(e_1,e_1,3e_2)$ and $(3e_1,e_1,e_2)$ must coincide by triadditivity and because a restricted step kills the quotient function. Here they are $2/3$ and zero. By contrast the one-variable example with $y=x$ does split, since
$$
          Q(x,x)=\big(x^3-(x\bmod3)^3\big)/27\pmod1 .
$$
The first cube term is well defined modulo one by expanding $(x+9)^3$. These examples concern exact representations, without excluding positive correlation with simpler phases.

[Finite checker](check_paired_four.py), seed 11571171. The explicit two-coordinate third differences passed. On the one-coordinate example all $9^4$ fourth-difference tuples were checked. Exactly 1,296 tuples had a nonzero difference, all with no restricted step. The two-diagonal-choice image-size test passed 360 matrices through modulus 15, using enumeration of the whole module image. This tests the finite algebra, not the inverse theorem.

## 6. Direct descent for the ordinary cubic inverse

[PROOF mod LIT, provisional hand proof.] The elementary cuts in §2 also give a short way to obtain the ordinary cubic inverse used in §3. They suffice for this purpose without the precision-lowering or partition-rank steps of cubic descent. We still use the cubic **recording** there in the odd-modulus sampler. This section itself allows even torsion.

Let $m\ge2$ be fixed and let $Z$ be any finite abelian group killed by $m$. If $|f|\le1$ and $\|f\|_{U^4(Z)}\ge\delta>0$, there is correlation $\gg_{m,\delta}1$ with a circle polynomial phase of degree at most three on $Z$. Use [Candela, González-Sánchez and Szegedy, Theorem 1.12](https://arxiv.org/pdf/2311.13899#page=5) for $k=3$. Their statement gives a **projected** polynomial, hence a surjection $\pi:E\to Z$ with $E$ finite abelian of bounded exponent and a circle polynomial $P$ of degree at most three on $E$ such that
$$
                 |\mathbb E_{x\in E} f(\pi x)e(P(x))|\ge\epsilon
$$
for $\epsilon>0$ depending only on $m,\delta$. The next steps give the descent. We need no rank preservation.

Write $N=\ker\pi$. For a subgroup $A\le N$ of bounded index in $N$ we can impose $N\cap E'\le A$ at bounded index in $E$. Indeed use the characters of $N/A$, extended to $E$. To extend any circle character from a subgroup, adjoin one generator at a time. If its order modulo the current subgroup is $r$, prescribe any $r$th root of the value at its $r$-fold multiple. The intersection of the character kernels has bounded index by the exponent bound on $E$. The same observation applies within any subgroup.

Average over $N$ before Cauchy. Using the cube formula for $U^2$, we get
$$
 \begin{split}
 \epsilon^2 &\le \mathbb E_{h\in N,x\in E} e(\partial_h P(x)),\\
 \epsilon^8 &\le \mathbb E_{h\in N}\|e(\partial_h P)\|_{U^2(E)}^4
           = \mathbb E_{h\in N,v,w\in E}
                              e(\partial_h\partial_v\partial_w P(0)).
 \end{split}
$$
The second line follows by power means and the bound of absolute mean by $U^2$. Apply §2 to this triadditive form with the exponent bound of $E$. Use the extension observation for the first subgroup in $N$ and intersect the other two subgroups in $E$. This gives $E_0\le E$ of bounded index with the form zero on $(N\cap E_0)\times E_0\times E_0$.

Select a coset of $E_0$ keeping absolute correlation at least $\epsilon$ and translate all variables there. Put $N_0=N\cap E_0$. On this coset, $\partial_h P$ is affine for $h\in N_0$. Therefore $\partial_h\partial_v P$ is independent of the base point and is biadditive on $N_0\times E_0$ by the difference addition law. Repeat the first Cauchy inequality on $N_0$. The inner mean of $e(\partial_h P)$ vanishes off the left radical of that bicharacter. Its index in $N_0$ is at most $\epsilon^{-2}$. Apply the extension observation again to get $E_1\le E_0$ of bounded index such that $N\cap E_1$ lies in this radical. Freeze a subcoset preserving the same correlation.

On the final coset all differences by $h\in N\cap E_1$ are constant. Translating the nonzero correlation by $h$ multiplies it by the corresponding phase but leaves it unchanged, so the constants vanish in the circle. The translated phase polynomial therefore descends to $\pi E_1$, with degree still at most three by lifting all difference parameters. This image has bounded index in $Z$. By §2 it contains a bounded-index direct summand of $Z$. Select a coset of that summand retaining the correlation, extend the translated phase by the direct projection, and expand the coset indicator into characters of absolute cost one. The loss is at most the index of the summand. This proves the assertion. For $U^3$ begin at degree two and omit the trilinear cut. No descent at degree four or higher is implied.

The scope of the external inputs matters here. The projected theorem just cited is for an ordinary uniformity norm. The [three-direction theorem used for the four slots](https://arxiv.org/pdf/2612.23315v2#page=2) concerns the prime-field box, and the extension of that input in [power box](power-box.md) remains a separate dependency. Neither of those statements by itself is (1).

**Literature boundary.** [Milićević, General inverse theory for the $U^4$ norm, Theorems 1.2–1.3 and the following discussion](https://arxiv.org/pdf/2601.01682#page=5) gives quantitative results for groups of order prime to six and free modules over a fixed power of two, and discusses unification for bounded torsion. See also its [Lemma 16.2](https://arxiv.org/pdf/2601.01682#page=110) on direct summands in the latter setting. The argument here is qualitative. These comparisons concern the ordinary inverse. I have not established priority for that result, the nonsplit mixed statement or any Ramsey application.
