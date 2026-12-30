# A linear tolerance for separated product charts

[PROOF, provisional hand proof using the earlier local group criterion] We combine the union comparison in [successive shifts](successive-shifts.md) with the fixed-radius tests in [ball stabilizers](ball-stabilizers.md). At each scale we can either translate the existing list or construct a fresh list from the initial test. The two options have the same diameter budget. This removes the remaining loss of [iterated precision](iterated-precision.md).

## 1. Statement

Let $E$ be a partial Latin table of order $n$, $N$ its number of unordered four-cell sets spanning at most seven vertices. Take three internally one-separated lists $X_x,Z_z,Y_i$ in any group with a bi-invariant metric. Write $M_q$ for the triples with
$\operatorname{dist}(X_x Z_z,Y_i)\le q$ and $A_\epsilon=E\cap M_\epsilon$. For fixed $m\ge1$ assume
$$
      0<\epsilon\le 2^{-70-m},\qquad R_*=2^{66+m}\epsilon\le1/16 .
$$
At $N=O(n^2)$, uniformly in three-part boxes $P$,
$$
            2^m |A_\epsilon\cap P|
                       \le |M_{R_*}\cap P|+o(n^2).                \tag{1}
$$
This remains true under $N<n^2\exp(c\sqrt{\log n})$ for some absolute $c>0$ as in [polynomial tolerance §5](polynomial-tolerance.md). The lists and metric group may vary with the order.

In particular, for fixed $0<\delta\le1$, if at least a fraction $\delta$ of a rectangle on any two parts, both of sizes bounded below in units of $n$, consists of actual cells satisfying the product equation to tolerance
$$
                              \epsilon\le 2^{-71}\delta,           \tag{2}
$$
then $N\ge n^2\exp(c\sqrt{\log n})$ for all sufficiently large $n$. We can count entirely inside those cells. Indeed take $m$ least with $2^m>1/\delta$, so $2^m\le 2/\delta$. The coarse table is partial Latin and its count in the same box is at most the rectangle area. Apply (1) to the indicated subtable as the host. One may take a smaller fixed $c$ than the one in the structural step.

At quadratic count the largest limiting chart density at precision $1/b$ is $O(1/b)$, also relative to any fixed positive-area rectangle. The order limit is taken before varying $b$. There is no effectiveness claim on the necessary order as a function of $b$.

## 2. A finite alternative at one chosen radius

Let $D$ be symmetric containing $1$, $W=D^{2000}$, $j\ge1$, and $t\ge a>0$. At least one of these alternatives holds.

1. Some $g\in D^{6000j}$ has $t<\|g\|\le t+a$.
2. There are $2^j$ elements of $D^{6000j}$, including the identity, of norms at most $t$ and pairwise distances greater than $a$.
3. There is a symmetric $K\subset W$ containing every element of $W$ of norm at most $a$, contained in the ball of radius $t$ and closed under the two operations (1) of ball stabilizers whenever the result lies in $W$.

Indeed if the interval is empty, the argument from (2) in [ball stabilizers §1](ball-stabilizers.md) applies directly at this $t$, with $m=j$ in that argument. The subproducts in its last case include the empty product. The search over many intervals at the beginning of that note is unnecessary here.

Start with a mark of $A_\epsilon$ of positive density $\gamma$ in units of $n^2$. Extract normalized rows $R$, with $B=R\cup R^{-1}\cup\{1\}$, as in polynomial tolerance §2. Whenever $T\subset R$ has size at least a fixed positive multiple of $n$, put $D=T^{-1}T$. For the parameters below the third alternative is excluded for all large orders under the upper bound on $N$. The precise requirements we use are
$$
       a\ge 2\cdot48\cdot800\,\epsilon,\qquad
       a\ge6\epsilon,\qquad t\le1/8 .                              \tag{3}
$$
Indeed use [ball stabilizers §§2–3](ball-stabilizers.md) with $k=400$. The resulting classes on $D^{400}$ identify points at distance at most $a$ and have diameter at most $t$. The cover of $B^{800}$ by $O(n)$ balls of radius $48\cdot800\epsilon$ gives the needed size bound for those classes. On the other hand $[D]$ has size at least $|T|$. The local approximate group $[D^2]$ and exact retained table then give the quantitative lower bound by [local discretization §§5–8](local-discretization.md), contradicting the chosen upper bound. The exclusion holds uniformly at a fixed lower bound for $|T|/n$, by taking a contrary subsequence. It uses only the original fine mark and is independent of the tests below.

## 3. Lengths and radii

At step $j$ for $1\le j\le m$ set
$$
 \begin{split}
   p_j&=6000j,\qquad h_j=3000j(j+1)=\sum_{i=1}^j p_i,\qquad h_0=0,\\
   w_j&=1000(h_j+2)^2\epsilon,\quad
   A_j=48(2p_j+1)\epsilon,\quad b_0=146\epsilon,\qquad
   \Delta_j=2^{50}j^5\epsilon .
 \end{split}
