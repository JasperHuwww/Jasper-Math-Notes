# Two negative orders at one matching

[JOINT PROOF, provisional hand proof] The sign conclusion of [axis boundary (1)](axis-boundary.md) can be tested on two parts without comparing their centre bits. The extra cost comes from the **same matching** supplying both orders. We also give a limitation of this sign test.

**Continuation.** [Rare strips §§4–5](rare-strips.md) excludes the near-boundary lists with a vanishing signed count. The comparison of general tournaments and the cell identities (3), (5) here do not require such a list.

## 1. Statement

Use the half regime with $N=o(n^3)$, and the original uniform law on missing-tip triangles
$$
             (a,s,t),\quad(r,b,t),\quad(r,s,c).
$$
Say that a part qualifies if one of its two centre counts tends to zero. The choice of sign may differ from part to part. Take [axis boundary §1](axis-boundary.md)'s weighted list with own maximum tip weight $v_*^{o(1)}$, mean $S\to1$ and fraction $w$ of the original occurrence count. We need only consider subsequences with $w$ bounded below.

For each part $P$ use the clipped skew order bias $d^P$ of [minority refinement (4)](minority-refinement.md) after permutation of parts. Choose the tournament sign $T_P(i,j)=\operatorname{sign}d^P_{ij}$ with ties oriented arbitrarily in opposite pairs and diagonal zero. The signs on occurrences are
$$
           L_X=T_X(a,r),\qquad L_Y=T_Y(b,s),\qquad L_Z=T_Z(c,t).
$$
With uniform independent arguments on the indicated parts put
$$
      A_P=\mathbb E_{i,j}|d^P_{ij}|,\qquad
      u_P(i)=\mathbb E_j T_P(i,j),\qquad
      J_{PQ}=\mathbb E_{i,b}|u_P(i)+u_Q(b)|.
$$
Let $q_{PQ}=\Pr_{\rm orig}(L_P\ne L_Q)$. For any two different qualifying parts,
$$
 \boxed{\quad w\le\frac12-\frac{A_P+A_Q}{4}-\frac{q_{PQ}}2+o(1)
              \le\frac12-\frac{A_P+A_Q+J_{PQ}}4+o(1).\quad}      \tag{1}
$$
In the second inequality we mean that the first upper bound is at most the second up to $o(1)$. The separate one-part bound is $w\le(1-A_P)/2+o(1)$. The exact first bound already incorporates both one-part constraints. If all three parts qualify we can take the least of the three upper bounds. We do not multiply any probabilities.

In particular, if both tournaments differ from total orders on only $o(n^2)$ pairs then $J_{PQ}=2/3+o(1)$, giving $w\le 1/3-(A_P+A_Q)/4+o(1)$. Indeed for a total order the row means are the uniform midpoint grid in $[-1,1]$, changes of $o(n^2)$ entries cost $o(1)$ in mean, and the independent sum has mean absolute value $2/3$. With only one such part Jensen gives $J_{PQ}\ge 1/2-o(1)$ and the bound is $3/8-(A_P+A_Q)/4+o(1)$.

## 2. Two encodings of the mismatch

By the original order tilt $1+d^P$ we have $\mathbb E_{\rm orig} L_P=A_P+o(1)$. Each qualifying sign is negative except on negligible selected mass by axis boundary (1), including negligible tie mass. Hence twice $w$ is bounded above by twice the original probability that both signs are negative, up to $o(1)$. This latter doubled probability is the sum of the two negative probabilities minus $q_{PQ}$. This proves the first inequality.

Take $P=X,Q=Y$. At symbol $t$ write $b_i=M_t i$ for the label of the edge at $i$, and $I_t$ for its domain. For distinct $i,j\in I_t$ exactly one of $F(i,b_j),F(j,b_i)$ is positive up to $o(n^3)$ exceptions summed over $t$. If it is the first, the corresponding occurrence has $r=i,a=j,b=b_i,s=b_j$. The third cell exists by this incidence. The two remaining holes hold up to the angle errors at $i,b_j$, with unique reconstruction of the pair from each offending angle. When the second is positive the roles are reversed. The order signs disagree in **either** case exactly when
$$
                        T_X(i,j)=T_Y(b_i,b_j).
$$
Every original occurrence has one such unordered pair of cells. Thus, in the law of a uniform ordered distinct pair of cells at a common symbol, $q_{XY}$ equals this equality probability up to $o(1)$. There are $(1/4+o(1))n^3$ ordered pairs. Repetition costs $O(n^2)$ before normalization.

