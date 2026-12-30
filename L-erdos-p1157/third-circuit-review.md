# Explicit motion for a loop and an edge in the class-three circuit

[JOINT PROOF, provisional hand audit] This checks the construction in [long circuit §§1–8](ramsey/long-circuit.md). We give a closed formula for the loop corrections. It also simplifies the second top coefficient. The index of the common endpoint $0=n$ must be chosen according to the actual edge when using this formula. All expansions below are over the integers. This is a local check and a deduction, with no external certification.

## 1. Data and closure

Use the notation of long circuit. The $31$-edge tile is the binary orbit translated to start at zero. Its adjacent bit lists have equal counts in both orientations on every selection of up to three bits by the mask independence in [third cycle §5](ramsey/third-cycle.md). This remains true under copying, permuting and zeroing bit positions. The fifteen outer masks are taken in the order
$$
          13,3,7,15,4,9,14,6,11,10,1,12,8,5,2 .
$$
Thus the concatenated length is $n=465$. Put $d_i=r_{i+1}-r_i,\ l_i=r_i+r_{i+1}$ and $K_i=l_i-l_{i-1}$, writing $K_0$ cyclically. The first and last vertices of each tile have coefficient zero. They are separate formal vertices apart from the overall identification of $0,n$.

For each tile separately the sums of $d_i^b,l_i^a d_i^b,l_i^a l_i^c d_i^b$ vanish by reversal. Superscripts are evaluations on integer directions. We use
$$
 H_i^j(a,b)=\sum_{k<i}(l_k^a-l_j^a)d_k^b,\qquad
 M_j(a,c)=\sum_{k<j}(l_k^a-l_j^a)(l_k^c-l_j^c)d_k^b .
$$
The alternating sum of $M_j$ vanishes because earlier complete tiles contribute zero and the remaining alternating sum over the masks uses each nonempty subset of at most three of the four outer indices with zero signed multiplicity. Therefore
$$
              P_0=0,\quad P_{j+1}=-M_j-P_j,\quad P_n=0
$$
is consistent and $P_j$ is symmetric in $a,c$.

In the group put $D=G'$, $E=\gamma_3G$. The word recurrence $C_{i+1}=C_iR_{i+1}^{-1}R_i$ gives $C_{i+1}R_{i+1}=C_iR_i[R_i,R_{i+1}]$ with $[u,v]=u^{-1}v^{-1}uv$. The uncorrected product is identity by the squarefree commutator expansion and reversal of its coefficients, as in third cycle §5. In particular invariant subsets of at most three bits have no coefficient, since a fixed nonempty subset then uses only one letter on the two sides. This avoids inferring identity from squaring. A right shift of $R_i$ by $z_i\in D$ introduces only a central commutator against the forward minus backward neighbour, so imposing $\sum_{0<i<n} K_i z_i=0$ additively suffices. Shifts in $E$ do not affect closure. Use independent $D$ inputs mapped by a finite integral generating matrix for the integer kernel. Only motions in that integer span are used. No assertion about exactness after tensoring the kernel sequence with $D$ is required.

## 2. Formula for the second layer

Let $e$ be the face with row $s$ and column $t$, and let $j=\min(s,t)$ be its edge. Take **consecutive representatives** in $[0,n]$, so that in the face $(0,n-1)$ one must use $s=n$. For a letter $a$ on this face and a letter $b$ on the loop take the following coefficient $J_i^s=[ab]X_i$, where brackets on words of letters denote coefficients under the substitutions $1+a,1+b$.
$$
 \boxed{\quad J_i^s(a,b)
    =1_{i-s\ {\rm odd}}\sum_{k<i}l_k^a d_k^b
            -\big(r_s^a-(-1)^{i-s}r_i^a\big)r_i^b .\quad}        \tag{1}
$$
This has the following two interval expansions, including empty intervals:
$$
 J_i^s=\begin{cases}
  \sum_{j=i}^{s-1}(-1)^{s-1-j}H_i^j(a,b)&i\le s,\\
  \sum_{j=s}^{i-1}(-1)^{j-s}H_i^j(a,b)&i\ge s .
 \end{cases}                                                     \tag{2}
