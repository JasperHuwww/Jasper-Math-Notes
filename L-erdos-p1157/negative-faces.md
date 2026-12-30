# A predictable negative part at a saturating rectangle

[PROOF, provisional hand proof] This uses the records of [comparison components](comparison-components.md) with a four-edge reference path as in [pair cycles §3](pair-cycles.md). It distinguishes a nonzero correlation from an extreme value of the conditional mean. The density of the predicted part is fixed before its error tends to zero.

## 1. Statement

Assume the half regime, $N=O(n^2)$, a symmetric simple label graph $D$ with $\mathbb E DK_3=o(1)$ and positive-density $I,J$ with $\mathbb E_{I\times J}D=1/2+o(1)$. Use $q_i(k)=2D(i,k)-1$ there and choose any dense mark $B(y,z)$ of actual cells labelled in $J$, with label $k(y,z)$. Denominators are full, including for paths, except when averaging the test index explicitly in $I$. Up to negligible deletions take disjoint sides with positive minimum cross degree as in [marked comparison characters §7](marked-comparison-characters.md).

Write $F_i^*(y,z)=B(y,z)q_i(k(y,z))$. Use the three-pair testing seminorm $\mathcal D$ of [label product bands §2](label-product-bands.md). Let $S_i(y,z)$ be **any** sequence with the following properties:
* $|S|\le B$ and $\mathcal D(F^*-S)=o(1)$.
* At every fixed accuracy in normalized $L^1$, $S$ can be approximated uniformly in the orders by a bounded step function on three pair partitions, of bounded complexity at that accuracy. The partition variables are $(i,y),(i,z),(y,z)$.

Such a sequence exists after extraction by (3) there. Then
$$
 \boxed{\quad
   \lim_{\epsilon\downarrow0}\liminf_n
        \mathbb E_{i\in I,y,z} B(y,z)1_{\{S_i(y,z)\le-1+\epsilon\}}>0 .
       \quad}                                                     \tag{1}
$$
This holds also on any further dense restrictions on $I$ and $B$, including restrictions made after the approximation has been chosen. Indeed restrict $S$ and retain both hypotheses by absorbing the marks in the test. The statement is symmetric in the two label parts.

In particular on a region of fixed positive mass a negative answer is predicted to any prescribed accuracy by a bounded Boolean combination of pair tests, with complexity allowed to depend on the accuracy. For instance take the cutoff of a bounded step approximation at $-1+2\epsilon$ with $L^1$ error $o_\epsilon(\epsilon)$, making the error small at each fixed $\epsilon$. It captures the mass at $-1+\epsilon$ up to $o_\epsilon(1)$ and has $S>-1+3\epsilon$ on at most $o_\epsilon(1)$ mass. On the predicted set $F^*$ integrates to the same value as $S$ up to $o_n(1)$ at fixed precision by the first hypothesis. This conclusion does not give a single bounded-complexity region with vanishing error.

## 2. A reference having a prescribed first label test

If (1) fails, there are thresholds $\epsilon_j\downarrow0$ with
$$
    \lim_j\liminf_n
        \mathbb E_{i\in I,y,z} B(y,z)1_{\{1+S_i(y,z)\le\epsilon_j\}}=0.
                                                                    \tag{2}
$$
Below choose orders realizing these small masses only after the comparison error in (9) is $o(\epsilon_j^4)$ along the diagonal. To justify this order, construct the comparisons on the original sequence first. All density lower bounds through (9) are independent of these thresholds. By [marked comparison characters (1), §7](marked-comparison-characters.md) and the opposite-corner test in label product bands §2, $\mathbb E |S|\gg1$. For a sufficiently small fixed $\eta>0$ the relation
$$
          L(y,o)=1_{\{o\in I,\ \mathbb E_z |S_o(y,z)|\ge\eta\}}
$$
has positive lower density.

At $j\in J$ use $Y_j(t)=T_jt$ when defined, with $P_j$ the real row-to-symbol matching at $j$ and $T_j$ its inverse. Write $M_t a$ for the label at $(a,t)$, and
$$
  M_j^*(a,t)=1_{\{o=M_t a\in I,\ D(o,j)=1\}},\qquad
  A_j(t,a)=H(j,t)M_j^*(a,t)L(Y_j(t),M_t a).
$$
A star here just distinguishes the indicator from a matching index. Undefined inputs give zero. We have
$$
                      \mathbb E_{j,t,a} A_j(t,a)\gg1.             \tag{3}
