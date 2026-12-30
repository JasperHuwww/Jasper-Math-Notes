# Local projection weights and a necessary reversal of the label bias

[PROOF, provisional hand proof] We refine [pair charts §3](pair-charts.md) for a selected label square $S^2$ whose row-symbol projection need not be cut-uniform. The high bias in this note has the **opposite sign** from the observed orientation at a common symbol. The bias is always computed on the full host matching.

## 1. Sampling law

Use the notation of pair charts. Suppose $0<\epsilon\le1/16$, $R=O(v_*^{\gamma(\epsilon)})$, $K(S)=o(1)$ and $|S|/n=\rho\to\rho_\infty>0$. Put $B=G_S$. For a row class $C\subseteq X$ of a partition $\mathcal P$, write
$$
          m_C=|C|/n,\qquad p_C(u)=\mathbb E_{x\in C} B(x,u).
$$
Use uniform probability **within** the class here. Sample a real $you$ of label $o\in S$ uniformly, let $C$ be the class of $y$, and take a uniform real $xju$ with $x\in C$ and $j\in S$. The second sample always exists, with repetition allowed. Denote the law by $\mathcal L_{\mathcal P}$. Reversing the samples preserves this law, including when $p_C$ is small.

Use a sequence of nested bounded-complexity row partitions $\mathcal P_b$ with the following approximation property after extraction. Take $0\le B^{\rm c}\le1$ with $\|B-B^{\rm c}\|_\square=o(1)$, approximable to every fixed $L^1$ tolerance by rectangular steps of bounded complexity. Require
$$
       \lim_{b\to\infty}\limsup_n
           \| B^{\rm c}(x,u)-p_{\mathcal P_b(x)}(u)\|_1=0 .        \tag{1}
$$
This is available by [two-path count §2](two-path-count.md): refine by the row parts of successive step approximations, and note that the row-class average of $B-B^{\rm c}$ is small in $L^1$ at every fixed depth by cut. The displayed condition also permits any given row partitions at which it holds. A single partition suffices if the inner limsup is zero.

Then with $s_\epsilon=\sqrt{2\epsilon/(2-\epsilon)}$ we have
$$
 \begin{split}
 \limsup_b\limsup_n\Pr_{\mathcal L_{\mathcal P_b}}
                  [F(x,o)=0,\ d_{jo}\le1-\epsilon]&\le 2s_\epsilon,\\
 \limsup_b\limsup_n\mathbb E_{\mathcal L_{\mathcal P_b}}
                    |f(x,o)+d_{jo}|&\le \epsilon+8s_\epsilon .     \tag{2}
 \end{split}
$$
For comparison, sampling both cells at the same symbol without the class condition gives nonnegative mean $f(x,o)d_{jo}$ up to $o(1)$, by (2) of pair charts and degree concentration at the symbols. Both versions of (2) here hold with the parts $X,Z$ interchanged.

## 2. Bounded weights first

Use the iterated convention $n\to\infty$ then $b\to\infty$, first fixing $\delta>0$. Ignore classes of vanishing limiting size at a fixed depth, with the usual subsequence convention. Write
$$
       w_C(u)=1_{\{p_C(u)\ge\delta\}}/p_C(u)
$$
with zero on the omitted part. Averages below use $C$ with probability $m_C$, independent uniform $x,y$ in $C$ and uniform other variables in their full parts. The weight of the two-cell slot $xju,you$ is $w_C(u)$. Its mass before an orientation restriction is
$$
   \sum_C m_C\mathbb E_u p_C(u)^2 w_C(u)
                      = |E_S|/n^2+O(\delta),                      \tag{3}
$$
where $E_S$ is the set of actual cells with label in $S$. Without the cutoff this measure is precisely $\mathcal L_{\mathcal P}$ times $|E_S|/n^2=\rho/2+o(1)$. Write $a$ for its truncated mass satisfying $F(x,o)=0$ and $L(j,o)=1$.

At fixed $C,x,y,r$ use exactly the matching list of pair charts §3 with these slot weights. Requiring $rov$ and $H(j,v)$ changes the mean from $a$ to $a/4+o(1)$. Indeed at fixed depth the nonnegligible classes have fixed positive size fractions and the weights are bounded, so the exceptional $j,o$ still cost $o(1)$. Duplicate the slot with the same $x,y,r,C$ and impose $H(o,z)=0$ by cut. The lower bound (6) there now reads
$$
                              a^2/32-o(1).                        \tag{4}
$$
The joint weight is $w_C(u)w_C(z)$. Any surviving positive mass with both $L(i,o)$ and $L(o,d)$ gives positive full-denominator mass, impossible by pair charts §§3–5. It is important to keep the depth fixed for this implication.

## 3. Two projections