$$
Indeed the alternating sum of $l_j=r_j+r_{j+1}$ has only its two endpoint terms. These formulas immediately give $J_0^s=J_n^s=J_s^s=0$ and $J_t^s=H_t^{\min(s,t)}$. Thus the row omits $a$, the column omits $a$ and the two loop readings omit $b$ in this component, since $[ab](X_i+Y_i)=H_i^{\min(s,t)}$ when its initial value is zero.

In the $c$ variable, expanding $l_k-l_j$ by adjacent differences in the prefix or suffix expression for $M_j$ gives
$$
     -M_j=\sum_{1\le i\le j} K_i^c H_i^j(a,b),\qquad
      M_j=\sum_{j<i<n} K_i^c H_i^j(a,b).
$$
The second equality uses both the zero total for the summands of $M_j$ and the zero total for $H_n^j$. Consequently (2) gives
$$
             \sum_{0<i<s}K_i^c J_i^s=P_s(a,c),\qquad
             \sum_{s<i<n}K_i^c J_i^s=-P_s(a,c).                 \tag{3}
$$
This verifies the required kernel condition together with the intermediate partial sum, without picking an integral solution of a pinned system. Before correction $[ab]X_i$ has zero total against $K_i$ as well, since it is of degree at most two in the bits of $r_i$ and the two neighbours have matching sums by reversal. It vanishes at zero since the loop contributes nothing to the initial starts. The difference to (1) is therefore an allowed motion. The coefficient in the reverse letter order is determined by the product of the linear coefficients. Equivalently a commutator adjustment changes the two coefficients with opposite signs.

## 3. The two top coefficients

For a nonzero vertex $v$ take an ordinary face $e$ leaving it (row $v$) and $f$ entering it (column $v$). Let $a,c$ be their respective letters and $b$ the loop letter. Put $s=s_f,\ L=l_{\min(v,s)},\ U=l_{\min(v,t_e)}$, and $h_i^e=H_i^{\min(v,t_e)}(a,b)$, $h_i^f=H_i^{\min(v,s)}(c,b)$. Write $J_i^e=J_i^v(a,b)$ and $J_i^f=J_i^s(c,b)$. The identities at the loop are imposed without adding any terms supported on $b$ to either start. In the truncated noncommuting expansion use
$$
      X_{i+1}+Y_{i+1}-X_i-Y_i=(1-Y_i X_{i+1}^{-1})(X_{i+1}-X_i).
                                                                    \tag{4}
$$
This follows by multiplying out the matched relation.

For $[abc]$ the sum of (4) through the prefix ending at $v$ is
$$
 \sum_{i<v}\big[(l_i^a-U^a)
       ((r_i^c-r_s^c)d_i^b-J_{i+1}^f+J_i^f)
              +(J_{i+1}^e+J_i^e-h_i^e)d_i^c\big].
$$
In deriving this expression the cross term containing $r_{i+1}^b d_i^c$ cancels between the two decompositions of $abc$. The two terms in $J^e$ sum to $P_v(a,c)$ by (3). The $J^f$ terms sum to $P_s(c,a)-(L^a-U^a)h_v^f$. This follows for $s=v-1$ using $J_s^f=0$, and for $s=v+1$ by subtracting $K_v^a J_v^f$ from the prefix in (3). Summation by parts on $h_i^e$ combines the remaining terms into $\sum_{i<v}(l_i^a-U^a)(l_i^c-L^c)d_i^b$. Subtracting $(L^a-U^a)h_v^f$ leaves $M_{\min(v,s)}$. Thus the total vanishes by the recurrence for $P$. The choices $s=0$ and $s=n$ are included.

For $[acb]$ put $Z_i=[ac]X_i,\ G_i=[ac](X_i+Y_i)$. Here $Z_v=G_v=0$ by the omissions at $v$. Work directly with (4), before summation by parts. The desired sum is
$$
 \sum_{i<v}\left[
    (l_i^a-U^a)(J_{i+1}^f-J_i^f)
    +\big(Z_{i+1}+Z_i-G_i-(l_i^a-U^a)(r_{i+1}^c-r_s^c)\big)d_i^b
                \right].                                        \tag{5}
