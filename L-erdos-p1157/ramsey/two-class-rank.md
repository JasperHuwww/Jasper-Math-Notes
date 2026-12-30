# The prediction scale cannot be too small

**Update.** [Active six-cycles](active-six-cycles.md) supersedes the rectangular application. The premise of §1 is impossible by the pre-existing weighted glue estimate. See §7.

[JOINT PROOF, provisional hand proof] We continue [two-class loss](two-class-loss.md). The last step is the actual double-positive count of [two representation tests §3](../two-representation-tests.md). In the middle step a tensor of **columns**, restricted to the actual incidence graph, forces many large correlations. Individual exceptional pairs of columns cannot be discarded on that scale. The two cuts used on them below are uniform in the pair.

## 1. Statement

Use the half regime, $N=o(n^3)$ as before, and set $R_0=1+N/n^2$, $v_*=n/R_0$. Let $B,L$ partition the labels with $\beta=|B|/n\ge1/2$, $\lambda=|L|/n\ge1/4$. Use the skew clipped bias $d$, the matrix $R_{bs}$ of its signs on $B\times L$, and $\delta=\mathbb E_{B,L}(1-d_{bs}^2)$ as in two-class loss. Assume
$$
                          \limsup\delta\le 2^{-102}.
$$
If $r$ is the **first** rank with $p_{h_L}(r)\ge1/2$, then for all sufficiently large orders
$$
                             \boxed{r\ge2^{-26}v_* .}              \tag{1}
$$
This holds for $f_L$ as well. There is no assumption on $K_+$ or $K_-$. The assertion is a quantitative implication. With no numerical error requirement the qualitative exclusion of vanishing $\delta$ on large rectangles already follows from [moving glue](moving-glue.md).

## 2. A small head of the prediction matrix

The median $r$ tends to infinity by the cuts. Take
$$
       k=\lfloor(r-1)/2^{44}\rfloor,\qquad
                  l=\lfloor k/2^{18}\rfloor.
$$
Apply two-class loss (1) from $f_B$ at $k$ to $h_L$ at $r-1$. The tail of $h_L$ exceeds $1/2$. Apply (4) there with first sign $-R^\top$ at $l$, then $f_B$ at $k$. Thus
$$
 \begin{split}
      p_{f_B}(k)&\le32\delta+64\cdot2^{-11}+o(1),\\
      p_R(l)&\le p_{f_B}(k)+4\delta+8\cdot 2^{-9}+o(1)<1/16 .
 \end{split}                                                       \tag{2}
$$
Write $V=R-R_l$. Its columns have probability norm at most one, and its probability operator norm squared is at most $1/(l+1)\le 2^{62}/r$ for large orders. This is a fixed-ratio choice. One cannot charge the full operator norm of $R$ as if it were the reciprocal square root of its median.

## 3. Large correlations at a controlled frequency

In the edge measure $2/(n|B|)$ on the cells with label $b\in B$, put
$$
 u_s(i)=f(i,s),\quad v_s(t)=h(s,t),\quad c_s(b)=R_{bs},\qquad
       e_s=\int 1_{\{u_s(i)v_s(t)c_s(b)=-1\}}.
$$
The mass of this measure is $1+o(1)$. By two-class loss (3), $\mathbb E_{s\in L}e_s\le\delta/2+o(1)$. Retain the good labels $s\in L$ with $e_s\le\epsilon=2^{-92}$ and with both shadow degrees at least $.49n$. The omitted fraction within $L$ is less than $2^{-9}$ for large orders.

Use the product probability space $X\times B$ for rows and $L$ for columns. Write
$$
     W(i,b;s)=F(i,b)v_s(P_b i),\qquad
     \Phi(i,b;s)=1_{\{s\ {\rm good}\}}u_s(i)V(b,s)
$$
with undefined values of $W$ zero. The first $r$ left singular vectors of $h_L$ generate, upon pullback to occupied positions, a row subspace of dimension at most $r$. Write $\Pi$ for the orthogonal projection onto that subspace. We have
$$
              \|\Pi W\|_2\ge 1/2-o(1),\qquad
                \|W-F\Phi\|_2\le\sqrt{\delta}+2^{-9/2}+1/4+o(1).
$$
Indeed the pulled residual column product mean with the pulled head is $o(1)$, and the squared mean of the pulled head is $p_{h_L}(r)/2+o(1)$. For these statements average at fixed $t$ using $|\{b\in B:H(b,t)=1\}|/|B|=1/2+o_{L^1(t)}(1)$ and the row norm bounds of one for both head and tail. The second inequality charges the signed prediction error on the actual cells first, then the discarded columns and (2) in unrestricted product measure.

