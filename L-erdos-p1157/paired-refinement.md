# An explicit two-shadow bound at half density

[PROOF, provisional hand proof for independent audit] This is a finite refinement of the qualitative [half cap §§1,7](half-cap.md). The point of using the two shadows simultaneously is to pay for short matchings. The proof samples only pivot labels and uses no regularity or removal input. See half cap for prior work on the qualitative threshold. No priority claim is intended.

**Update.** [Paired budget](paired-budget.md) reduces the height to order $\log(1/\epsilon)$ for the density and squared prediction estimates, using the same two counts. The explicit estimate here for positive cut discrepancies at linear precision has a different trade with the density deficit.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin table with parts of size $n$. Write $F,G$ for the indicators on $XY,XZ$ and $d=|E|/n^2$. At each $s\in Z$ there is a partial matching $P_s:X\to Y$. Put
$$
 Q_Z=\sum_s\sum_{x,u\in\operatorname{dom} P_s}F(x,P_s u)F(u,P_s x),
$$
**including the repeated cell**. Use $Q_Y$ with the other shadow, and put $q=(Q_Y+Q_Z)/n^3$. Thus $q\le 2/n+24N/n^3$ for $N$ unordered four-sets on at most seven vertices. Two distinct cells on a matching with both crosses give two more distinct cells and there are at most twelve ordered choices for the first two cells in a four-set per orientation.

For $0<\delta\le1/2$ use natural logarithms and put
$$
 \begin{split}
 C&=1+4\log(1+1/(2\delta)),\\
 t&=1+\lceil 2^{18} C\log(C/\delta)\rceil,\qquad
 m_0=2,\qquad m_{i+1}=m_i\,3^{2\lceil512m_i/\delta\rceil},\\
 \epsilon(\delta)&=\delta^2/(32768m_{t-1}).
 \end{split}                                                     \tag{1}
$$
If $d\ge1/2-\delta$ and $q\le\epsilon(\delta)$, then for **every** $A\subseteq X$
$$
 \begin{split}
 &\sum_{R\in\{A,X\setminus A\}}\frac{|R|}n\left(
     \mathbb E_y(\mathbb E_{x\in R}F(x,y)-1/2)_+
     +\mathbb E_z(\mathbb E_{x\in R}G(x,z)-1/2)_+
                                      \right)<\delta .            \tag{2}
 \end{split}
$$
Ignore empty parts. In particular $d<1/2+\delta/2$, and on each incident shadow the positive rectangle discrepancy from $1/2$ is below $\delta n^2$. The negative discrepancy is at most $2\delta n^2$ by applying (2) to the complement of the rectangle, split by its two row parts. The third orientation is unnecessary. The same test with any prescribed initial partition uses its number of parts as $m_0$.

The height of the exponential recursion is $O(\log^2(1/\delta))$. For example, along sequences with $q\to0$, the positive part of $d-1/2$ is at most $\exp(-c\sqrt{\log^*(1/q)})$ eventually for an absolute $c>0$. Indeed $m_{i+1}/\delta^2\le 2^{(m_i/\delta^2)^{10}}$ and hence $\log^*(1/\epsilon(\delta))=O(\log^2(1/\delta))$ with iterated base-two logarithms. Apply the contrapositive at $\delta=d-1/2>0$. The explicit recursion is very large. It gives no strict gap below one half.

## 2. An estimate on one row class

Work first on a nonempty $R\subset X$ of size $r$. Write
$$
 u_y=\mathbb E_{x\in R} F(x,y)-1/2,\qquad
 v_s=\mathbb E_{x\in R} G(x,s)-1/2.
$$
At $s$ write $A_s=R\cap\operatorname{dom}P_s$, $C_s=P_s A_s$, $\lambda_s=|A_s|/r=1/2+v_s$. For uniform $y\in C_s$ let
$$
 a_s=\mathbb E(u_y)_+,\qquad b_s=\mathbb E(-u_y)_+,\qquad p_s=\Pr(u_y>0).