$$
In (1) every $J_i^f$ depends on $b$ only through $d_k^b$ for $k<i$ because $r_0=0$. Thus (5) uses only $d_0^b,\ldots,d_{v-1}^b$. If $v-1$ is pinned by either of the two faces, the last coefficient vanishes, as can be checked solely at the last edge.

* If $t_e=v-1$, then $l_{v-1}=U$ and $Z_{v-1}=G_{v-1}$.
* Otherwise $s=v-1$. Then $J_v^f=h_v^f$ has zero last coefficient and $Z_{v-1}=0$. Also $-G_{v-1}=(l_{v-1}^a-U^a)d_{v-1}^c$, cancelling the last product.

For $v\le n/2$ alter the layer-two $ac$ term by $q_i,-q_i$ on row and column, zero at all pinned vertices. Its effect on (5) is
$$
           q_0 d_0^b+\sum_{1\le i<v} q_i(d_{i-1}^b+d_i^b).
$$
The available columns give the indicated differences by consecutive subtraction, omitting only the last one if pinned. If $v=1$ and zero is pinned there is no residual. The changes use opposite start shifts by $q_0$ and motions by $q_i-q_0$ at the nonzero vertices. Impose $\sum_{0\le i<n}K_iq_i=0$ by using the last four intact tiles. The first five internal differences of the basic tile have determinant of absolute value one, and so do the last four outer masks. The change works simultaneously for every $b$ and leaves $[abc]$ unchanged since $ac$ remains consecutive in any affected term. For $v>n/2$ reverse the traversal and use the first four tiles instead. Formula (1) is unchanged at corresponding vertices since the prefix sum in the reversed order is the negative of the old suffix sum, and $i-s$ changes sign. Thus the same local check works in reverse, including the wrap.

## 4. Compatibility and uniformity checks

At weight two, away from a loop pair, there are at most four pinned vertices. Each affected row or column requires a prescribed motion, and a doubly specified vertex fixes the sum of the two start motions. Two such vertices for a pair of faces imply a reversal. The common label gives consistency because its product on either side omits the corresponding face in all lower terms. To restore the kernel equation, the two edges meet interiors of at most two tiles. The remaining masks span integrally: for any missing unit vector, one of the seven disjoint nonzero mask pairs differing by that unit vector is intact. Use the first five internal differences in each intact tile. One-face terms including input $z$ can use just the two starts.

At weight three, for two vertices specified in both roles without using the loop face, the four needed incidences in at most three faces force a shared edge. The reversal case is as at weight two. Otherwise write that face as $(i,j)$, with variable $b$, and let $a,c$ be on the faces hitting column $i$, row $j$ respectively. For the common label
$$
                          X_iY_j^{-1}=X_jY_i^{-1}
$$
use the right increments of $X_j,Y_i$ upon inserting $b$. They agree modulo weight three since the left reading omits $b$ through weight two. One increment omits $c$ and the other omits $a$ through weight two. Their common truncation therefore uses just $b$ after erasing all other variables. Extend it to a word $D(b)$ and use representatives $X_j(a,0)D(b),Y_i(0,c)D(b)$ for the two lower readings on the right. Their common right factors cancel and neither representative contributes a three-face term. On the left both lower readings omit $b$. Hence the genuine three-face coefficients prescribe equal sums at $i,j$. This applies over the integers and does not commute the common factor to the other side.

If the loop face is used, at most one nonzero doubly specified vertex remains unless a reversal covers both, in which case the same adjacent check identifies their required sums. The two top coefficients in §3 therefore suffice for any ordinary pair, including a reversed pair. In particular a pairwise modification is chosen for at most one of the affected comparisons and is independent of other face letters.