The $r$ factor for either charged failure is at most $1/4+o(1)$ in mean at each fixed depth as before. We show that both weighted completion factors are at most one up to vanishing mean positive excess in the iterated limit.

At fixed $y,i,o$ with $y\in C$, the completion factor for the first failure is
$$
        w_C(u)w_C(z)\mathbb E_{x\in C} B(x,u) B(x,z),
             \qquad u=P_o y,\quad z=P_i y.                        \tag{5}
$$
The error over $u,z$ can be tested with uniform measure by injectivity at $y$. In the mean over $C,u,z$, replace both $B$ factors by $p_C$ with $o(1)$ error in the inner average in $L^1$. For the cut part $B-B^{\rm c}$ hold one symbol fixed and test the other by the sign of the error, paying a factor $O(1/m_C)$ for that fixed class. The $L^1$ part costs at most twice (1) before the bounded weights. The resulting product is at most one.

At fixed $x,d,o$ with $x\in C$, the other factor is
$$
     w_C(z)\mathbb E_{y\in C} F(y,o) B(y,z)
                            B(x,P_o y) w_C(P_o y),\qquad z=P_d x.  \tag{6}
$$
Here $z$ is dominated by uniform at each $x$. Replace $B(y,z)$ by $p_C(z)$ by the same cut and $L^1$ argument, fixing $x,o$. To replace $B(x,P_o y)$ by $p_C(P_o y)$ in the remaining average, first remove $B-B^{\rm c}$ at fixed $o,C$, testing against the sign of the error in $x$ and relabelling $y$ injectively. This costs $O_\delta(m_C^{-2}\|B-B^{\rm c}\|_\square)$ in the class average. For the $L^1$ part, average $o$ **before** bounding the error by (1): at fixed $y$ the map $o\mapsto P_o y$ has atoms at most $1/n$ on the full label law. No reciprocal class size is paid on this second error. Again the result is at most one.

Consequently the limsup of the loss in (4) is at most
$$
             2\cdot\frac14\cdot
                 \frac{\rho_\infty^2\epsilon}{8(2-\epsilon)}.
$$
This uses the **unweighted** laws on $y,i,o$ and $x,d,o$ after the two completion estimates. Thus $\limsup a\le\rho_\infty s_\epsilon$. Send $\delta$ to zero in (3) and divide by $\rho_\infty/2$. This gives the first line of (2). For the second, the angular flip and skew of $d$ hold in this law by bounded weights and positive class sizes at fixed cutoff and depth. Swap $x,y$ with $j,o$ interchanged on the positive orientation. Outside total mass at most $4s_\epsilon$ the error is at most $\epsilon$ up to vanishing mean excess. Else use two, proving (2).

## 4. A quantitative exclusion for row classes

Write $b_C(u)=m_C p_C(u)$, the fraction in full row units of all retained cells at $u$ from $C$. For every fixed $c>0$ the contrary hypotheses imply
$$
 \liminf_b\liminf_n
   \Pr_{you\ {\rm uniform\ in}\ E_S}
       [ b_{\mathcal P_b(y)}(u)< c\rho ]
       \ \ge\ 1-4s_\epsilon-\frac{\epsilon}{2c(2-\epsilon)}.         \tag{7}
$$
Indeed the unweighted mass of slots with negative $F$ orientation and $L(j,o)=0$ is at most $\rho^2\epsilon/(8(2-\epsilon))+o(1)$ in units $n^3$. On $b_C(u)\ge c\rho$ the density of the paired law with respect to the unweighted slot law is at most $(2+o(1))/(c\rho^2)$. The event on the class mass is symmetric, so the negative orientation accounts for half of it up to $o(1)$. Use (2) for the other negative slots.

For example, if one fixed partition into at most $k$ classes has $\|B-p_{\mathcal P(x)}\|_\square=o(1)$, its row average itself may be used for $B^{\rm c}$ after step quantization. The left side of (7) is then at most $2kc$ in the limit. Taking $c=1/(8k)$ and $\epsilon=1/(100k)$ contradicts (7), since $4s_\epsilon+4k\epsilon/(2-\epsilon)<3/4$. Thus (1) of pair charts holds at this $\epsilon$ independently of the density of $S$. Arbitrarily fine classes can make the left side in (7) tend to one. The sign constraint in (2) still applies at such depths.

## 5. Checks

[DATA] [Projection checks](code/check_codex_relative_pair_charts.py) used 200 partial cyclic tables and 580 classes. They compared 23,836 first and 42,979 second weighted completions to direct summation, and 11,530 swap weights, including truncations and classes with zero columns. The arithmetic comparison at the end of §4 passed for $1\le k\le1000$ in exact rational form after squaring. For all $k$ it follows by bounding each of the two terms by its value at $k=1$. The cut and iterated-limit arguments are separate.