$$
In fact start with $y,j,o$ testing $F(y,j)D(o,j)L(y,o)$, where $F,H$ are the row-label and label-symbol shadows. Its mass is positive by the $F$ cut at each $o$ and the typical degrees from $I$ into $J$. Insert $H(o,P_j y)=1$ by [moving glue §§1,3](ramsey/moving-glue.md) on the position $(y,j)\mapsto P_j y$ tested by $o$. The two masks are $L(y,o),D(o,j)$. Now take $t=P_j y,\ a=T_o t$. No test of $F(y,o)$ is imposed.

Consequently there is a dense set of $(j,t)$ with $\mathbb E_a A_j(t,a)\ge\eta_1$ for some fixed $\eta_1>0$. Use it as a mark on the middle cell $(x,j,t)$ with $x=T_j t$. Supply $\Omega(n^4)$ ordinary records
$$
 (a,i,t),(x,j,t),(x,i,v),\quad
 (a,l,u),(p,j,u),(p,l,v),\quad(p,i,w)                             \tag{4}
$$
with $i,l\in I$, $D(i,j)D(l,j)=1$, the marked first middle cell, and $g(p,v)\ne g(x,w)$. Here $g$ is the signed row-symbol shadow. For details, imposing $F(x,i)=1$ on marked cells against $D(i,j)$ costs only the half factor in the mean by the $F$ cut at each $j$. Insert $H(i,t)=1$ by moving glue on $(x,j)\mapsto t$ with that position mark. Three flips give the triangle with three outer holes. The own-list moment lower bound and final activation as in [block diagonal §2](block-diagonal.md) give (4), even with the mark required at the second middle cell too. The cut for the last $F(p,i)$ is on two injective lists over the same tip.

Let $R_j(t,u)$ count the retained records at $j,t,u$ divided by $n$. Then $0\le R_j\le1$ and
$$
              R_j(t,u)\le\mathbb E_a M_j^*(a,t)M_j^*(a,u).
$$
Indeed $a$ determines $i,l$ and the record. We have $\mathbb E_{j,t,u,a'} R_j(t,u)A_j(t,a')\gg1$ by the choice of mark. Square after averaging in $t$, and bound the second copy of $R$ by the preceding inequality. Thus
$$
     \mathbb E_{j,t,u,a',t',b'}
       R_j(t,u) A_j(t,a') A_j(t',a') M_j^*(b',t') M_j^*(b',u)
                       \gg1 .                                    \tag{5}
$$
This is where using four reference steps matters. In particular $j$ is active at all three symbols and the reference is
$$
       t \xrightarrow{o} a'\xrightarrow{o'}t'
            \xrightarrow{b} b'\xrightarrow{b''}u .
$$
The letters are the four actual labels in order. Only the first requirement $L(Y_j(t),o)=1$ will be used. The direct step goes from $t$ to $u$ via $a$ with labels $i,l$.

## 3. What the records force