For completeness the collection used here imposes omissions one weight at a time. Erase the entire prohibited input in a reading and take the group difference. After correcting lower weights this is a sum in the current abelian layer of commutator terms involving the erased input. Use a fixed order of the letters in collecting both readings. At weight two these are ordinary commutators and single weight-two inputs. At weight three use central triple commutators, commutators of a weight-two input with a letter, and single weight-three inputs. Terms supported on fewer than three faces require only the singleton or reversal checks. For three distinct face letters the two triple commutators $[[a,b],c]$ and $[[a,c],b]$ span by Jacobi and have the two unit coefficient vectors on $abc,acb$. Lower terms at the two affected readings at $v$ omit at least one of the three letters in each reading. Thus after comparing to representatives omitting those letters the mixed coefficient of the difference is exactly the mixed coefficient in the reading. The identities in §3 solve the comparison to vertex zero. No identification of coefficients with logarithms and no division by two or three is needed. The remaining weight-three motions are arbitrary at the nonzero vertices.

For fixed exterior starts and all but one face input, recover the missing $t$ by the ordered product. Recover its $z$ from the output $z$ using the weight-two mixed corrections, which do not involve $z$ inputs. Recover its $w$ last since no mixed correction uses $w$. Thus the corrected parameter is uniform, and the zero parameter gives precisely one completion. With exterior starts free, one can also recover these starts jointly with the missing face: first modulo $D$, then modulo $E$, then exactly, doing $t,z,w$ before the starts on each layer. The adjustments to any of these parameters involving exterior starts can only use lower components of the starts. The one-face adjustments for $z$ and $w$ affect the starts only. This yields independent uniform output starts and parameter, also conditional on all other faces. At parameter identity all the readings $(X_i,Y_j)$ agree. For each fixed exterior their roots have no common codimension-one face. Averaging over the exterior starts gives successful root density equal to the original test density. Apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) with the **sum** of deletion costs over the $931$ faces strictly below half that density on exteriors reaching half the density, exactly as in [seven cycle §4](seven-cycle.md).

## 5. Consequence for the third and fourth layers

On this hand check the 465-cycle supplies (L) for every finite group of class at most three. In [adjacent transfer §2](adjacent-transfer.md) choose the approximation tolerance smaller than the fixed violation divided by $100n$ with $n=465$. Only the same matched ends and the starting cell are prescribed. Each edge has a uniform step because in its two ordered products one coordinate occurs once in total, and the extra motions in the **output law** are independent of these inputs. The alternating sum contradiction follows.

Hence the concrete sufficient condition of [coset cycles §1](coset-cycles.md) can use the fourth layer. For each of $p=2,3$ assume a Sylow subgroup has a bounded-index subgroup $P$ with a bounded generator number for
$$
                          \gamma_4P/\gamma_5P .
$$
Apply [third layer §§2–3](third-layer.md) with $k=4$ on the simultaneous image through degree seven. All two- and three-subgroups of the image have class at most three up to bounded index, so the two comparisons required in coset cycles hold. This gives the two-colour cubic theorem and strict half gap with cubic supersaturation on marks at one prescribed pivot. These conclusions depend on the class-three construction above, including the hand arguments in [long circuit](ramsey/long-circuit.md). They do not address unrestricted higher classes.

## 6. Local checks and scope

[DATA] [Integer checker](code/check_codex_third_circuit.py) tested the reversal data, the three spanning minors and the alternating outer tensor. On seven random integer triples of directions and both orders of traversal it checked 6524 choices of the source representative for (1)–(3), 25984 mixed triples for $[abc]$ by the two original decompositions of that word, 9744 last-edge cancellations in (5), and 1520092 entries of the reversal law for (1). The wrap negative control first used coordinate 1 in zero-based numbering, inactive on the last mask, so did not distinguish the two representatives. With active coordinate 6 it verifies that using the literal zero at the last outgoing wrap would fail. The two representatives prescribe different motions on different face inputs. No equality of those motions is needed.

This does not test the whole simplex or formally verify the nilpotent collection argument. The hand audit found no remaining issue with the indicated construction at class three. The application still requires the separate local spectral and comparison arguments cited above.