$$
For $0\le q_0\le4\epsilon$ define
$$
        q_j=q_{j-1}+\Delta_j,\qquad
        d_0=0,\qquad d_j=2d_{j-1}+4q_j .                          \tag{4}
$$
We will keep a set $V_j$ of shifts of diameter at most $d_j$, containing $1$. A successful probe at step $j$ may use any of these shifts at radius $q_j$.

Here are the numerical bounds. Since $h_j+2\le6002j^2$,
$$
    p_j(4A_j+2b_0+4w_j)\le2^{50}j^5\epsilon,\qquad
    q_j\le(2^{50}+4)j^6\epsilon .
$$
The series $\sum_{j\ge1}j^6 2^{-j}=9366$ follows by applying $x\,d/dx$ six times to $1/(1-x)$ and setting $x=1/2$. Consequently
$$
      d_m+q_m\le 5\cdot 2^m\sum_{j=1}^m 2^{-j}q_j
              \le5\cdot9366(2^{50}+4)2^m\epsilon
              \le R_* .                                          \tag{5}
$$
In particular $w_j<1/8$ and every cover used up to length $2(h_m+2)+1$ has radius below $1/2$ by $48(2(h_m+2)+1)\epsilon\le w_m$. At the chosen parameters
$$
               t=d_{j-1}+2q_j,\qquad a=2q_j,                       \tag{6}
$$
we have (3), $t\ge a$ and $2t=d_j$.

## 4. Simultaneous comparisons for the old and initial tests