Condition on the first cell $(i,b_i,t)$. Write $v_X(i,t),v_Y(b_i,t)$ for the averages of the two tournament rows over the remaining cells. When no other cell is present set both to zero. The conditional equality probability is at least
$$
                     |v_X(i,t)+v_Y(b_i,t)|/2                      \tag{2}
$$
by the triangle inequality. These local means can be replaced in absolute mean by the global row means. For instance at fixed $i$ test the cut of $G(j,t)$ with $T_X(i,j)$ and the sign of the sum in $t$ to see that
$$
       n^{-1}\sum_{j\in I_t}T_X(i,j)=u_X(i)/2+o_{L^1(i,t)}(1).
$$
The $(i,t)$ law of the first cell has density bounded by a constant relative to uniform, since each pair fixes a cell and it has at most $n$ partners. The degree at $t$ is $n/2+o_{L^1}(n)$ in the same law. This justifies division after discarding atypical degrees. Use $H$ for the other side. Removing the partner-count weight from the first-cell law costs $o(1)$ in total variation by the same degree estimate. Its $(i,b)$ marginal is now the uniform occupied $F$ pair, so the mean of $|u_X(i)+u_Y(b)|$ is $J_{XY}+o(1)$ by the cut of $F$. For that last step bin the row means to any fixed accuracy first. This proves $2q_{XY}\ge J_{XY}-o(1)$ and (1). All estimates are uniform over the chosen tournaments.

For a finite deficit variant, let any occurrence weights in $[0,1]$ have fraction $w$ and put $a_P=\mathbb E_{\rm orig}w_\tau 1_{\{L_P=+1\}}$. The first inequality holds with $a_P+a_Q$ added to the right, with no score or centre assumptions. Alternatively, orient only pairs with $|d^P_{ij}|\ge d>0$ by the true sign and complete the other pairs arbitrarily. Replace $A_P$ by $\mathbb E T_P d^P$, and pay for selected positive signs with $|d^P_{ij}|<d$. The other selected positive signs are negligible under [axis stability (1)](axis-stability.md) on its stated small-weight and high-score event in each qualifying part.

## 3. What the test forgets

The mismatch can vanish identically in a relaxation. On the full Latin table $i+b+t=0$ of an odd cyclic group, put $T_P(i,j)=h(i-j)$ in each part with any odd sign on nonzero differences. On any pair matched at a third vertex the two differences are negatives. All three signs therefore coincide on every formal triangle with distinct ends, since $a-r=b-s=c-t$. All row means are zero. The model tests only the simultaneous transport of arbitrarily assigned tournaments. Its table has density one, no missing tips and no genuine nonzero skew biases of this form. It gives no example under the half-regime hypotheses. In particular (1) leaves open the case of regular sign tournaments with small order biases and good matching agreement.


## 4. Checks

[DATA] [Joint order checks](check_joint_orders.py) independently enumerate actual missing-tip occurrences and matched pairs on 684 oriented boards. The 65,988 ordered pairs give 11,490 actual occurrences in the chosen orientation, with 5,675 sign mismatches for the random tournament assignments. All 16,128 conditional comparisons (2) pass. For the relaxed cyclic example all 54,028 nondegenerate triples tested have coinciding signs. For total orders the finite value of $J$ is $2(1-1/n^2)/3$, checked for $1\le n\le100$. The test does not require the finite boards to satisfy any limiting hypotheses.


## 5. All three roots at a fixed cell

[JOINT PROOF, provisional hand proof] The following refinement retains the variation **between cells**, even for regular tournaments. Average $e=(i,b,t)$ uniformly over actual cells. Define
$$
      h_X(e)=\mathbb E_{j\in X}T_X(i,j) f(j,b)g(j,t)
$$
and permute the parts for $h_Y,h_Z$. In particular $\mathbb E_e h_X(e)=A_X+o(1)$ by the definition of $d^X$, the half density and the absolute-mean skew correction. Below $u_P$ is evaluated at the vertex of $e$ in part $P$. The root $R$ of a triangle denotes its unique edge containing the **outer** vertex of part $R$, so that any fixed occurrence has three choices of root. Write $\sigma_{RP}=1$ for $R=P$ and $-1$ otherwise.

For every fixed $R,P$ the following is an absolute-mean identity over cells:
$$
    \frac4n\sum_{\tau:\,e_R(\tau)=e} L_P(\tau)
                = h_P(e)+\sigma_{RP}u_P+o_{L^1(e)}(1),\qquad
    \frac4n\#\{\tau:e_R(\tau)=e\}=1+o_{L^1(e)}(1).                \tag{3}