$$
All three are zero on an empty set. Define a symmetric test $W_s(y,y')$ on $C_s^2$. Include both-positive pairs, exclude both-nonpositive pairs, and include mixed pairs exactly if $(1-p_s)a_s\ge p_s b_s$. With independent draws including repetitions,
$$
 \mathbb E W_s(u_y+u_{y'})=
 2p_s a_s+2((1-p_s)a_s-p_s b_s)_+
 \ \ge\ 2a_s^2/(a_s+b_s).                                        \tag{3}
$$
Here and below $0/0=0$ in nonnegative bounds. Indeed the maximum of the two affine expressions in $p_s$ is minimized at $p_s=a_s/(a_s+b_s)$.

Define
$$
 J_F(R)=\frac{1}{nr^2}\sum_s\sum_{y,y'\in C_s}
                           W_s(y,y')(u_y+u_{y'}).
$$
It is in $[0,1]$. Define $J_G(R)$ by interchanging $Y,Z$. For a row partition $\mathcal P$ average using weights $r/n$, and put
$$
 M=\mathbb E_R(\mathbb E_y(u_y)_++\mathbb E_s(v_s)_+),\quad
 B=\mathbb E_R(\mathbb E_y(-u_y)_++\mathbb E_s(-v_s)_+).
$$
We have $B=M+1-2d$. If $M\ge\delta$ and $d\ge1/2-\delta$, then
$$
                    J:=\mathbb E_R(J_F(R)+J_G(R))\ge M/16 .       \tag{4}
$$
To see this use both orientations in a single Cauchy inequality. In the first,
$$
 \mathbb E_s\lambda_s a_s
        =\mathbb E_y(1/2+u_y)(u_y)_+\ge\tfrac12\mathbb E_y(u_y)_+.
$$
The sum of these means averaged over $R$ in the two directions is at least $M/2$. For the denominator of (3) use
$$
 \begin{split}
 \mathbb E_s(a_s+b_s)
 &\le 2\mathbb E_s\lambda_s(a_s+b_s)+\mathbb E_s(-v_s)_+\\
 &\le 2\mathbb E_y(u_y)_++\mathbb E_y(-u_y)_+ +\mathbb E_s(-v_s)_+ .
 \end{split}
$$
The first line uses $a_s+b_s\le1/2$, the second counts each $y$ with weight $1/2+u_y$. The total denominator is at most $2M+2B\le8M$. Now use (3) with the factor $\lambda_s^2$ to obtain $2(M/2)^2/(8M)$. The payment by the adjacent shadow in this step is important.

## 3. A split by sampled labels

Let $\mathcal P$ have at most $m$ parts, set $k=\lceil512m/\delta\rceil$, and call a part large if $r/n\ge\delta/(256m)$. Only those parts will be refined. In each large part draw $k$ independent uniform labels $s\in Z$ with replacement. Each splits the rows into three classes by absence from $A_s$, presence with $u_{P_s x}>0$, and other presence. Do the same at the other orientation and take the common refinement $\mathcal P'$. Thus it has at most $m3^{2k}$ parts. Let $u'_y(x),v'_s(x)$ be the two new signed averages on the subpart of $x$.

For each $y$ pad $\{s:y\in C_s\}$ arbitrarily to exactly $r$ labels. This is possible by Latin uniqueness. Use the first draw in that padded set. Each of its $r$ labels has probability $\rho_R/r$, where $\rho_R=1-(1-r/n)^k$. On a dummy hit or no hit put $D(x,y)=0$. On a real hit $s$ put
$$
                 D(x,y)=1_{A_s}(x) W_s(P_s x,y).
$$
At fixed $y$ and draws this test is constant on every new subpart. In particular we may replace $u'_y(x)$ by $F(x,y)-1/2$ in its pairing. This holds even with the splits in the second orientation.

Let $Q_Z(R)$ count the terms of $Q_Z$ with both matched rows in $R$. Averaging over the draws, then using symmetry in the two cells, gives
$$
 \begin{split}
 \mathbb E_{\rm draws}\mathbb E_{x\in R,y}|u_y-u'_y(x)|
 &\ge\mathbb E_{\rm draws}\mathbb E_{x\in R,y}D(x,y)(u_y-u'_y(x))\\
 &=\frac{\rho_R}{2nr^2}
   \sum_s\sum_{x,x'\in A_s}W_s(P_s x,P_s x')
      \big(u_{P_s x}+u_{P_s x'}+1-F(x,P_s x')-F(x',P_s x)\big)\\
 &\ge \frac{\rho_R}{2}\left(J_F(R)-\frac{Q_Z(R)}{nr^2}\right).     \tag{5}
 \end{split}
$$
For the last line use $1-i-j\ge-ij$ for two bits. No independence of the first hits at two columns is required. Padding before taking the first hit gives the same coefficient for both orders.

Let $L$ be the sum of the mean absolute changes on the two full shadows. By (4) the large parts contribute at least $M/16-\delta/128$ to $J$. They satisfy $\rho_R\ge1-e^{-2}\ge 3/4$. The weighted total of the two error terms inside parentheses in (5) is at most $256m q/\delta$ by disjointness. Thus if $q\le\delta^2/(32768m)$, some refinement has
$$
            L\ge \tfrac38(M/16-\delta/128)-\delta/256\ge M/64 .   \tag{6}
$$
We use that the maximum of the finite random variable is at least its mean.

## 4. Paying for the splits

On $[-1/2,1/2]$ use the even convex function
$$
      \phi(t)=(|t|+\delta)\log(1+|t|/\delta)-|t|.
$$
Its second derivative is $1/(|t|+\delta)$, also at zero. Define
$$
      \mathcal E(\mathcal P)
         =M+\mathbb E_R\left(\mathbb E_y\phi(u_y)+\mathbb E_s\phi(v_s)\right).
$$
Since $B\le3M$ we have $M\le\mathcal E\le C M$. Under refinement $M$ does not decrease. In the $\phi$ terms the linear term in Taylor's formula averages to zero on every old part at each column. The remainder from $u$ to $u'$ is at least $(u'-u)^2/(2(\delta+|u|+|u'|))$. Use the same estimate in the second shadow. Cauchy over both gives
$$
 \mathcal E(\mathcal P')-\mathcal E(\mathcal P)
   \ge \frac{L^2}{2(2\delta+2(M+B)+L)}
   \ge \frac{(M/64)^2}{2(10M+M/64)}
   \ge 2^{-17}M.                                                 \tag{7}
$$
This avoids a bound proportional only to $M^2$. If (2) fails, start with the given partition and iterate (6) for $t$ steps. The initial energy is at least $\delta$ and each step multiplies it by at least $1+2^{-17}/C$. The final energy exceeds $C$ by $\log(1+x)\ge x/2$ for $0\le x\le1$. This contradicts $M\le1$ and proves (2).

## 5. A useful field of application and the error without a lower density

At fixed $\delta$, (1) requires only two small ordered crossing counts. With three small counts it applies at all three vertices, simultaneously for arbitrary initial bounded partitions. For instance if $d\ge 1/2-\delta$ and every two-count sum divided by $n^3$ is at most $\epsilon(\delta)$, the degree deviations from $n/2$ sum to at most $3\delta n^2$ on each part. In a fixed orientation let $T$ count all ordered matching pairs, $A$ the sum of one cross indicator and $B_0$ the both-absent count. Then
$$
 |2A-T|\le 4\delta n^3,\qquad
                  B_0=T-2A+Q\le4\delta n^3+Q .
$$
Indeed $A$ sums the shadow over one rectangle at each pivot. The number of ordered pairs at which the two cross signs do not sum to zero is at most $4\delta n^3+2Q$, including repetitions. This estimate uses no spectral hypothesis on any shadow.

At general density the proof through (5) remains valid, with (4) replaced by
$$
                  J\ge M^2/[4(M+B)]                             \tag{8}
$$
when $M+B>0$. Sections 2–3 also apply after restricting to an initial subtable, using its own shadows and pivot sets. Dropping the lower density hypothesis in (4) while retaining its linear conclusion would need another estimate. [One shadow splits](one-shadow-splits.md) treats the one-shadow problem separately.

## 6. Unequal sides and a row model at a prescribed rate

The earlier [sampled angles §§1–3,6](sampled-angles.md) already used the first-hit method and obtained height $O(1/\delta)$ with a single orientation. In particular [one shadow splits](one-shadow-splits.md) is an alternative at that height. The point here is the **smaller height using both orientations**, and we need the next variant for a nearly extremal linear system.

Let $a=|X|,b=|Y|,c=|Z|$ lie in $[n/5,n]$, and put $v=n/(1+N/n^2)$ where $N$ can be an upper bound on the number of four-sets in the table. Suppose
$$
 v\to\infty,\qquad \epsilon\downarrow0,\qquad
 \log^2(1/\epsilon)=o(\log^*v),\qquad
 |E|/(ab),\ |E|/(ac)\ge1/2-O(\epsilon).                          \tag{9}
$$
In the last display the lower bound is required on both densities. Then for **any** partition of $X$ into at most $\exp(O(\epsilon^{-C_1}))$ sets, $C_1$ fixed,
$$
      \mathbb E_R\left(\mathbb E_y (u_y)_+
                  +\mathbb E_s(v_s)_+\right)=o(\epsilon).        \tag{10}
$$
All expectations use the sizes of the indicated parts and $\Pr(R)=r/a$. In particular both positive cut excesses are $o(\epsilon n^2)$.

Here are the changes in the proof. If (10) fails, start on a subsequence with $M\ge c_0\epsilon$ for a fixed $c_0>0$. At every later partition $B\le M+O(\epsilon)=O(M)$. For the first shadow use denominator $cr^2$ in $J_F(R)$. The first-moment equalities in §2 acquire the factor $b/c$ when changing from uniform labels to uniform columns. Thus the summed numerator before Cauchy is at least $M/10$, and the summed denominator is $O(M)$. The second orientation uses $c/b$. Hence $J\ge c_2 M$ for a fixed $c_2>0$.

For (5) if $r>c$ use $\max(r,c)$ labels, padding the label part with empty matchings. Otherwise use all $c$ labels as before. In either case pad the hit set at each column to size $r$. The right side in (5) becomes
$$
            \frac{\rho_R c}{2b}
                  \left(J_F(R)-Q_Z(R)/(cr^2)\right),
 \quad \rho_R=1-(1-r/\max(r,c))^k .
$$
For an upper bound $m$ on the number of parts, drop parts of size below $c_3\epsilon a/m$ with $c_3$ sufficiently small in terms of $c_0,c_2$. With $k=\lceil 5m/(c_3\epsilon)\rceil$ the hit probabilities on the other parts are bounded below by $1-e^{-1}$. The error from the crossing counts is $O(m/(\epsilon v))$ since $Q_Y+Q_Z=O(n^2+N)$. Provided this is $o(\epsilon)$, the mean change $L$ is at least a constant times $M$ for some refinement. Use the potential of §4 with $\epsilon$ in place of $\delta$. Its value is $O(M\log(1/\epsilon))$, and the gain is $\Omega(M)$, as follows from the first inequality of (7). Thus $O(\log^2(1/\epsilon))$ steps suffice.

For clarity, the recursive upper bounds $m\mapsto m3^{2k}$ used through all these steps satisfy $\log^*(m/\epsilon^2)=o(\log^*v)$. This follows by bounding the change of $m/\epsilon^2$ by $x\mapsto 2^{x^{10}}$ at $x=m/\epsilon^2$ for sufficiently small $\epsilon$, which adds at most a constant to the iterated logarithm. The initial bound also has negligible iterated logarithm by (9). Hence $m/(\epsilon^2v)\to0$ uniformly through the steps, justifying the required error and proving (10).

For either shadow $F$ we can therefore use a one-sided model $P$ with
$$
          0\le P\le1/2,\qquad \|F-P\|_\square=o(\epsilon n^2).
                                                                    \tag{11}
$$
The norm here is the maximum absolute rectangle sum. Split row groups by the row side of a rectangle witnessing error above $\epsilon^2 ab$ from the current row averages at individual columns. The normalized squared norm of the averages increases by at least $\epsilon^4$ by orthogonal projection. After at most $\lceil\epsilon^{-4}\rceil$ splits truncate the row averages at $1/2$. By (10) the normalized $L^1$ cost is $o(\epsilon)$. Equation (11) controls tests against arbitrary subsets, including a different subset for every fixed third vertex, by applying the cut norm before summing that vertex. There need not be a pointwise upper bound on the original entries.
