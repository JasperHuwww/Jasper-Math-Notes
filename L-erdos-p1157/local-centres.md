# Both centre signs from any positive-area rectangle

[PROOF, provisional hand proof for independent review] Work in the partial Latin half regime with $N=o(n^3)$ as in [centre split §1](centre-split.md). This removes the coverage condition in [scale transfer §6](scale-transfer.md) for a qualitative test. We use the [parallel octahedron estimate](ramsey/octahedron-diamonds.md), the [prism comparison](prism-overlap.md) and the [column mask lemma](column-masks.md). The path test is localized to **three nested sets** on the two input axes. No regularity of singular values outside the original rectangle is required.

**Further localization at quadratic count.** [Local descent](local-descent.md) allows the maximum of $\lceil M\rceil$ and a subpolynomial rank in (2) for the missing sign as well.

## 1. Statement

The input sign is $g$ on $X\times Z$, the output part is $Y$, and $K_{\min}=\min(K_+,K_-)$. For restrictions to a rectangle keep the full denominator, padding by zeros. Write $B_A(k)=\sum_{j\le k}\sigma_j(A/n)^2$. If for some $\delta>0$ there are $I\subset X,J\subset Z$ of sizes at least $\delta n$ such that
$$
          B_{1_I g1_J}(k_n)=o(1)\qquad
                     \text{for every } k_n=o(n),                    \tag{1}
$$
then $\liminf K_{\min}>0$. Equivalently in (1), the squared singular values of $1_I g1_J/\sqrt n$ are uniformly integrable with respect to the empirical distribution including zeros. Indeed ranks above the singular value cutoff $L$ number at most $n/L^2$, and the remaining energy in $k$ directions is at most $L^2 k/n$.

For example, the conclusion holds when the unnormalized restricted sign has operator norm $O(\sqrt n)$. The area and both sides can be arbitrarily small fixed positive fractions. As elsewhere these are sufficient conditions for positive three-step reversal counts and give no strict half gap by themselves.

Here is a stronger quantifier on the contrapositive. On a sequence with $K_{\min}\to0$ there is **one** $k_n=o(n)$ such that for every fixed $\delta>0$,
$$
    \liminf_n\ \min_{|I|,|J|\ge\delta n} B_{1_I g1_J}(k_n)>0.       \tag{2}
$$
The constant in this version can depend on the sequence and on $\delta$. Small energy at one sequence of sublinear ranks need not imply (1) at larger sublinear ranks. We therefore specify below which **single moving rank** works in the proof. This detail avoids interchanging the small-energy and large-rank limits.

## 2. Rank choice and transfer under matched moves