Use one-separated probe lists $L,Z'$ of sizes comparable to $n$ and a finite one-separated target list $Y'$. Require covers of $LB^{2p_j}$ by $O(n)$ balls of radius $A_j$ for each $j$, and of $RZ'$ by $O(n)$ balls of radius $b_0$. Write
$$
       H_{V,q}(l)=\Pr_{z\in Z'}\{\exists v\in V:
                      \operatorname{dist}(l v z,Y')\le q\},
            \qquad F(l)=H_{\{1\},q_0}(l).
$$
Choose $T_0\subset R$ of size $\gg n$, $D_0=T_0^{-1}T_0$, by the first sample in [successive shifts §2](successive-shifts.md), using lengths $h_j+2$ simultaneously. Thus in $D_0^{h_j+2}$ any set of elements of norms at most $1/4$ at mutual distances greater than $2w_j$ has size at most $8/\gamma$. This uses the high-degree symbols and labels of the original chart. It is independent of $L,Z',Y'$.

Suppose $V\subset D_0^{h_{j-1}}$ contains $1$, has at most $2^{j-1}$ elements and has diameter at most $d_{j-1}$. Fix any accuracy $\zeta>0$. There is $T\subset T_0$ of size $\gg_{\zeta,m}n$, allowing dependence also on the original density, probe sizes and covers, such that for every $g\in (T^{-1}T)^{p_j}$,
$$
 \begin{split}
   \mathbb E_l (H_{V,q_{j-1}}(l)-H_{V,q_j}(lg))_+&\le\zeta,\\
   \mathbb E_l (F(l)-H_{\{1\},q_j}(lg))_+&\le\zeta .              \tag{7}
 \end{split}
$$
For clarity, first classify the $u_t=t_0^{-1}t$, $t\in T_0$, by one net index for each $u_t v u_t^{-1}$, $v\in V$, fixing $t_0\in T_0$. These conjugates have length at most $h_{j-1}+2\le h_j+2$ in $D_0$. Their norms are at most $d_{j-1}<1/4$. The packing just proved gives a bounded net of radius $2w_j$. On a largest class $T_1$ this gives
$$
                  \operatorname{dist}(v d,d v)\le4w_j
                \quad (d\in T_1^{-1}T_1,\ v\in V).
$$

Next do the second sampling of [successive shifts §3](successive-shifts.md) on $Z'$ for **two** union tests, each fixed before that sample. The first uses $V$ starting at $q_{j-1}$ and the second $\{1\}$ starting at $q_0$. For each use $p_j$ steps and a radius increment $4A_j+2b_0+4w_j$ per step. On the net of $LB^{2p_j}$ sum the squared empirical errors for the two thresholds per step for both tests. The expected sum for a sample of size $\ell$ is $O(p_j n/\ell)$. Markov and separation give mean absolute error at most $\zeta/(2p_j)$ at every threshold on the selected centres for $l u$, $u\in B^{2p_j}$, for at least half the samples when $\ell$ is large enough. A common record in the cover of $RZ'$ then gives the same $T\subset T_1$ for both comparisons. At each difference $d=t^{-1}t'$ the tested products $l u v z_i(t)$ and $l u d v z_i(t')$ differ by at most $2b_0+4w_j$, also for $v=1$. The two passages through the net cost $4A_j$. Telescoping the positive deficits gives (7) by the bound on $\Delta_j$. No common sample over all adaptive choices of $V$ is being claimed.

## 5. The induction, including a fresh start

Start at $V_0=\{1\}$. With $V=V_{j-1}$ apply §4, then §2 with the resulting $T$ at (6).

* If a $g$ of the first type exists, put $V_j=V\cup gV$. The diameter is at most $d_{j-1}+t+a=2d_{j-1}+4q_j=d_j$. Any point of one branch is at distance greater than $t-d_{j-1}=2q_j$ from any point of the other. The two branches give disjoint successes at radius $q_j$ because the target labels of two successes would have distance at most $d_j+2q_j<1$, hence would coincide. No internal separation at this new radius is needed. By the first line of (7) and monotonicity on the original branch,
$$
           \mathbb E_l (2H_{V,q_{j-1}}(l)-H_{V_j,q_j}(l))_+
                            \le\zeta .
$$
* Otherwise take the **whole fresh list** from the second alternative of §2. It contains $1$ and has diameter at most $2t=d_j$. Its $2^j$ successes are disjoint at radius $q_j$ by the same label argument and the strict pair distances. For this branch the second line of (7) gives directly
$$
             \mathbb E_l(2^j F(l)-H_{V_j,q_j}(l))_+
                           \le 2^j\zeta .
$$
There is no need to compare a fresh list with the old one.

In either case $V_j$ contains $1$, has at most $2^j$ elements and lies in $D_0^{h_j}$ since $h_j=h_{j-1}+p_j$. Induction now gives
$$
       \mathbb E_l(2^m F(l)-H_{V_m,q_m}(l))_+\le (2^{m+1}-1)\zeta .
$$
For example the bound $2^{j+1}-1$ for the deficit coefficient dominates $2^j$ and twice the previous bound plus one. Every final hit is an unshifted hit within $d_m+q_m\le R_*$. Letting the order tend to infinity and then $\zeta$ decrease proves
$$
         \mathbb E_l\big(2^m F(l)-H_{\{1\},R_*}(l)\big)_+=o(1).
                                                                    \tag{8}
$$

To obtain (1) use the box argument of [chart expansion §3](chart-expansion.md) once. A positive excess restricts to rows with positive linear excess, and $R$ is extracted using their fine actual hits. Take $L=R$, $Y'$ the corresponding normalized target list of the box and $Z'$ the symbols in the box incident to at least $\kappa|R|$ of these rows, for sufficiently small fixed $\kappa>0$. The lost fine count is at most $\kappa|R|n$. The covers of $B^{2p_j+1}$ and the bounded list of representative symbols sharing labels on $R$ give the covers in §4. Now (8) at $q_0=\epsilon$ contradicts the retained excess. Only this last use requires the fine test to dominate real cells of the box.

## 6. Other consequences and limitations

The free-group budget in [chart expansion §4](chart-expansion.md) can be taken to be
$$
                        b_4=2^{70+m},\qquad
                      m=\min\{j:2^j>2/\delta\}.
$$
At quadratic count and relative density at least $\delta$ on a positive-area rectangle $U\times V$, there are at least $\delta |U||V|/(2b_4)$ cell-disjoint witnesses of a same-part generator collision of area at most $b_4$. Indeed each time the remaining density is at least $\delta/2$, the separated free-group chart at this budget would contradict (1). In particular $b_4\le 2^{72}/\delta$, and the guaranteed number of disjoint witnesses is at least $2^{-73}\delta^2|U||V|$. This counts sets of relators and does not specify their shapes. The row-quotient energy expansion of chart expansion §5 holds at both $\epsilon$ and $4\epsilon$ with factor $2^m$ and upper radius $R_*$, by (8).

The constants have not been optimized. The previous criteria may be stronger at particular densities. A linear dependence in (2) is a sufficient condition. No sharpness is established. In particular these bounds still allow the much smaller densities at fixed precision from the general Gowers–Long inverse theorem. Neither unrestricted BES(7,4) nor a strict half-density gap follows here.

## 7. Verification scope

[DATA] [Checks](code/check_codex_linear_tolerance.py) cover 2,000 radius steps, 8,930 density comparisons, and all eight orders of translating or restarting in the last three steps of a five-step calculation. The shifts in that test lie in a product of the symmetric group on three letters, a binary vector space and the integers. There were 28 translations, 12 fresh lists and 67 noncommuting slots. The test retains the actual empirical deficits. The first test sample had no initial hits, so a matching input was inserted to test the error terms nonvacuously. Each of the 12 fresh lists now has positive deficit on at least one of its translates. The existence of the lists under the stated asymptotic hypotheses requires the mathematical arguments in §§2–4.

[Dependencies] For the direct proof use polynomial tolerance §2 for the covers, ball stabilizers from (2) through §2 for the finite kernel, local discretization §§4–8 and polynomial tolerance §5 for the structural implication, successive shifts §§2–3 for the empirical argument, and chart expansion §3 for the box restriction. Neither the iterative intermediate bound nor a quantitative inverse theorem is an input to (1).