Consequently $\|\Pi(F\Phi)\|_2\ge1/8$ for large orders. Multiplying rows by $F$ cannot increase any singular value. The leading squared mass through rank $r$ of the **unrestricted** tensor $\Phi$ is therefore at least $1/64$. Its fourth singular sum is at least $2^{-12}/r$ by Cauchy. Define $a_{ss'}=\langle u_s,u_{s'}\rangle$ in the full row probability norm. Factoring its column Gram entries,
$$
     \mathbb E_{s,s'\in L}1_{\{s,s'\ {\rm good}\}}a_{ss'}^2
               \langle V(:,s),V(:,s')\rangle^2\ \ge\ 2^{-12}/r.    \tag{3}
$$
But the fourth singular sum of $V$ is at most $2^{62}/r$ by its operator bound and total energy. Hence the contribution to (3) from $|a_{ss'}|<\kappa=2^{-40}$ is at most $2^{-18}/r$. The integrand is at most one, so
$$
       \Pr_{L^2}(s,s'\ {\rm good},\ |a_{ss'}|\ge\kappa)
                          \ \ge\ 2^{-13}/r .                      \tag{4}
$$
Here no cut error is subtracted at scale $1/r$.

## 4. A single pair of good labels

For such a pair abbreviate $a=a_{ss'}$, $b=\langle v_s,v_{s'}\rangle$, $c=\langle c_s,c_{s'}\rangle$. Let $U,V',C$ denote the three pointwise products with these means. Under the edge measure of §3, $UV'C=1$ outside mass at most $2\epsilon$. The two marginal cuts on $X\times B$ and $Z\times B$ give
$$
                  |a-bc|\le5\epsilon,\qquad |b-ac|\le5\epsilon   \tag{5}
$$
for large orders. Indeed the left means use the degree estimates on $X,Z$ for the restricted matchings and the right means are products up to $o(1)$ by a cut against two bounded vectors. The errors are uniform even if the pair is chosen after all labels are known. There is no comparable product replacement on $X\times Z$ for the $B$ cells.

From (5) we have $1-|c|\le10\epsilon/\kappa$ and $|b|\ge\kappa/2$. Flip signs of $U,C$ to put $a,c$ positive and change the sign of $V'$ by the product of those flips. Its mean $b$ is then positive as well. Write $d_1=(1-a)/2,d_2=(1-b)/2$ for the two negative fractions in the product spaces. In the edge measure the probability mass of different signs of $U,V'$ is at most $2\epsilon+5\epsilon/\kappa+o(1)$ by the negative fraction of $C$. Thus the mass where both signs are negative is at least
$$
                  d_1-2\epsilon-5\epsilon/\kappa-o(1).
$$
It is at most $d_1d_2/\beta+o(1)\le2d_1d_2+o(1)$, using containment of the marked positions in the full shadow $G$ and its uniform cut. This is the use of $\beta\ge1/2$. The same lower bound with $d_2$ in place of $d_1$ holds. Hence
$$
       d_1 b,\ d_2 a\le 10\epsilon/\kappa,\qquad
       \max(d_1,d_2)\le20\epsilon/\kappa^2<1/100.                \tag{6}
$$
Both column pairs are close up to signs, which may be different in the two parts. At no point do we assume a lower bound on the number of common positions for a chosen exceptional pair.

## 5. Removing the projective signs and charging the four-sets

Use the graph of (4) including loops on good labels. Choose a remaining vertex of maximum degree $D$ counting the loop once. Remove its neighbourhood of size $D$. This deletes at most $2D^2$ ordered pairs of the graph. Partition the removed vertices into four bins according to the two signs of their comparisons to the chosen vertex in (6). At least $D^2/4$ ordered pairs in the same bin have normalized Hamming distances at most $1/50$ simultaneously on $F$ and $H$. Iterate to exhaustion. By (4) this gives at least $2^{-16}|L|^2/r\ge2^{-20}n^2/r$ different ordered pairs, allowing equality of the two labels.

Each such pair has at least $.47n$ common symbols by the degrees and the $H$ distance. On these symbols, failure of either $F$ cross costs at most $n/50$ by injectivity at each label and the $F$ distance. Thus each retained pair contributes at least $1/4$ to the double-positive fraction of [two representation tests §3](../two-representation-tests.md). Summed over all pairs this fraction is at most $12nR_0$, including loops. We obtain $2^{-22}n^2/r\le12 n R_0$, which implies (1). Exchange $X,Z$ to obtain the other claim.

## 6. A second explicit score margin

Under the small-loss premise of §1, if $j=o(v_*)$ then for either whole sign $P=f,h^\top$,
$$
                           p_P(j)\le64\delta+o(1).                \tag{7}
$$
Indeed the comparison to $h_L$ at $r-1$ now has distant ranks by (1). The bound on a $B$ restriction is $32\delta+o(1)$ and the bound on an $L$ restriction is $64\delta+o(1)$, using the same-class comparison of two-class loss §3. Apply the whole head bound there.

With the notation of [two-class loss (6)](two-class-loss.md), the left side in that estimate is at least
$$
       \boxed{\quad 1/12+
       \left(\frac{\min(2^{-102},p_P(j)/64)}{1700}\right)^4-o(1).
       \quad}                                                     \tag{8}
$$
Indeed, on a subsequence giving limits, if the fourth root $w$ of the excess is less than $1/50000$ then the partition from that proof has $\delta\le17\cdot99 w$. Choose the larger side for $B$, transposing the skew comparison if needed. If the loss exceeds $2^{-102}$ this already suffices. Otherwise apply (7). For larger $w$ the estimate is immediate. The same baseline correction as in two-class loss applies to the actual score. This very small effective bound can apply when both signs have a common scale far below $v_*$. It does not cover every single-scale case.


## 7. Scope correction and checks

[DATA] [Tensor and column tests](check_sampled_predictions.py) covered 114 boards, 964 pair comparisons and 964 double-positive lower bounds. The projected tensor pairing was positive in 78 cases. These are finite calculations with errors retained. The small-loss premise of §1 is ruled out independently by [weighted glue §2](weighted-glue.md) in the transposed host, see [active six-cycles §1](active-six-cycles.md). Consequently (1) is a vacuous conditional statement at this threshold. The tensor and column estimates remain valid intermediate inequalities. The unconditional estimate in active six-cycles is much stronger than (8) throughout its stated range.