$$
In particular for **any** nonempty subset $\mathcal P$ of qualifying parts we have the simultaneous capacity test
$$
 \boxed{\quad 2w\le 1-\max_{R\in\{X,Y,Z\}}
       \mathbb E_e\max_{P\in\mathcal P}(h_P(e)+\sigma_{RP}u_P)
                 +o(1).\quad}                                   \tag{4}
$$
All three possible choices of root are available even if only two parts qualify. For two parts the mismatch bound in (1) strengthens to
$$
      2q_{PQ}\ge \mathbb E_e\max\{|h_P(e)-h_Q(e)|,\ |u_P+u_Q|\}-o(1).
                                                                    \tag{5}
$$
The second argument alone has expectation $J_{PQ}+o(1)$. In particular regularity of the two tournaments in row mean cannot remove a positive mean difference of the two local mixed terms.

**Proof.** Use $P=X$. At $e=(i,b,t)$ the free opposite row $j$ has the following table of required bits, with $j=i$ excluded:
$$
\begin{array}{c|c|c|c}
 R & (F(j,b),G(j,t)) &L_X&\text{next cell}\\ \hline
 X&11& T_X(i,j)&(j,b,P_bj)\\
 Y&01&-T_X(i,j)&(j,M_t j,t)\\
 Z&10&-T_X(i,j)&(j,b,P_bj)
\end{array}
$$
In the first row both partner cells already exist. The three holes are the complementary crosses at the three common vertices. In the second row the missing cross $F(j,b)=0$ forces $F(i,M_t j)=1$ by the flip at $t$, producing the last cell. The remaining holes follow by flips at the other two common vertices. The third row is the transpose. Failures cost $o(n^3)$ over all cells and rows, since a bad angle determines its two cells and the third is recovered from the required pair if present. In the failed completion case the two known cells already give the record. Every actual occurrence with the specified root is counted once.

Expand the three bit indicators, multiplied by four, as $(1\pm f)(1\pm g)$. The sign in the third column exactly cancels the sign of the mixed term, while it remains on the constant term. At fixed $i$ average the term $T_X(i,j)f(j,b)$ in $j$, then take the absolute value and average in $b$. This is $o(1)$ uniformly in $i$ by the cut of $F$. The law of $(i,b)$ from a uniform cell has bounded density, so the error is negligible there too. Use $G$ at $(i,t)$ for the other linear term. For the unweighted count the extra mixed term $\mathbb E_j f(j,b)g(j,t)$ vanishes in absolute mean over $(b,t)$ by the cut of $F$ at each $t$. This proves (3). In particular one must **retain** the weighted mixed term.

Each root gives the same total selected mass, counted exactly once. Outside the negligible exceptions all the required signs are negative. At a fixed cell and root take the smallest available negative count among the required parts, then average, using $M_0=(1+o(1))n|E|/4$. This proves (4). To get (5), bound the mismatch probability from below by half the absolute difference of the two conditional means in (3), first at root $P$ and then at root $Q$. Average the bounds and use
$$
               (|a+b|+|a-b|)/2=\max(|a|,|b|).
$$
The law in both integrals is the same uniform cell law after the absolute errors in (3). This proves (5).

With all three parts qualifying, another useful consequence of (4) is
$$
  2w\le 1-\frac{A_X+A_Y+A_Z}{3}
       -\frac23\mathbb E_e\max(0,u_X,u_Y,u_Z,u_X+u_Y+u_Z)+o(1).   \tag{6}
$$
Indeed, average the three root bounds. At each cell use a permutation assigning the three signs to the three roots, maximizing their sum. Each $h_P$ is then counted once. A permutation fixes no parts, just one part, or all parts. The averaged contribution of $-\sum_P u_P$ vanishes by skew symmetry and the cell degrees. No joint independence of the three ranks at a cell was used.

The errors in (3) are uniform over tournaments, so (4) also holds for arbitrary assignments with the additional term $2\sum_{P\in\mathcal P}a_P$ as in §2. For (5) there are no centre or list hypotheses. These tests are necessary conditions. In particular there is no proof here that cells with differing mixed terms have positive density.


[DATA] [Root checks](check_joint_roots.py) passed 24,192 cell expansions and 2,688 permutation comparisons on 114 boards. The expansion test generates missing-tip occurrences independently. It includes the two linear sign terms and pays the signed difference between the specified bit class and actual occurrences. Of the signed corrections 9,160 are nonzero. These are checks of the finite algebra only.