Assume towards a contradiction $K_{\min}\to0$, taking subsequences freely to fix a vanishing sign. Let $F,G,H$ denote the shadows, $f,g,h$ their signs, $P_b:A_b\to B_b$ the matching at $b\in Y$ and $T_b=P_b^{-1}$. On actual triangles
$$
 (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0
$$
use the full multiplicity $m=m(a,b,c)$, with $M=n^{-3}\sum m^2$. The [octahedron estimate (6)](ramsey/octahedron-diamonds.md) gives $M=o(n)$.

In the missing-sign case choose a slowly diverging $l_n$ as follows. For an arbitrary $D\subset Z$ let
$$
   A_b^D=T_b(B_b\cap D),\quad
   \Gamma_{bs}^D=\{p\in A_b^D:f(p,s)=h(s,P_b p)\}.
$$
Let $e_n$ be the supremum over **all** $D\subset Z$ of
$$
       \mathbb E_{b,s\in Y}\frac1n
       \left|\sum_{t\in D\cap B_b} f(T_b t,s)h(s,t)
              +\sum_{t\in D\cap B_s} f(T_s t,b)h(b,t)\right|.
$$
The elementary counting proof of (17) below with full label set gives $e_n=o(1)$ uniformly, without dividing by the size of $D$. Take $\delta_n=\sqrt{e_n}+1/n$ **before** choosing $l_n$ in §2.

For each fixed $L$ and fixed $\epsilon>0$, uniformly over $|D|\ge\epsilon n$, only $o(n^3)$ triangles satisfy
$$
             m<L,\qquad |\Gamma_{bs}^D|\ge |A_b^D|/2-\delta_n n.             \tag{3}
$$
Indeed $|A_b^D|=|D|/2+o_{L^1(b)}(n)$ by cut. The proof of [column masks §7](column-masks.md) applies with the same table and with common row set $A_b^D$ in place of $A_b$. The path identities on bounded multiplicities are unchanged on this subset. More explicitly, on a contrary subsequence choose a good $b$ with a quadratic number of these occurrences and $o(n^3)$ errors in the sign identity there. In the table $C(a,s)=c$ each column is injective, each row has multiplicity at most $L$, and all the rich columns have the masks in (3) on which $g(p,c)=g(a,P_b p)f(p,s)$. The masks have relative sizes at least $1/2-o(1)$ as required by the table lemma, giving a contradiction. The argument allows $D$ to vary with the order. Take $l_n\to\infty$ sufficiently slowly for (3) to hold at $L=l_n$ for every fixed $\epsilon>0$ by a countable diagonal. The occupied-sign case does not use this cutoff.

One can use the following specific ranks in (2), making the choices on the two index sets separately if the signs alternate,
$$
     k=\begin{cases}
          \max(1,\lceil M\rceil),& K_+\to0,\\
          \max(1,\lceil M\rceil,\lceil n/l_n\rceil),& K_-\to0 .
       \end{cases}                                                \tag{4}
$$
In the second line $l_n$ is chosen as above. Both ranks are sublinear. No gap between successive singular values is needed. Suppose along a further subsequence some rectangles $R=I\times J$ of relative side sizes at least $\delta$ violate (2) with $B_{1_Rg}(k)=o(1)$.

Use the norm
$$
      \mathcal B(A)=\sqrt{B_A(k)}
         =\sup_{\operatorname{rank} U\le k,\ \|U\|_2\le1}
                   |\mathbb E_{x,z} A(x,z)U(x,z)|,               \tag{5}
$$
with normalized Frobenius norm. This follows by projection onto the test's column space and the singular value decomposition. Restriction, transpose, injective relabelling and multiplication by bounded separated weights of magnitude at most one all contract this norm. For any fixed multiple of the rank, the new norm is at most the old norm times the square root of the rounded-up multiplier.

Use the symmetric positive-kernel operator
$$
        A u(p,z)=4\mathbb E_b F(p,b)H(b,z)u(T_b z,P_b p),         \tag{6}
$$
with undefined terms zero. Write $M_b$ for a single summand without the coefficient four, acting on kernels by a supported transposition. It contracts $\mathcal B$. The angle flip says $\mathbb E_b\|M_b g+1_{A_b\times B_b}g\|_2^2=o(1)$. Consequently, for every bounded mask $u$,
$$
       \mathcal B(g\,Au)\le4\mathcal B(gu)+o(1)\|u\|_\infty.
$$
Indeed $g M_b u$ differs from $-M_b(gu)$ only at failed flips, with the displayed mean cost. All products of kernels here are entrywise. In particular every fixed iterate from $1_R$ still has vanishing $\mathcal B$ after multiplication by $g$.

## 3. An invariant zero-one relation

Define $V=\sum_{d\ge0}8^{-d}A^d1_R$. It has values in $[0,2]$, satisfies $AV=8(V-1_R)$, and $\mathcal B(gV)=o(1)$ by truncation and §2. Moreover $V$ is an average of products of two bounded one-vertex functions with total coefficient at most two. This follows by composing (6) on a product and using the geometric series. Consequently at each fixed tolerance it can be approximated in normalized $L^2$ by a step function on a bounded number of row and column classes. One proof samples a bounded number of products, with mean squared error at most four divided by the sample size, and rounds the factors on a fixed mesh.

After a subsequence the distributions of $V$ converge weakly on $[0,2]$. At a positive continuity point $q<1$, put $R_q=1_{\{V\ge q\}}$. The following three properties can be obtained simultaneously for $L=R_{q_n}$ with $q_n\downarrow0$ sufficiently slowly.
- $L=1$ on $I\times J$, and $\mathcal B(gL)=o(1)$.
- The total weighted probability of a change of $L$ under (6) is $o(1)$.
- For each fixed tolerance, $L$ has a step approximation in normalized $L^1$ with a bounded number of classes on each side.

For the second assertion, the flux from $L=0$ to $L=1$ at fixed $q$ is bounded by
$$
         \int_{\{V<q\}} A R_q \le (8/q)\int_{\{V<q\}} V.
$$
The limiting right side tends to zero through continuity points by dominated convergence, including any atom at zero. Reverse flux is identical. For the first assertion, at every fixed continuity point $q>0$ the threshold $R_q$ can be approximated in normalized $L^2$ to arbitrary fixed accuracy by $V P(V)$ for a fixed polynomial $P$. Indeed use a continuous ramp supported away from zero, divide by the argument and approximate uniformly on $[0,2]$. Every fixed power of $V$ is a sum or average of bounded separated weights with bounded total coefficient. Hence $\mathcal B(gV P(V))=o(1)$ by (5), and then $\mathcal B(g R_q)=o(1)$ by approximation. Take the thresholds down sufficiently slowly. Also $V\ge1$ on $R$. For the third, at any fixed continuity point use the step approximation of $V$ and discard a small interval around the threshold. In taking the diagonal through a decreasing sequence of such thresholds, the $L^1$ differences from every earlier indicator converge to the corresponding differences of the limiting masses of the upper level sets, taking the later threshold down to zero. This follows by requiring the empirical mass at each current threshold to differ from its limit by $o(1)$ along the diagonal. Thus a fixed earlier level suffices at each fixed accuracy.

Let $d_X$ be normalized Hamming distance between rows of $L$, and $d_Z$ that between columns. For every fixed radius and every fixed exceptional fraction, all but that fraction of either axis have balls of the stated radius of size at least a fixed positive multiple of $n$. Indeed choose the step approximation sufficiently accurate, retain vertices with row or column error below a third of the radius, and discard parts with few retained vertices.

On actual pairs at $b$ these distances satisfy
$$
 \mathbb E_{b,x,x'} F(x,b)F(x',b)
    |d_X(x,x')-d_Z(P_b x,P_b x')|=o(1).                          \tag{7}
$$
For the first distance restrict its column average to $B_b$ and multiply by two. This costs $o(1)$ in mean absolute error by cut of $H$, fixing $x,x'$ first. By invariance the two rows on this set become the two columns at $P_b x,P_b x'$ on $A_b$ up to vanishing mean error. Remove $A_b$ using the cut estimate on $F$, changing variables by injectivity at $b$ first. This also proves the version starting with two columns.


## 4. Finding a rectangle made of metric balls

The point of this step is to get zero limiting energy on a rectangle containing whole metric balls, with a radius fixed before taking the limit in $n$. Merely thickening $I,J$ at a fixed radius need not preserve zero energy.

Define
$$
 u(x)=\mathbb E_{z\in J}(1-L(x,z)).
$$
Pass to a further subsequence where its law converges. Let $I_1=\{u\le \alpha_n\}$ with $\alpha_n\downarrow0$ so slowly that the relative size tends to the mass of the limiting atom at zero. This includes $I$. Put $v(z)=\mathbb E_{x\in I_1}(1-L(x,z))$. Its mean on $J$ is at most $\alpha_n$. Again pass to a subsequence and let $J_1=\{v\le\alpha'_n\}$ capturing the limiting atom at zero as before, with $\alpha_n=o(\alpha'_n)$. This contains all but $o(n)$ vertices of $J$. Then
$$
 \int_{I_1\times J_1}(1-L)=o(1),\qquad
 \lim_{\rho\downarrow0}\limsup_n
 \left(\Pr(\alpha_n<u\le\rho)+\Pr(\alpha'_n<v\le\rho)\right)=0.     \tag{8}
$$
The second follows at continuity thresholds and hence from above at all radii. The two functions are Lipschitz for their distances, with constants at most $1/\delta$.

Write $B(x,z)$ for the set of labels moving $(x,z)$ into $I_1\times J_1$ under (6). The mean of $|B(x,z)|/n$ is at least $\delta^2/4-o(1)$ by symmetry and $A1=1+o_{L^1}(1)$. Fix $\gamma>0$ such that a positive fraction of pairs have $|B(x,z)|\ge\gamma n$. Also
$$
                 \mathbb E_{x,z}(1-L(x,z))|B(x,z)|/n=o(1)       \tag{9}
$$
by (8), boundedness of $A1$ and invariance.

Choose a fixed small $r>0$ such that in (8) at $\rho=3r/\delta$ the two exceptional fractions together are eventually below $\gamma/32$. For a positive fraction of centres $(x_0,z_0)$ the following hold simultaneously.
1. $|B(x_0,z_0)|\ge\gamma n$.
2. On each axis the ball about its centre of radius $r/100$ has size at least a constant times $n$.
3. For all but $o(n^2)$ targets $(x,z)$ the set $B(x_0,z_0)$ contains at least $\gamma n/8$ labels active at $(x,z)$. Also for all but $o(n^2)$ targets there are only $o(n)$ labels active at both pairs violating either distance comparison (7) by more than $r$.
   
For property 2 use the ball bound with an exceptional fraction well below the fraction in property 1. For the first assertion of property 3 fix the centre and apply cut to $F,H$ with the prescribed label set, then with the surviving set at each $x$. Errors are uniform in that initial set. The second assertion follows by (7) and averaging over centres and targets. We can choose one such centre at each order.

Let $C$ and $D$ be its two radius-$r$ balls on $X$ and $Z$, respectively. For a typical target in $C\times D$, the two images at any common good label are within $2r$ of the centre images in the appropriate metric. If the centre images belong to $I_1\times J_1$, the target images therefore satisfy $u,v\le3r/\delta$ for large orders. By (8) at most $\gamma n/32$ such labels can miss $I_1\times J_1$, because $b\mapsto T_b z$ and $b\mapsto P_b x$ are each injective on their domains at a **fixed target**. Thus $|B(x,z)|\ge\gamma n/16$ for all but $o(n^2)$ targets there. By (9), $L=1$ almost everywhere on $C\times D$ up to vanishing error.

Because $\mathcal B(gL)=o(1)$, restriction and the vanishing area of the difference on this rectangle give
$$
                     B_{1_C g1_D}(k)=o(1).                         \tag{10}
$$
Here the normalized Frobenius error is the square root of the exceptional area. No pointwise estimate on a singular projection is used.

## 5. A common supply of labels

Put $C_0$ equal to the $X$ ball of radius $r/4$, $D_0$ equal to the $Z$ ball of radius $r/8$, and $D_1$ equal to the $Z$ ball of radius $r/2$. All these sets have positive density. There is a set $S\subset Y$ of positive density for which, up to $o(n^2)$ exceptional incidences in total,
$$
  T_b(D_0)\subset C_0,\qquad P_b(C_0)\subset D_1,\qquad
                         T_b(D_1)\subset C\qquad (b\in S).         \tag{11}
$$
Images always use the defined part only. By cut of $G$ there are $\Omega(n^2)$ edges between the two balls of radius $r/100$. By (7) almost every such edge $(x_b,b,z_b)$ compares distances with all but $o(n)$ edges at its label to accuracy $r/100$. Keep one such reference at each possible label. The triangle inequality and the displayed radii give (11). The exceptional counts are valid under bounded extra free indices, as used below.

## 6. The path signs become exact on the rectangle

Write $W(p)=g(p,c)g(a,P_b p)$ at a triangle, $p\in A_b$. With $X_0=g(p,t)$ and $\sigma$ the vanishing sign we have, up to $o(n^4)$ errors on $p\in C,\ c\in D$,
$$
      W(p)=
      \begin{cases}
           f(p,s)&X_0=\sigma,\\
           h(s,P_b p)&X_0=-\sigma .
      \end{cases}                                                \tag{12}
$$
For the proof first note
$$
            n^{-3}\sum_{\tau:c\in D}
                 \left|\mathbb E_p 1_C(p)F(p,b)W(p)\right|=o(1).
                                                                    \tag{13}
$$
Decompose $1_C g1_D$ on the first factor of $W$ into its first $k$ terms and the residual. The leading term costs $o(1)$ by (10) since each $c$ occurs in at most $n^2$ triangles. Write $\lambda$ for the normalized residual operator norm. We have $k\lambda^2\le B_{1_C g1_D}(k)=o(1)$. For fixed $a,b$ the squared sum of the residual averages over $c$ is at most $n\lambda^2$. Over all $a,b,c$, pair those averages with the multiplicities by Cauchy–Schwarz. This costs at most $\sqrt M\,\lambda=o(1)$ in (13) by (4).

On $p\in C\cap A_b$ the baseline of [centre split §2](centre-split.md) has size $|C|/4+o_{L^1(\tau)}(n)$. For the $f$ part count $F(p,s)=1$ in this set by cut at fixed $b$, and then $X_0=\sigma$ by cut at fixed $b,s$ as $t$ varies. For the $h$ part use the same steps on $P_b(C\cap A_b)$ before testing $X_0=-\sigma$. Each $b,s,t$ determines the triangle. The angle at $b$ supplies the opposite centre sign with at most $n$ choices of $s$ per error. Thus the baseline, on which $W=1$ up to $o(n^4)$ errors by $K_\sigma\to0$, occupies half the available rows in triangle mean. By (13) this exhausts the positives when $c\in D$, proving (12).

For $\sigma=+1$ take $t\in D_0$ and the indices $i=T_b t$ with $b\in S$. At almost every such $t$ there are $|S|/2+o(n)$ indices by cut. Almost all are in $C_0$ by (11). By [centre split §3](centre-split.md) the tournaments on these indices have $\Omega(n^4)$ ordered directed cycles in total. Every extra symbol on a cycle belongs to $D_1$ except for $o(n^4)$ choices by (11). For instance a failed incidence at $(r,s)$ leaves at most $n$ choices of $t$, determining $a=T_s t$ and $b=M_t r$, then at most $n$ choices of the third index. In the notation of that section a cycle $p\to r\to a\to p$ has $X_0=+1$ and $F(p,s)=0$. Thus (12) forces $W=-1$ at all three rotations, whereas their product is $+1$. The ordered cycles inject into the test records, giving the contradiction.


## 7. A localized product test for the missing sign

It remains to consider $\sigma=-1$. Put
$$
      U_a(p,s)=F(a,s) f(p,s)g(p,P_s a),\qquad
      m_a^S(p)=2\mathbb E_{s\in S} U_a(p,s).
$$
We claim that for any tests $V_a$ bounded by one, of rank at most $k$, supported on $a,p\in C_0,\ s\in S$,
$$
              \left|\mathbb E_{a,p,s} V_a(p,s)U_a(p,s)\right|
                                    =o(1)                        \tag{14}
$$
uniformly. Here $k$ is still (4). Follow [missing paths §§3–4](missing-paths.md) on a restricted set of path labels. For $a,p\in C_0$ and $j,s\in S$ take paths
$$
 u=P_j a,\quad z=P_j p,\quad x=T_s u,\qquad
                      F(a,s)=1,\quad G(p,u)=0.
$$
Only defined maps are used. Up to $o(n^4)$ errors the triangle $(x,s,u),(a,j,u),(a,s,P_s a)$ has three missing outer pairs by its three angle flips, and (11) gives $P_s a,z\in D_1$ and $x\in C$. For example an exception on $s,u$ leaves at most $n$ choices of $j$, determining $a$, and at most $n$ choices of $p$. Each angle exception likewise leaves at most one free extra test coordinate by the triangle reconstruction. By (12) with $p$ as test row,
$$
                        U_a(p,s)=g(x,z)
$$
outside $o(n^4)$ paths. At fixed $a,j$ the path conditions are a rectangle on $p,s$ and the maps to $z,x$ are injective. Restrict also to $x\in C,z\in D$ before pairing the right side with $V_a(p,s)$, still a rectangle restriction. The pairing with full denominators is $o(1)$ by (10), since the relabelled bounded test has rank at most $k$. On the left this extra restriction can be removed at the stated error cost.

For clarity the resulting weight of $V_a(p,s)U_a(p,s)$ is
$$
    \mathbb E_{j\in S} F(a,j)F(p,j)(1-G(p,P_j a))H(s,P_j a).
$$
Remove $H(s,P_j a)$ at its mean $1/2$ by cut at fixed $a,p$, using injectivity in $j$. Expand $4F(p,j)(1-G(p,P_j a))$ on the surviving labels. The constant term uses concentration of the degree of $a$ into $S$, the two linear terms vanish in mean absolute value by cut of $F,G$ at fixed $a$ as $p$ varies, and the product gives $-m_a^S(p)/2$ before the factor $1/4$ from the expansion. Thus the label average before restoring the mean of $H$ is $(1-m_a^S(p))/8$ up to vanishing mean absolute error. Restoring that mean gives $(1-m_a^S(p))/16$. Therefore
$$
            \mathbb E_{a,p,s}(1-m_a^S(p))V_a(p,s)U_a(p,s)=o(1).
                                                                    \tag{15}
$$
All replacements are uniform for the original bounded test. The cut estimate removing $H$ concerns the integrated pairing rather than a pointwise replacement.

The restricted bias still satisfies $m_a^S(p)+m_p^S(a)=o_{L^1(a,p)}(1)$. Indeed count those $j\in S$ with $F(a,j)F(p,j)G(p,P_j a)=1$. By exactly the expansion above with the other sign, their number divided by $|S|$ is $(1+m_a^S(p))/8+o_{L^1}(1)$. The reverse count uses the same $j$ and the two counts add to $1/4+o_{L^1}(1)$ by the angle at $j$ and cut of $F$. This is why the restriction is placed on labels shared in the two orders. Test (15) with $1_{C_0}(a)1_{C_0}(p)1_S(s)\operatorname{sign}m_a^S(p)$ of rank at most one. After the $s$ average the term $m_a^S(p)|m_a^S(p)|$ cancels up to $o(1)$ by skew and symmetry of the two row sets. Hence $\mathbb E_{a,p}1_{C_0}(a)1_{C_0}(p)|m_a^S(p)|=o(1)$ and (14) follows.

## 8. Common output vertices and opposite orders

Select triangles with $b,s\in S,\ t\in D_0,\ m\ge l_n$ and with $a,r\in C_0,\ c\in D_1$. Call the list $\mathcal L$. The last three restrictions cost $o(n^3)$ by (11), since each incidence in a triangle has at most $n$ extensions. Then
$$
       \sum_{\tau\in\mathcal L}
       \#\{p\in C_0\cap A_b: f(p,s)\ne h(s,P_b p)\}=o(n^4).       \tag{16}
$$
Indeed at each fixed $a,b$ put $1_{C_0\cap A_b}(p) W(p)$ in column $s$ for every selected triangle. Columns are well defined by $a,b,s$. Each different $c$ accounts for at least $l_n$ of at most $n$ triangles at $a,b$ before selection, so these tests have rank at most $n/l_n\le k$. Use (14) at each fixed auxiliary $b$ and average afterwards. The resulting signed sum of $W U_a$ on the indicated tests is $o(n^4)$. On (12) its integrand is
$$
       X_0-(1+X_0)1_{\{f(p,s)\ne h(s,P_b p)\}},
                   \qquad X_0=g(p,t).
$$
Both terms containing $X_0$ alone or multiplied by the disagreement indicator have negligible sum by cut at fixed $b,s$ as $p,t$ vary, since membership in the triangle list depends only on $t$ there. This proves (16).

Now restrict the comparison at label $b$ to the rows $A_b^{D_0}$, of which all but $o(n^2)$ in total lie in $C_0$ by (11). Write
$$
      d^0_{bs}=\frac2{|D_0|}
           \sum_{t\in D_0\cap B_b} f(T_b t,s)h(s,t).
$$
The following estimates hold in mean absolute error over $b,s\in S$,
$$
   d^0_{bs}+d^0_{sb}=o_{L^1}(1),\qquad
   \#\{\tau\text{ at }b,s:t\in D_0\}
              = |D_0|(1+d^0_{bs})/8+o_{L^1}(n).                 \tag{17}
$$
For the second, count $t\in D_0\cap B_b$ with $F(T_b t,s)=H(s,t)=1$. This gives the triangles up to angle errors. Expand the two indicators, using $\#(D_0\cap B_b)=|D_0|/2+o_{L^1}(n)$ and cut on each linear term with $b$ fixed and $s$ varying. The two opposite counts add up to $|D_0|/4+o_{L^1}(n)$ since on $D_0\cap B_b\cap B_s$ exactly one orientation occurs up to the angle error at $t$. This proves skew. Crucially both orders use the **same $D_0$ on $Z$**, even though the corresponding row sets are different.

Keep a pair if the raw sum defining $d^0_{bs}$ is at least $-2\delta_n n$, equivalently the mask in (3) meets its threshold for $D=D_0$. By the definition of $e_n$ and Markov, for all but $o(n^2)$ pairs at least one of the opposite orders is kept, including pairs with both normalized sums close to zero. Thus the restricted count in (17) loses $o(n^3)$ in total on these ordered pairs on passing to $\mathcal L$. For each such pair the number of discrepancies on $A_b^{D_0}$ is $|D_0|(1-d^0_{bs})/4+o_{L^1}(n)$. By (16) and (17) this forces $d^0_{bs}=1+o_{L^1}(1)$ on the kept pairs, with normalization by $|S|^2$. Indeed on kept pairs $d^0_{bs}\ge-4\delta_n n/|D_0|=-o(1)$, so they have a linear triangle count except on a negligible set, and the positive excess above one is negligible by the degrees. Since at least one order is kept almost everywhere, skew now gives
$$
                   \mathbb E_{b,s\in S}(1-|d^0_{bs}|)_+=o(1).
                                                                    \tag{18}
$$

## 9. Six edges finish the contradiction

Use the dense family of edges $e=(p,b,t)$ with $b\in S,t\in D_0$, of size $(1/2+o(1))|S||D_0|$ by cut on $H$. For such an edge put $u_e(s)=f(p,s)h(s,t)$. By (18) and the label degrees, almost every edge and test $s\in S$ has $u_e(s)=\operatorname{sign}d^0_{bs}$. By skew, for all but $o(n^4)$ pairs of edges in this family
$$
                     u_e(b_{e'})u_{e'}(b_e)=-1 .
$$
Here $b_e$ denotes the label at $e$. On adjacent pairs there are only $o(n^3)$ exceptions by the original angles. Apply the six-cycle argument of [product columns §1](product-columns.md) to the simple dense bipartite graph on $X,Z$ of these edges. There are $\Omega(n^6)$ labelled simple six-cycles by squaring counts of three-step paths, and an exceptional adjacent or nonadjacent pair costs at most $O(n^3)$ or $O(n^2)$ completions respectively. Thus on some simple six-cycle all fifteen comparisons are negative. Their product equals one because each edge has positive self-test and each vertex occurs twice in the product at each fixed label. This contradiction proves (2) and hence (1)'s implication for both signs.


## 10. Bounds in terms of the distribution of multiplicities

There is a rate variant independent of separated ranks. Let $k=k_n$ be any positive integer at most $n$, fixed in advance. Use uniform probability on the actual triangle list, of size $(1/8+o(1))n^3$.

* If $K_+\to0$, (2) holds at **every** $k$ for which $m/k$ is tight.
* If $K_-\to0$, (2) holds at **every** $k$ for which both $m/k$ and $n/(mk)$ are tight.

Here tightness of a nonnegative variable means that the limiting upper tail tends to zero as the fixed bound increases. Neither claim in this section requires the octahedron estimate or the column mask lemma if the indicated tightness is known independently.

For the first replacement, §6 only needs (13). Restrict to $m\le Hk$ at fixed $H$. There $\sum m^2/n^3\le Hk$ for the restricted sum, which gives the residual cost at most $\sqrt{Hk}\,\lambda=o(1)$. The rest costs at most its fraction for the original bounded integrand, so send $H$ to infinity. In the missing case (14) also holds for tests of rank $\le Hk$ for every fixed $H$ by (5). In §8 take $m\ge n/(Hk)$ instead of $m\ge l_n$ and obtain (16) for this selection. Letting $H$ tend to infinity proves (16) for the full selection without a multiplicity restriction by the second tightness assumption. Then (17)–(18) follow directly since no small multiplicities have to be discarded on the kept pairs. The small negative threshold still handles a possible atom at zero.

For $R=I\times J$ write $D_4(R)=\sum_j\sigma_j((1_Rg)/n)^4$. Since $B_{1_Rg}(k)^2\le k D_4(R)$, we have in particular
$$
      K_+\to0\quad\Longrightarrow\quad
      \liminf_n\ \min_{|I|,|J|\ge\delta n} M D_4(I\times J)>0
                       \qquad(\delta>0\text{ fixed}).              \tag{19}
$$
Use (4) and $M\ge n^{-3}\sum m=1/8+o(1)$. At the intermediate scale, if $m/\sqrt n$ and $\sqrt n/m$ are tight, even $\sqrt n\,D_4(R)=o(1)$ on a single positive-area rectangle suffices for both signs. The assertion follows by taking a subsequence with a fixed vanishing sign if the lower limit were zero. There is no assumption here that this scale occurs in an arbitrary host.

## 11. Finite accounting

[DATA] [check_codex_local_centres.py](code/check_codex_local_centres.py) ran on 11,925 partial squares. It checked 73,533 mask expansions and the same number of opposite counts on common output sets, 74,117 restricted bias expansions, 1,593 path identities, 6,013 one-product comparisons, 14,292 rank budgets, 10,088 six-cycle products, 672 flux checks and 136,656 exact distance comparisons in cyclic examples. The script retains the finite angle corrections. It does not certify compactness, spectral limits, cut estimates or any of the hand proofs.
