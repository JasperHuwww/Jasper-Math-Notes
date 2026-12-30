# Both extreme conditional means at a saturating rectangle

[PROOF, provisional hand proof] We use the six positions of [negative faces](negative-faces.md). The new step is to resample a test row while keeping the four reference predictions nearly unchanged. A collision of the two comparison indicators under this resampling tests **two** probability factors for each direct label and just **one** for each reference label in the limit. The conditional first moments used below never require the joint load of all six labels.

## 1. Statement

In the assumptions of negative faces §1, with the same arbitrary approximation $S$ and dense restrictions, one has
$$
 \boxed{\quad\lim_{\epsilon\downarrow0}\liminf_n
   \mathbb E_{s\in I,y,z} B(y,z)1_{\{S_s(y,z)\ge1-\epsilon\}}>0.\quad} \tag{1}
$$
In particular this and negative faces (1) hold for the **same** approximation. Here $N=O(n^2)$ in the half regime, $\mathbb E DK_3=o(1)$ and the symmetric binary graph $D$ has density $1/2+o(1)$ on the positive rectangle $I\times J$. The mark $B$ consists of actual cells $(y,k(y,z),z)$ with $k(y,z)\in J$. On the mark put $p_s=(1+S_s)/2$, setting it to zero elsewhere. Recall that $|S|\le B$, that $S$ approximates $B(2D(s,k)-1)$ in the three-pair testing seminorm with vanishing error, and that at each fixed $L^1$ accuracy it has a bounded approximation by a function on three pair partitions of bounded complexity. See [label product bands §2](label-product-bands.md) for existence after extraction.

There is a stronger statement. Start with any dense restrictions absorbed into $I,B$ and set
$$
       A_s(y,z)=p_s(y,z)(1-p_s(y,z)).                              \tag{2}
$$
There exists $c>0$ such that at **every fixed** accuracy $\epsilon>0$, for all sufficiently large orders, there is a set $L\subseteq I\times B$ of normalized mass at least $c$, a union of boundedly many tests $u(s,y)v(y,z)=1$ with binary factors, on which
$$
        \mathbb E 1_L A_s\le\epsilon .
$$
The union size is bounded in terms of the accuracy and sequence. A Boolean function of bounded partitions of all three pairs predicts the actual sign on this set with error at most $O(\epsilon)+o(1)$ in the full denominator. Both signs have half of the set's mass up to $o(1)$ at each fixed accuracy. In particular selection needs only **two** pairs, even though decoding can use all three. There is also a version selecting by $(s,z),(y,z)$ by transposition, possibly with a different set. This statement gives a uniform mass bound before choosing the accuracy. Merely proving that every subsequential weak limit of the scalar law has a positive atom would leave open whether the sizes of those atoms have a positive infimum.

## 2. A separation estimate independent of the number of classes

Keep the parameters of negative faces §§2–5, including the test $L(y,o)$ there. The supply argument (3)–(5) and the proper-product estimate (9) there use no cancellation of small factors and hold under the present assumptions. Write the direct labels as $i,l$ and the reference labels in order as $o,o',b,b''$. Take full means on the retained parameters $\omega=(t,u,t',a,a',b')$ with zero contribution from excluded ones. Write $\pi$ for the reference omitting $a$. Recall the following facts.