Write $\omega=(t,u,t',a,a',b')$ for these six vertices, with all six cells present and all labels in $I$. Let $R(\omega)$ be the $j$ giving (5), using the particular direct record at $a$. Set $K_\omega$ to be the intersection in $J$ of the six label neighbourhoods. Every seed $j\in R(\omega)$ belongs to $K_\omega$. By (5) there are $\Omega(n^6)$ parameters with $|R(\omega)|\ge\delta n$ for fixed $\delta>0$. Any five of the six label positions have subuniform joint mass with full denominators since deleting one edge leaves a path. This assertion includes repetitions.

Use the comparison of the two transports of [pair cycles (7)–(9)](pair-cycles.md). The reference needs real steps, membership of $j$ in all four neighbourhoods and activity at the three symbols, all supplied by (5). In particular no diagonal record is required on the reference. The direct step has the records (4). We get indicators $U_\omega(y),V_\omega(z)$ such that
$$
 \mathbb E_{\omega,y,z} B(y,z)1_{K_\omega}(k(y,z))
                   |U_\omega(y)-V_\omega(z)|=o(1),\qquad
 \mathbb E_{\omega,j}1_{R(\omega)}(j)(1-U_\omega(Y_j(t)))=o(1).
                                                                    \tag{6}
$$
All parameter means below use zeros outside the retained family. The reference $\pi=(t,u,t',a',b')$ omits the direct row. We will use the following consequence for any reference-dependent weight $0\le W_\pi(y,z)\le1$:
$$
 \mathbb E_{\omega,y,z}W_\pi(y,z)|U_\omega(y)-V_\omega(z)|=o(1)
 \ \Longrightarrow\
 \mathbb E_{\omega,j}1_{R(\omega)}(j)\mathbb E_z W_\pi(Y_j(t),z)
                         =o(1).                                  \tag{7}
$$
Here thresholds defining the indicators can be taken from an interval shrinking sufficiently slowly to zero, so that the distance of the two **whole** transported row vectors is $o(1)$ wherever $U=1$, and both claims in (6) still hold.

For (7), otherwise a positive mass of seeds has row degree at least $\xi>0$ in $W_\pi$. On just those high-degree rows the function $U_\omega$ is approximated in mean by
$$
               \frac{\mathbb E_z W_\pi(y,z)V_\omega(z)}
                    {\mathbb E_z W_\pi(y,z)} .
$$
The operator restricted to these rows has Hilbert–Schmidt norm at most $1/\xi$. Thus for each reference we can take a bounded-size $L^1$ net at any fixed accuracy, then threshold at $1/2$. This gives the forbidden approximation of [pair cycles §3](pair-cycles.md) on a restricted strip. More explicitly first retain parameters with at least $\xi' n$ of these seeds and negligible comparison and seed errors. Fix a typical reference leaving $\Omega(n)$ direct indices near the same net point. This is possible since the reference has at most $n^5$ choices and the net size is fixed. Keep the strip of $k$ active at all reference symbols, adjacent to all reference labels, whose $Y_k(t)$ lies in the high-degree rows and in the chosen approximation to $U$. It retains at least $\xi'n/2$ direct records at each used index, since $k\mapsto Y_k(t)$ is injective. Off the approximated set no estimates are needed. The comparison error over this strip is arbitrarily small at fixed $\xi'$ by choosing the net accuracy first. The direct record errors of [comparison components (5)–(8)](comparison-components.md) and the reference transport errors are negligible in the needed means by the five-letter loads, exactly as in pair cycles §3. Hence [comparison components §§5–6](comparison-components.md) give the fixed-strip packing and triangle removal contradiction. In particular the accuracy is chosen from the retained seed density before paying any net-size loss. This proves (7).

## 4. Using only proper products

On $B$ put $p_s=(1+S_s)/2$. For any proper subset $T$ of the six letter positions, the product of $D(s,k(y,z))$ over $s\in T$ can be replaced by $\prod_{s\in T}p_s$ in mean against
$$
     B(y,z)\,|U_\omega(y)-V_\omega(z)|\, (S_o(y,z)+S_{o'}(y,z))_+ .
                                                                    \tag{8}
$$
The last factor can use **both** reference letters even if one of them is outside $T$. To see this approximate $S$ in the multiplier alone by a fixed pair step function, clipped to the interval $[-1,1]$. This costs arbitrarily little by the one-letter loads, with the $y,z$ sum unrestricted. Telescope the other factors. At a changed position $s$ the input residual is $(F_s^*-S_s)/2$ on the mark. Fix the values of the other letters of $T$, and bound by the supremum of the test against a separated row and symbol function, allowed to vary freely with the parameter. For the last factor first expand the finite pair partitions at $o,o'$ into a bounded sum of indicators. All the $(y,z)$ atoms of these partitions are fixed independently of the parameter. Their remaining atoms are functions of $y$ alone or $z$ alone once the parameter is fixed, and so are absorbed in the supremum. The yet-unreplaced factors with fixed labels are functions of $(y,z)$ alone. After this bound the integrand in parameter space depends only on the letters of $T$, so we can use their subuniform law. The supremum over row and symbol functions inside the $s$ average is allowed by $\mathcal D$, since their signs can be chosen separately for each $s$. This proves the replacement first at fixed complexity and then with arbitrarily small approximation error. There is no six-letter replacement.

Let $T_0$ be the four positions other than $o,o'$. The pointwise binary inequality
$$
  \Big(\prod_{s\in T_0}D(s,k)\Big)
         (D(o,k)+D(o',k)-1)\ \le\ 1_{K_\omega}(k),\qquad k\in J
$$
involves only proper products on the left. Multiply by (8), use (6) on the right, and make the replacements. We obtain
$$
     \mathbb E_{\omega,y,z} B|U_\omega-V_\omega|\,
              (S_o+S_{o'})_+^2 \prod_{s\in T_0}p_s=o(1).          \tag{9}
$$
A factor $1/2$ was cancelled. On the diagonal in (2), any $p_s\le\epsilon_j/2$ on $B$ costs vanishing mass by the one-letter marginal. On the remainder divide by $(\epsilon_j/2)^4$ in (9), with the diagonal chosen as in §2. Thus (9) holds without the product on this subsequence. The remaining weight
$$
                    W_\pi=B(S_o+S_{o'})_+^2/4
$$
depends only on the reference. By (7) its mean row degree at seeds must be negligible.

## 5. The seed cost

In absolute mean on independent $y,o,o'$ with $o,o'\in I$,
$$
      \mathbb E_z B S_o=o_{L^1}(1),\qquad
                  \mathbb E_z B S_o S_{o'}=o_{L^1}(1).             \tag{10}
$$
For the first replace $S_o$ by $F_o^*$, using the sign of the sum as a $(y,o)$ mask. At fixed $y$ the labels as $z$ varies are injective, so the cut estimate on $D-1/2$ applies. For the second fix $o'$ first, absorbing $S_{o'}$ into the cell weight when replacing $S_o$. Now apply the same cut at fixed $y,o'$ with the extra bounded weights on the labels. The same first estimate holds for $o'$.

The seed law on $(y,o,o')$ for $y=Y_j(t)$ is dominated by the uniform law up to a constant. Indeed at these three fixed values choose $j$ to get $t=P_j y$, $a'=T_o t$ and $t'=P_{o'}a'$. Then $u,b',a$ remain, giving at most $n^4$ choices in denominator $n^7$. Also $L(y,o)=1$ at every seed. For $r=S_o+S_{o'}$ we conclude at all but negligible seed mass that
$$
      \mathbb E_z B r^2\ge\eta^2-o(1),\qquad
      \mathbb E_z B r_+\ge\tfrac14\eta^2-o(1).
$$
Use Cauchy on $S_o$, (10) on the mixed term, and $|r|\le2$ together with the vanishing mean of $r$. Consequently $\mathbb E_z W_\pi(y,z)\ge\eta^4/64-o(1)$ there. This contradicts (7), finishing (1).

The obstruction proved here is one-sided. In particular $S=-1$ contributes no positive-label probability. One cannot cancel the four factors in (9) on such regions. The proof does not identify their joint distribution or force the full sign to be a function of boundedly many pair marks.

## 6. Distinguishing a modification of the spread model

We can keep all the properties proved in [spread label model](spread-label-model.md) and make (1) fail on **both** sides. In that construction replace the selector by
$$
          C(i,k)=(-1)^{\phi(i_3)\cdot\psi(k_3)}
$$
for two permutations of the $m$ elements of $V_3$. The selector matrix retains its singular values and still uses independent pairs of coordinates. Hence the weak singular bounds, the two correlations and the omission masks in that note are unchanged. Fix the permutations as follows.

For a uniform ordered rectangle in binary addition on $V_3$, the four entries are distinct except with probability at most $3/m$. On four distinct entries a uniform permutation has zero sum on their four images with probability $1/(m-3)$ for $m>3$, by exposing three images. Choose $\phi,\psi$ each with the probability of zero sum over the rectangles at most $3/m+1/(m-3)$. For the map $r$ on $V_1,V_2$ in that note, the four initial level indices are pairwise independent uniform since each two entries of a binary addition rectangle are. Unless some two levels coincide, the output at the largest level has a high bit absent from all the others. Thus a zero sum of the four $r$ values has probability at most $6/m$.

For a mark $M$ over $J$ take the lift with the $I$ index. We claim the approximation in §1 is available with $S=MA/2$. This is a fixed product of pair functions up to a constant by binary addition on $V_1$. For the residual use $2q-A=B+CA-CB$, with $B$ here the reverse character of the model. The marked three-variable box average of each term on the right, with $i$ uniform in $I$, is $O(1/m)$. Indeed at a rectangle in the lifted cell coordinates the square of the mean of the four-slot product for $B$ vanishes unless the four $r(k_2)$ sum to zero. For $CA$ and $CB$ it vanishes unless the four $\psi(k_3)$ sum to zero, by averaging in the separate uniform $\phi(i_3)$ coordinate. The absolute bound on the remaining terms is one. Dropping the four mark restrictions on the exceptional rectangles costs at most the just established unconditional probabilities. Thus $\mathcal D$ of each residual term is $o(1)$ by three Cauchy inequalities. The same proof in reverse uses $S=MB/2$ with $\phi$ on rectangle entries. In particular $|S|\le1/2$ in both orientations. Hence the extreme bias requirement distinguishes this modification although all the listed spectral and box tests of that example still hold.

## 7. Finite accounting

[DATA] [Checks](code/check_codex_negative_faces.py) tested 63 partial or full cyclic boards, 498 direct records, 383 nonzero squares, 17,203 lifted seeds and 393,324 projections omitting one label. Full tables keep the direct incidences without requiring a failed diagonal for the incidence count. There were 64 binary inequalities, 1,624 row inequalities with both error terms, 37,376 permutation rectangles and 12,000 frequency level tests. These check the algebra and load bounds and do not test the asymptotic comparison and removal inputs.
