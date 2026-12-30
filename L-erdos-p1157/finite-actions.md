# A bounded number of permutations for an entire matching

[PROOF, provisional hand draft for audit] Adopt the half regime, $N=o(n^2)$ actual configurations and the active agreement (1) in [four options](four-options.md). Write $A_b,B_b$ for the active rows and symbols at the middle label $b$, and $P_b:A_b\to B_b$ for its actual matching. Write $G$ for occupancy on $XZ$, $g=2G-1$, and $f$ for the sign of occupancy on $XY$. We use the matched groups of that note. The lower separation argument in §1 is due to the parallel Ramsey thread, in [overlay moments §1](ramsey/overlay-moments.md).

**Conclusion.** The actual edges can be coloured with at most $4096$ colours. For each $b$ and each colour $l$ choose a permutation $\Phi_{b,l}:X\to Z$ extending $P_b$. In all but $o(n^3)$ triangles
$$
          (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad
          c=\Phi_{b,l}(a),\qquad l=\operatorname{col}(r,b,t).       \tag{1}
$$
In this statement a triangle is counted with its three indicated roles. There is no condition on the colours of the other two edges. Each permutation satisfies the signed skew rule
$$
       f(p,b)g(a,\Phi_{b,l}p)=-f(a,b)g(p,\Phi_{b,l}a)               \tag{2}
$$
with $o(n^3)$ total errors, summed over $b,l,a,p$. The same colour thus predicts the missing symbol for the entire set of triangles with the given first two roles meeting at $t$ and fixed second edge. No condition on the length-three probability is needed beyond the active agreement.

## 1. Separation on the groups

After discarding groups containing a total of $o(n^2)$ vertices over all $b$, every two distinct symbols in one retained group have full $g$-column Hamming distance at least $1/6-o(1)$, uniformly. The dual assertion holds on the row side. Their distance on $A_b$, divided by $n$, is $o(1)$ by [four options §2](four-options.md).

For the lower bound first omit $o(n)$ symbols so that the degrees are uniformly $(1/2+o(1))n$ and for all distinct remaining symbols $c,d$,
$$
            2\langle g_c,g_d\rangle+\langle h_c,h_d\rangle
                      \le 1+o(1).                                \tag{3}
$$
Here $h$ is the sign on $YZ$ and the scalar products are normalized. This is the overlay argument of [activation cap §4](ramsey/activation-cap.md) applied to matchings labelled by symbols. In detail let $P,Q$ count common $X,Y$ vertices. Both edges at each common $X$ count towards $2P$. Each common $Y$ needs another edge unless both opposite endpoints are common, a both-positive angle. The total number of these exceptions over distinct symbol pairs is $O(N)$. Delete both endpoints of pairs with more than $\epsilon_n n$ exceptions, with $\epsilon_n\downarrow0$ sufficiently slowly. Now $2P+Q\le n+o(n)$ uniformly, giving (3). The group size bound allows removal of every group containing a deleted symbol.

For each fixed $r>2/3$, every retained $c$ has only $O_r(1)$ partners $d\ne c$ with $\langle g_c,g_d\rangle\ge r$. Otherwise average (3) on two independent members of a growing list of such partners. Repetitions have negligible probability. Project their mean vectors onto $g_c,h_c$ respectively, using $\langle h_c,h_d\rangle\le1-2r+o(1)$, to obtain
$$
                    2r^2+(2r-1)^2\le 1+o(1),
$$
which is impossible.

For a fixed $r>2/3$ the resulting $O_r(n)$ pairs occur in the same group at only $o(n^2)$ choices of pair and $b$. Indeed for pairs at full distance at least $\eta>0$ the difference set meets $A_b$ in $o(n)$ entries for any such $b$. Cut discrepancy of $F$ implies only $o_\eta(n)$ such $b$ uniformly for each pair. For pairs at distance less than $\eta$, (3) gives $\langle h_c,h_d\rangle\le-1+4\eta+o(1)$, so there are at most $(2\eta+o(1))n$ possible $b$ missing both symbols. Send $\eta$ to zero after $n$ tends to infinity. Now decrease $r$ sufficiently slowly to $2/3$. This proves the claimed separation. Swapping $X,Z$ gives the other side. Discarding these groups loses only $o(n^3)$ triangle incidences because any outer position has at most $n$ choices.

## 2. A finite selection argument

Fix a typical $b$ with the two sets of holes of size $(1/2+o(1))n$. Consider **any** family of permutations extending $P_b$, all preserving the group assignments and equal on the uncovered holes, and satisfying (2) to a common tolerance $o(n^2)$. Here and below a typical $b$ means outside $o(n)$ exceptions with uniform vanishing tolerances. We use Hamming distance on permutations divided by $n$.

Two members $\Phi,\Psi$ either differ on $o(n)$ rows or differ on at least $(1/6-o(1))n$ rows. Indeed, for each changed row $a$, the columns $g_{\Phi a},g_{\Psi a}$ differ on at least $(1/6-o(1))n$ tests. At a row $p$ fixed between the permutations this difference requires a skew error at $(a,p)$ for one of them. Thus if $D=\#\{a:\Phi a\ne\Psi a\}$, then
$$
                D\big((1/6-o(1))n-D\big)\le o(n^2).
$$
All bounds are uniform over choices of the two permutations.

Take a maximal collection separated by at least $1/12$. It has at most $4^6$ members. Otherwise take just $4^6+1$ of its members. Choose six independent uniform test rows among the holes. There are at most $4^6$ possible lists of images at those rows. Count unordered pairs of different symbols in the same retained group which are indistinguishable by their six $g$ entries. There are at most $(3/4+o(1))n$ candidate pairs, since $\binom{k}{2}\le 3k/2$ for $k\le4$. Each pair differs on at least $(1/3-o(1))$ of the hole rows by §1. The expected number left indistinguishable is at most
$$
       \big((3/4)(2/3)^6+o(1)\big)n=(16/243+o(1))n<n/12.          \tag{4}
$$
Simultaneously, with probability tending to one the six tests have only $o(n)$ skew errors against the other rows in each of the fixed $4^6+1$ members. This follows by Markov's inequality at a slowly vanishing tolerance and a finite union bound.

Choose a realization with this error bound and fewer than $(1/12-\delta)n$ indistinguishable pairs for some fixed $\delta>0$, possible by (4). Two members have the same list. For them each changed row produces an indistinguishable pair except at the $o(n)$ skew errors. A given unordered symbol pair can be produced at most twice by injectivity. But the members differ on at least $(1/6-o(1))n$ rows. This contradicts the choice of the tests. The separated collection therefore has bounded size and by maximality every member of the original family is within $o(1)$ of a representative. We need the error bound only on a fixed number of permutations chosen **before** drawing the tests.

## 3. Application to triangles

At each $b,t$ with $t\in B_b$ use [four options §§3–4](four-options.md) to choose one full permutation which agrees with
$$
                  a\longmapsto c_a(t)=L(T_b t,M_t a)
$$
on visible groups outside $o(n^3)$ total exceptional positions. Here $T_b=P_b^{-1}$ and $M_t$ maps a row to its middle label at symbol $t$. To obtain the single permutation use the single-letter version of the filling on visible groups with factor two instead of four. More explicitly the partition there can be taken for the at most $24$ single states, before drawing $t$. Each part retains half its groups up to $o(n)$ in mean by cut discrepancy of $G$. Give every sampled state a second copy, adjusting the counts by $o(n)$ in mean to fill the whole part while keeping the sample. The skew errors between sampled groups are $o(n^2)$ in mean by (4) of that note, so the block-constant errors on the completed groups are at most four times the sampled ones up to the same vanishing normalized error and the fixed cut tolerance. Decrease this tolerance slowly. The tests involving real cells hold for any such permutation up to the stated errors by agreement on active tests. On discarded and uncovered groups use a common arbitrary bijection on the unused positions at each $b$. This costs $o(n^3)$ triangles and $o(n^4)$ skew tests summed over $b,t$.

Discard $o(n^2)$ real edges so all remaining permutations meet one uniform $o(n^2)$ skew tolerance. For each typical $b$ apply §2 to this family and assign each remaining edge the colour of a nearest representative. Changing $o(n)$ rows per such edge costs $o(n^3)$ triangles in total. Assign arbitrary colours on the discarded edges. Repeat representatives to pad the lists and on exceptional $b$ use arbitrary extensions. This proves (1)–(2).


## 4. A finite group acting on both sets of holes

After changing the permutations on $o(n^2)$ further positions in total, one may arrange the following. At each $b$ designate a base choice $\Phi_0$ among the representatives, suppressing $b$ in the notation. Form the subgroup
$$
      \mathcal L_b\le \operatorname{Sym}(X)\times\operatorname{Sym}(Z)
      \quad\text{generated by}\quad
      (S_l,R_l)=(\Phi_l^{-1}\Phi_0,\ \Phi_l\Phi_0^{-1}).
$$
It has order at most $4096$, both projections are faithful, and each orbit has size at most four. Each nonidentity element moves at least $(1/6-o(1))n$ points on **each** side. For every $(S,R)\in\mathcal L_b$,
$$
                     g(Sx,Rz)=g(x,z)                               \tag{5}
$$
apart from $o(n^2)$ pairs uniformly at typical $b$. The group action is exact, with (5) an approximation. All points of $A_b,B_b$ are fixed. In particular these groups have exponent dividing twelve.

First bound the word lengths independently of $n$. On any group of at most four rows the list of generators restricts to a list of permutations of at most four objects, and likewise on symbols. Order the objects inside each group. There are at most $2\cdot 24^{4096}$ possible lists padded to permutations of four objects, keeping the side in the type. All words with the same evaluations on the types present give the same action. Thus even before the changes the group has order bounded by an absolute constant, and a word of bounded length suffices for every element.

For each generator (2) at $\Phi_l$ with inputs $S_l x,p$ and at $\Phi_0$ with $x,p$ gives
$$
              g(S_l x,\Phi_l p)=g(x,\Phi_0 p)
$$
to the stated tolerance, using $\Phi_l S_l=\Phi_0$ and preservation of $f(\cdot,b)$. This proves (5) for generators. Inverses and bounded products have the same vanishing error by bijectivity. All elements preserve the small groups on both sides and fix unused positions. If $D_X,D_Z$ count the moved points, (5) on fixed points of the other side yields
$$
    D_Z\big((1/6-o(1))n-D_X\big)\le o(n^2),\qquad
    D_X\big((1/6-o(1))n-D_Z\big)\le o(n^2).
$$
This uses both separations in §1. Either both counts are $o(n)$ or both are at least $(1/6-o(1))n$, uniformly. Remove all small groups meeting the support of any element of the first kind, using the absolute group bound. Their total size is $o(n)$ at a typical $b$. On those positions set every completion equal to $\Phi_0$. This realizes exactly the restriction of the original action to the remaining groups, extended by identities elsewhere. Nontrivial elements now have both movement bounds, so both projections are faithful.

For the sharper size bound use (4) again. If there are $4^6+1$ elements, choose that many before drawing the six tests $p$ on hole rows. The lists of values $S^{-1}p$ coincide for two elements. At a test row (5) gives $g(p,Rz)=g(S^{-1}p,z)$ up to $o(n)$ errors with high probability. Thus the two symbol permutations give at least $(1/12-o(1))n$ indistinguishable pairs by their relative movement bound, contradicting (4) exactly as before. On exceptional $b$ set all choices equal. This proves the group assertion.

## 5. Weights of the options and middle labels of common pairs

Let $\lambda_{b,l}$ be the fraction of $t\in B_b$ with colour $l$ at the real edge of symbol $t$ in $b$, defined arbitrarily at empty matchings. Write $m(a,b,c)$ for the triangle multiplicity. On the missing rows at $b$,
$$
 \sum_{b}\sum_{a\notin A_b}\sum_{c}
   \left|\frac{4m(a,b,c)}n-
               \sum_l\lambda_{b,l}1_{\{\Phi_{b,l}a=c\}}\right|
       =o(n^2).                                                   \tag{6}
$$
Indeed, a choice of $t\in B_b$ with $G(a,t)=1$ determines a triangle at $a,b$ up to $o(n^3)$ total exceptions by the angle flips. By (1) its output is predicted by the colour. For each fixed $b,l$ the number of these $t$ of that colour is $\lambda_{b,l}|B_b|/2+o(n)$ in mean absolute error over $a$, uniformly by cut discrepancy of $G$. Sum over boundedly many colours and use degree concentration. This proves (6).

In particular, for a fixed minimum weight $\rho>0$, almost every predicted occurrence of a colour of weight at least $\rho$ gives an actual missing outer triple of multiplicity at least $\rho n/8$. For fixed $a,c$ there are at most $8/\rho$ middle labels giving such a triple, since each internal label $s$ determines the entire triangle when $a,c$ are specified. The same bound holds at the other two pairs. Thus (6) supplies a bounded list in the third direction too, for the substantial colours. Here “almost every” allows $o(n^2)$ exceptional choices of $a,b,l$.

If $K_3^Y=o(1)$ as well, there are constants $\rho,\eta>0$ such that at least $\eta n$ middle labels have two distinct representatives with both weights at least $\rho$. Otherwise (6) would give vanishing mean distance between two resampled $g$ columns at a common hole, since the total minority mass would tend to zero along a subsequence. This contradicts [five reversals (5)](five-reversals.md). When padding the choices in §3, always assign a repeated representative the same colour. The distinct selected representatives remain separated after §4. In particular an obstruction remains even with a finite group of choices. The proof gives no commutation between actions at different $b$.