* Every five of the six labels have subuniform joint load, by the path left after deleting an edge. At least a fixed positive mass of parameters have at least $\delta n$ seed records with distinct $y=Y_j(t)$. The indicators $U_\omega(y),V_\omega(z)$ satisfy $U_\omega(y)=1$ at the seeds up to vanishing mean error. On $U_\omega=1$ the direct and reference transports at that row are within $o(1)$ in whole-vector distance.
* Put $W_\pi=B(S_o+S_{o'})_+^2/4$, $d_\pi(y)=\mathbb E_z W_\pi(y,z)$. For some fixed $\xi>0$, all but negligible seed mass has $d_\pi(y)\ge\xi$ by negative faces §5. We have
$$
  \mathbb E_{\omega,y,z} W_\pi(y,z)|U_\omega(y)-V_\omega(z)|
                     p_i p_l p_b p_{b''}=o(1).                    \tag{3}
$$
Here and below the probabilities are evaluated at the indicated row and symbol. These are precisely the conclusions **before** dropping the factors in negative faces §4.

Let $H_\pi(y,y')$ be any nonnegative kernel with row means $d_\pi(y)$, bounded by a fixed constant $C$. Then
$$
   \liminf_n\mathbb E_{\omega,y,y'}H_\pi(y,y')
                     |U_\omega(y)-U_\omega(y')|\ \ge c_0>0          \tag{4}
$$
where $c_0$ is independent of $C$. This uniformity concerns the limiting lower bound, with $C$ fixed as the order goes to infinity.

Here are details. Retain mass at least $\zeta>0$ with at least $\delta n$ seeds in $Y_\pi=\{d_\pi\ge\xi\}$ satisfying $U_\omega=1$, decreasing $\delta,\zeta$ once. On $Y_\pi$ approximate $U_\omega$ by $H_\pi U_\omega/d_\pi$ using probability matrix multiplication. Its $L^1$ cost is at most the parameter's integrand in (4) divided by $\xi$. At each reference the images have a bounded-size $L^1$ net at any fixed radius, since the normalized operator on these rows has Hilbert–Schmidt norm at most $C/\xi$. This follows also by dropping singular values below the radius divided by two and netting the remaining finite-dimensional ball. Choose $\gamma>0$ small enough for the fixed-strip argument of [comparison components §§5–6](comparison-components.md) at seed density $\delta$, for example $\delta^3/10^7$. If the mean in (4) were below $\zeta\xi\gamma/16$, a positive mass of parameters would be within $\gamma/4$ on $Y_\pi$ of the indicated image. Use a net of radius $\gamma/4$ and round at $1/2$. This gives approximation by indicators with error at most $\gamma$ on $Y_\pi$.

As in negative faces (7), keep only $k$ with $Y_k(t)\in Y_\pi$ in the fixed strip, besides all reference activations and the chosen approximating indicator. For a typical reference leaving linearly many direct indices, one net point still leaves linearly many such indices. It keeps at least $(\delta-\gamma)n$ records at each, and the full-denominator distance on the resulting strip is at most $2\gamma+o(1)$ per index. The mean errors involving the real records can be trimmed before choosing that net point. Thus the fixed-strip packing and triangle removal contradiction applies. In particular no accuracy needs to be chosen after division by the net size. This proves (4).

## 3. Resampling and the price of small classes

Fix an accuracy $1/h$. Use a bounded pair-partition approximation to $S$ of mean absolute error at most $1/h$ (or this amount plus $o(1)$). At fixed $\pi,z$ partition rows by
1. the class of $(y,z)$, including the mark $B$,
2. the four classes of $(s,y)$ for the reference letters $s$.

The $(s,z)$ classes are already fixed. Write $A_\pi(y)$ for the vector in item 2 and $C(y,z)$ for the class in item 1. The number of combined classes is at most $L_h$, independent of the order. The mass of a class $(A,C)$ is
$$
 d^\pi_{AC}(z)=\mathbb E_y 1_{\{A_\pi(y)=A\}}1_{\{C(y,z)=C\}}.
$$
Put $\kappa_h=1/(hL_h)$ and $r(d)=\min(1,(2d/\kappa_h-1)_+)$. Define $K_\pi(y,y',z)$ to be zero unless both rows are in the same class, in which case take $r(d)/d$ with $d$ the class mass. Both one-row marginals at fixed $\pi,z$ are at most one. The total loss is at most $1/h$, since only classes of mass below $\kappa_h$ are affected. The ramp makes the multiplier Lipschitz when extended by zero at zero.

Put the following finite measure on $(\omega,y,y',z)$ relative to the full product denominator, always restricting to the retained parameters:
$$
       B(y,z)\,K_\pi(y,y',z)\,|U_\omega(y)-U_\omega(y')|.          \tag{5}
$$
Both row projections, keeping $\omega,z$, are dominated by the original measure. The four reference $p_s$ values at $y,y'$ differ in mean by $O(1/h)+o_h(1)$ under (5), since the approximants agree and each one-label marginal is dominated. The notation $o_h(1)$ means vanishing at fixed $h$ as $n$ tends to infinity.

In (4) use the kernel
$$
  H_\pi(y,y')=\mathbb E_z W_\pi(y,z)K_\pi(y,y',z)
     +\mathbb E_z W_\pi(y,z)\left(1-\mathbb E_{y''}K_\pi(y,y'',z)\right).
$$
The second term is constant in $y'$ and costs at most $1/h$ in total. The row mean is exactly $d_\pi$ and the kernel is bounded by $1+2/\kappa_h$. Thus on (5)
$$
             \int (p_o(y,z)+p_{o'}(y,z)-1)_+^2
                      \ge c_0-1/h-o_h(1).                         \tag{6}
$$
In particular the large bound on the reciprocal class sizes never multiplies a fixed approximation error.

## 4. Proper conditional means after resampling

Write $P_s=p_s(y,z)$ and $\widetilde P_s=p_s(y',z)$. For any position $s$, and any set $T$ of at most four **other positions**, (5) satisfies
$$
     \int (P_s-1/2)\,\psi((P_d,\widetilde P_d)_{d\in T})=o_h(1)    \tag{7}
$$
for any fixed bounded real test $\psi$ of the displayed arguments. The same holds for $\widetilde P_s$. We explain the dependence of the denominator in detail.

For fixed $h,A,C$ the functions $d^\pi_{AC}$ of $z$ admit a bounded-size $L^1$ net at every fixed accuracy uniformly in $\pi,n$. They are images of indicators under the fixed operator $1_{\{C(y,z)=C\}}$ of Hilbert–Schmidt norm at most one. Since the reciprocal with the ramp is Lipschitz at fixed $h$, its family has the same net property with bounded representatives. For every $A,C$ use a net representative indexed by $\pi$. The error in (7) is arbitrarily small at fixed $h$ by dropping the bounded indicators and averaging $z$. No error in approximating $S$ enters this net argument.

For a fixed choice of the two classes and of the representative, the remaining class restrictions are scalar functions of $(\omega,y,y')$ and the two fixed cell masks for $C$. The indicator choosing the representative is also scalar in $(\omega,y,y')$. These factors and the mismatch indicator can all be dropped **after taking absolute values of the symbol sum**. The numerator remaining depends on the parameter only through $s,T$. These at most five labels are dominated by independent uniform labels up to a constant by §2. Fix the values at $T$ and fix $y'$. We need only
$$
  \mathbb E_{s\in I,y}\left|\mathbb E_z
        B(y,z)(p_s(y,z)-1/2)A(y,z)\right|=o(1)                    \tag{8}
$$
uniformly for bounded $A$ independent of $s$. Indeed $A$ can include the cell masks, the representative, and $\psi$ with the other labels fixed. Replace $2p_s-1$ on $B$ by $q_s(k(y,z))$ using $\mathcal D$, with the sign of the sum in the $(s,y)$ mask. At fixed $y$ the labels as $z$ varies are injective, so the cut estimate on $D-1/2$ proves (8). This cut estimate follows by the four-subrectangle argument of [marked comparison characters §7](marked-comparison-characters.md). The argument for the second row just exchanges the rows. Sum the bounded number of contributions, take the limit at fixed accuracy and then improve the net. This proves (7).

## 5. Projecting the uncertainty before the final conditionings

We need an additional version of (7). For each row $y$ separately form a nested sequence of finite partition pairs on $(s,z)\in I\times Z$, with conditional means $C_s^j(y,z)$ of $A_s(y,z)$ at level $j$. Include $B(y,\cdot)$ in the initial symbol partition. Require
$$
  \sup_{|u|,|v|\le1}
      \left|\mathbb E_{s\in I,z}(A_s(y,z)-C_s^j(y,z))u(s)v(z)\right|
                       \le 1/j .                                  \tag{9}
$$
This takes bounded complexity at each fixed $j$, uniformly in $y,n$, by the elementary energy increment with signs. The partitions of $s$ and of $z$ and the table of block means can all depend on $y$. Start on any subsequence and extract further so the full squared norms at every fixed level converge. These limits increase to some $\ell\le1$. With a slow diagonal $C^*=C^{j_n}$, $j_n\to\infty$, we have
$$
 \|C^*-C^j\|_2^2=\ell-\lim_n\|C^j\|_2^2+o_j(1),\qquad
                  \mathbb E C^*=\mathbb E A .                            \tag{10}
$$
Use full product laws here. This auxiliary construction involves $A$ alone, independent of the resampling accuracy.

In the notation of (7) let $\mathbf C$ consist of the **twelve** values of $C^*$ at the six positions on both rows. For continuous $\varphi$ on this cube and continuous $\psi$ as there, at fixed $h$ one has on (5)
$$
 \begin{split}
 \int (P_s-1/2)\,\psi\,\varphi(\mathbf C)&=o_h(1),\\
 \int (A_s(y,z)-C_s^*(y,z))\,\psi\,\varphi(\mathbf C)&=o_h(1).
 \end{split}                                                      \tag{11}
$$
Both identities also hold at $y'$. To check them, approximate **only in $\varphi$** by level $j$ in all twelve coordinates. By (10), uniform continuity and the one-row marginal bounds, the error is arbitrarily small for large fixed $j$. At this fixed level the entire extra factor is a bounded sum of products of a scalar depending on $(\omega,y,y')$ and a function of $(y,y',z)$ independent of the parameter. Indeed enumerate the finitely many partition indices at each row. The real table entries in $\varphi$ are functions of the rows and the enumerated indices. These products are allowed in the proof of (7) even for labels outside $s,T$. The scalar is removed after taking absolute values. For the second identity replace (8) in that proof by the corresponding estimate for $A-C^*$, which follows from (9) with $j_n$ at every $y$ by choosing the signs of the inner sums. Thus the vanishing errors pay for the fixed net and fixed level first. Then send $j$ to infinity. In particular we never test the residual at level $j$ against an uncontrolled number of classes at that same level.

## 6. The limiting obstruction

Take subsequential weak limits of (5) pushed to the twelve probabilities and the twelve $\mathbf C$ entries at fixed $h$, then take a further limit as $h\to\infty$. These are measures of mass at most one on a fixed compact cube. Denote the last measure by $\mu$. We have the following facts.

1. $\mu$ has mass at least $c_0$ on $P_o+P_{o'}>1$ by (6). Each $\mathbf C$ coordinate law is dominated by $C_1$ times the limiting law of $C^*$ on the original mark in the full product denominator. Indeed the two row marginals are dominated by the original measure and each one-letter load is bounded. This passes to the limits by continuous nonnegative tests, with $C_1$ fixed independently of $h$. Extract also for convergence of the original marked law.
2. Reference probabilities agree with their copies by the $O(1/h)$ cost. For each position $s$, condition on $\mathbf C$ and on both probability copies of up to four **other** positions. For either copy of $s$ the conditional mean of its probability is $1/2$, and the conditional mean of its uncertainty $P(1-P)$ is its $\mathbf C$ coordinate. This follows from (11) on products of continuous tests by uniqueness of finite measures.
3. On $P_o+P_{o'}>1$ one has
$$
        P_i\widetilde P_i P_l\widetilde P_l P_b P_{b''}=0
                                      \quad\mu\text{-almost surely}. \tag{12}
$$
Indeed at the two rows the indicators $U$ differ in (5), so at least one of them differs from $V_\omega(z)$. Integrate the product of the two rows' factors $W_\pi p_i p_l p_b p_{b''}$ against (5). By the marginal caps and (3) the result is $o(1)$, even before taking the limit in $h$. The factors are continuous functions of the probabilities on the mark. Passing to the limit and using agreement on reference coordinates gives (12).

Suppose $P_o+P_{o'}>1$ and $\min\mathbf C>0$ simultaneously on a set of positive mass. On any positive subevent measurable in the allowed conditioning, two probabilities with means $1/2$ and positive mean uncertainties must be simultaneously positive on a positive subevent. Otherwise their sum is at most one with mean one. They would then be complementary bits, both with zero uncertainty.

Apply this first to $P_i,\widetilde P_i$ with two other positions in the conditioning. Retain both positives. Next apply it to $P_l,\widetilde P_l$ with three other positions. Retain both again. Finally apply it to $P_b,P_{b''}$ with **four** other positions, namely $o,o',i,l$. At this last step the two conditional statements use the same event, without conditioning one of the last two probabilities on the other. The resulting positive mass contradicts (12). Consequently on $P_o+P_{o'}>1$ one has $\min\mathbf C=0$ almost surely. By the coordinate domination the original marked law of $C^*$ has an atom at zero of mass at least $c_2=c_0/(12 C_1)$ in the limit. In fact one can require both entries of one of the three tested pairs of $\mathbf C$ to vanish, since a single positive uncertainty suffices at each step.

The order of these three tests is important. Attempting to impose two copies of each of the last two labels would need an extra argument. The only approximation of row types was for the four reference labels. No assumption on codegrees at a prescribed pair of testing rows is used.

## 7. A set selected by two pairs

On the last subsequence fix $0<\epsilon<1/4$. For sufficiently large fixed $j$, the set
$$
          L=\{(s,y,z):B(y,z)=1,\ C_s^j(y,z)<\epsilon\}
$$
has lower limiting mass at least $c_2/2$. Indeed the open threshold $C^*<\epsilon/2$ catches the limiting atom, and (10) bounds the loss by Chebyshev. On each row take the rectangles whose block means are below $\epsilon$. Thus at fixed complexity the selection uses only the two indicated pairs. Explicitly one may enumerate the cell index of the label partition and include in the symbol test the union of allowed symbol classes for that row and index. Since $A$ has conditional mean $C^j$ we have $\mathbb E 1_L A\le\epsilon$ exactly.

This argument began from an arbitrary subsequence. The constants for the separation and load were fixed on the whole sequence by the original positive densities. If some fixed accuracy failed at mass $c_2/4$ for every fixed complexity on arbitrarily large orders, take orders failing at increasing complexities. The extracted subsequence just obtained contradicts that failure. This gives the asserted quantifiers.

For each fixed accuracy, the two-pair marks test the cut of $D-1/2$ at each $y$ by injectivity, and (8) applies too. Hence the actual sign is balanced on $L$, and $\mathbb E1_L S=o(1)$. Choose a bounded three-pair approximant to $S$ of mean absolute error at most $\epsilon$. Its sign $T$, with either tie rule, satisfies
$$
    \mathbb E1_L(1-TS)
       \le \mathbb E1_L(1-|S|)+2\epsilon
       \le 4\mathbb E1_L A+2\epsilon\le6\epsilon .
$$
Now $1_L T$ is a bounded-complexity three-pair test after expansion, so replacing $S$ by the actual sign costs $o(1)$ at fixed accuracy. In particular for fixed $\eta>0$ the mass with actual sign positive on $L$ but $S<1-\eta$ is at most $3\epsilon+6\epsilon/\eta+o(1)$ by splitting at $T=-1$. First choose $\epsilon$ small in terms of $\eta$, then take the lower limit in the order. This proves (1), and the same calculation with negative sign also recovers negative faces (1).

The argument requires the two pairs in the selector to share the resampled row, or the transposed version to share the resampled symbol. It does not show that the selector uses only the cell and the probe separately, or that its complement can always be treated by another application of the theorem.

## 8. Finite accounting

[DATA] [Checks](code/check_codex_positive_faces.py) tested 21,930 resampled ordered pairs in 156 finite arrays, including 443 groups with fractional weights. The program verifies the marginal loss, exact degree restoration, the error payment by both row marginals, and the product bound by the two mismatch integrals. There are also 120 omitted-label sum tests, 144 nested energy identities, 768 two-pair selectors, 22,901 checks of the elementary complementary-bit implication and 90 successive conditional intersections. These check bookkeeping only. They do not establish the asymptotic separation, measure limits or the original saturation assumptions.
