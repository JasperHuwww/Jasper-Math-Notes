# Signed boards, one missing list and an intermediate-energy test

Round 8, 1 January 2027. The local inputs are provisional. I located an exact classical counterpart of *one* odd matching, a conference-matrix result that closes one special erasure pattern, and no theorem forcing an arbitrary board to saturate. Sections 2–3 give hand deductions to audit. They use different hypotheses.

## 1. Which Hadamard results match the problem?

On a full two-coloured Latin square of order $n$ write $f,g,h$ for the same signs read on $XY,XZ,YZ$, $N$ for the count of monochromatic four-sets using at most seven letters, $E_f=\|ff^\top\|_F^2/n^3$ and $S=\sum_i s_i$ for the sum of the three normalized squared line sums in [three Gram matrices](../../three-gram.md). For $N=o(n^2)$ the local §9 gives $E_f+S\le4+o(1)$ and its rotations. The [inertia](../../real-shadow-inertia.md), [matching](../../matching-quartets.md) and [transport](../../quartet-transport.md) arguments concern ordinary real rank. Cauchy gives $\operatorname{rank} f\ge n/E_f$. Thus a rank upper bound $n/4+o(n)$ forces saturation, whereas the general lower bound on rank supplies no such implication.

In the saturated case [one board](../../one-board-quartets.md), [two boards](../../two-board-reduction.md) and the [later majority argument](../../majority-board.md) give two ordinary boards on a quotient of order $m\sim n/4$ missing $o(m^2)$ cells. The majority argument supersedes the earlier return hypothesis. [The remaining board](../../last-board.md) can have energy $2+2a_n^2+o(1)$, with finite intermediate examples. A proof requiring three simultaneous ordinary quotient boards would need another step.

**[SOURCE] Direct overlap.** For a full sign Hadamard matrix $H$, let $M$ be a permutation matrix signed at its support by $H$. Oddness of that list means every two matched cells have rectangle product $-1$. Equivalently
$$
 HM^\top+MH^\top=2I
 \quad\Longleftrightarrow\quad (H-2M)(H-2M)^\top=mI .
$$
The first identity is entrywise and works without orthogonality. The second uses $HH^\top=mI$. Thus each odd list is a skew-diagonal Hadamard trade of minimum size. See [Longyear, 1976, Criterion 1 and proof, pp. 1216–1217](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/95652EA6F06D35F8E261B653A6544FF3/S0008414X00020915a.pdf/criteria_for_a_hadamard_matrix_to_be_skewequivalent.pdf#page=1) with the opposite diagonal convention, and [Farrell, *Minimum trades in Hadamard matrices*, Hexagon 2612.11583v1, Theorem 1, p. 1](https://hexagonmath.org/pdf/2612.11583v1#page=1). The latter manuscript classifies minimum trades at $m\equiv4\bmod8$. This congruence excludes 48. A single skew equivalence gives one list. The local requirement partitions *all* cells into $m$ such lists and coordinates them with a second board. Flipping several disjoint trades simultaneously introduces $4(M_iM_j^\top+M_jM_i^\top)$ per pair in the Gram, which can be nonzero.

**[PROOF] A useful optimization interpretation.** For any full sign matrix $F$ let $G=FF^\top/m$. Then
$$
 E_F-1=\frac1m\|G-I\|_F^2,\qquad
 \min_{O^\top O=I}\frac{\|F-\sqrt m\,O\|_F^2}{m^2}
 =\frac1m\sum_i(\sqrt{\lambda_i(G)}-1)^2\le E_F-1 .
$$
Here $E_F$ uses order $m$. Use the singular value decomposition and bound every diagonal entry of an orthogonal matrix by one. The final sum is also at most $\|G-I\|_*/m$. This controls a real orthogonal factor. Even changing a single column of a Hadamard matrix to duplicate another leaves $E_F=1+2/m$ and normalized trace defect $2/m$, while the determinant vanishes. This rules out a near-maximal determinant or a lower singular-value bound solely from either error. At the opposite endpoint, $E_F$ near four alone has no inverse to quartet structure. For example take a Hadamard matrix of order $m$ and repeat $m/4$ of its rows four times each. The energy is four, and rows of like type are equal. Choosing the first quarter of rows in a Sylvester matrix including its constant column gives no opposite row pairs. This example does not impose the actual witness budget.

**[SOURCE]** [Alexeev–Jasper–Mixon, v2, 18 Aug 2026, Thm 1 and proof, pp. 2–3](https://arxiv.org/pdf/2511.14653v2#page=2) construct sign matrices with condition number at most $1+m^{-\alpha}$ in every sufficiently large order for fixed $0<\alpha<17/92$, by flat orthogonal matrices and random rounding. Thus $E_F=1+O(m^{-2\alpha})$ is available even in orders with no Hadamard matrix, since the eigenvalues of $G$ have mean one and ratio at most $(1+m^{-\alpha})^2$. No Latin lift follows. The projected coisometries in the local quartet case have a different scale.

**[PROOF] Linked designs arise on another branch.** Assume the *exact* equations of [three Gram §§1–5](../../three-gram.md) with $B=Q=0$ and all line sums equal to $d>0$. Here $B$ counts ordered opposite double crosses and $Q$ true ones in units of $n^2$. The three sign boards are Hadamard, $d^2=n$ and $gh^\top=2J-df$, with rotations. Hence the positive boards $(J+f)/2$, etc., are symmetric designs with
$$
 v=n,\qquad k=(n+d)/2,\qquad \lambda=(n+2d)/4.
$$
Across the third part the common-neighbour numbers on positive and negative positions are $\mu=(n+d+2)/4,\ \nu=(n+3d+2)/4$, respectively. This forces $d\equiv2\bmod4$ for $n>1$ and gives a **pessimistic** linked system, since $(2k-v)(\mu-\nu)<0$. [Kodalen, v1, §5 p. 10 and §8.3 pp. 18–19](https://arxiv.org/pdf/1712.02911#page=10) distinguishes the two signs. The regular mutually unbiased Hadamard construction in [Thms 8.3–8.5](https://arxiv.org/pdf/1712.02911#page=18) concerns the optimistic sign. In particular $gh^\top$ has entries of magnitudes $|2\pm d|$, which precludes exact unbiasedness. The constant line sum is an extra assumption. Even existence of the incidence matrices leaves a simultaneous Latin choice of the matched entries. This also explains why ordinary orthogonal-array balance of the three two-coordinate projections is too weak.

## 2. [PROOF] Complete both odd boards when one symbol list is missing

The following uses the exact erased relation of [quartet transport §7](../../quartet-transport.md). It works at fixed order without a spectral estimate. The hole pattern is restrictive.

**Statement.** Suppose $m\ge4$ and $m-1$ symbols of a partial Latin table have perfect lists on the $m$ rows and columns. Leave out the last symbol entirely. On the $XY$ board let $P\in[-1,1]^{m\times m}$ have magnitude one at the retained cells, and impose
$$
 P_{ij'}=-P_{ij}P_{i'j'}P_{i'j}
$$
for every pair of distinct entries in any retained symbol list, including through holes. On $XZ$ let a second sign board be odd at each $Y$ list on the retained $m-1$ positions. Then the Latin table and **both odd sign boards** extend to order $m$, keeping all retained values. Only signs on $XZ$ at retained pairs are prescribed. This conclusion says nothing about extending an additional variable board or the original physical colouring.

**Proof.** The missing cells are a permutation, made diagonal by renumbering columns. Fill this permutation with the missing symbol. Write $\pi_k$ for the old perfect lists and $b_k$ for the columns of the second board. At a common column the product $b_k(i)b_l(i)$ changes sign under $i\mapsto\pi_l^{-1}\pi_k(i)$ by the second oddness rule. Thus every relative cycle of two old lists has even length, $m$ is even and $b_k\perp b_l$.

* If the diagonal has no zero, replace each diagonal value by its sign, obtaining $H$. For each old list its signed matrix $M_k$ still satisfies $HM_k^\top+M_kH^\top=2I$. Put $D=\operatorname{diag}(H)$. Summing gives $2HH^\top-HD^\top-DH^\top=2(m-1)I$. Off the diagonal the entries of $HH^\top$ are even and have absolute value at most one. Hence $H$ is Hadamard and $HD^\top+DH^\top=2I$, the missing test.
* If $P_{ii}=0$, on each old list take the edge leaving $i$ and the one entering $i$. The reverse cross must also vanish. Only diagonal cells can vanish, so $\pi_k^2(i)=i$ and $P_{\pi_k(i),\pi_k(i)}=0$. As $k$ varies this exhausts all other indices. Thus all diagonal entries vanish, every $\pi_k$ is a fixed-point-free involution and the sum of the old identities gives $PP^\top=(m-1)I$. The union of two old involutions is a disjoint union of alternating polygons. Each polygon gives two relative cycles of half its length. They are even, so $4\mid m$.
* In this latter case switch rows and columns to make the first off-diagonal row and column positive. For two remaining rows $i,j$, sum the coordinatewise product of (first row + row $i$) and (first row + row $j$). Orthogonality gives $m-1$. Modulo four this is $3+P_{ij}+P_{ji}$, so $P_{ij}=-P_{ji}$. Negate the first row to obtain a skew conference matrix. Adding $I$ gives a Hadamard matrix. Every old test using a diagonal cross now uses **two** diagonal crosses, and the two matched signs are opposite by skewness. All old tests survive and the new list is odd. Undo the switches.

For the other board let $B$ consist of the $m-1$ orthogonal columns $b_k$. The rank-one matrix $mI-BB^\top$ has diagonal one, so it equals $cc^\top$ for a sign vector $c$. Append $c$ to obtain a Hadamard matrix. At each column pivot permute the cells of its list to the diagonal with the new one last, and switch columns to make all diagonal signs positive. The resulting block matrix is
$$
 \begin{pmatrix}I+K&v\\w^\top&1\end{pmatrix},
 \qquad K^\top=-K.
$$
The two Gram identities give $vv^\top=ww^\top$ and $(I+K)w=-v$. Pair the latter with $w$ to obtain $w=-v$. This is precisely oddness of the enlarged list. The same appended column works at every pivot. $\square$

**[SOURCE]** The conference step is [P. J. Cameron, *Conference matrices*, 7 Oct 2011, Thm 2, pp. 3–4](https://webspace.maths.qmul.ac.uk/p.j.cameron/csgnotes/conftalk.pdf#page=3), with its short parity argument included above. A citation trap occurs in [Godsil's notes, Thm 3.6.4, PDF pp. 49–50](https://www.math.uwaterloo.ca/~cgodsil/pdfs/bigGeom.pdf#page=49). The displayed statement reverses the two congruence classes relative to the calculation $m\equiv P_{ij}+P_{ji}\bmod4$ in its proof.

**[PROOF] General masks.** Let $h$ denote the number of unoccupied cells. On all pairs create an edge between the two crosses of each matched comparison, labelled $-P_{ij}P_{i'j'}$. A sign solution on a zero component exists exactly when every cycle has label product $+1$, by propagation along a spanning tree and checking the other edges. Meanwhile, any zero at $(i,j)$ costs at least $m-1$ holes. If $r,c$ holes meet its row and column, $r+c-1$ holes are already incident there. At least $m-r-c$ symbols occur on both lines. Their reverse crosses are distinct zero cells outside those lines. Thus $h\ge m-1$. More locally, if each line has at most $d$ holes, each zero component has size at least $m-2d+1$ by the same neighbour count. These statements control sign completion on **existing** lists only. The general regime $h=o(m^2)$ may contain many such components.

**[OBSTRUCTION]** Even fewer than $m-1$ holes can block ordinary Latin completion without the signing hypotheses. In the cyclic square erase $(0,1)$ and $(1,0)$ and change $(0,0)$ from 0 to 1. The hole $(0,1)$ needs 0 by its row and 1 by its column, impossible. This example has just two holes. It is not asserted to support odd signs.

## 3. [CONDITIONAL] A host alternative without saturation or a long-cycle assumption

Use the host projections $\Lambda_d(W)$ of [cycle projections §§1–4](../../cycle-projections.md), for row pairs $x,t$, weights $0\le W\le1$ symmetric, $\omega=\mathbb E W$, and $\Lambda_d=\Lambda_d(1)$. The index zero keeps the separate cycle constants and removes the global one. Under the local counting and Gram identities for $N=o(n^2)$ put $z_W=\mathbb E W1_{s_{xt}=0}$, $b_W=\mathbb E W1_{s_{xt}\le2}$, where $s_{xt}$ counts transitions on the doubled words. Put $z=z_1$ and $c_X=s_X+(s_Y+s_Z)/2$. Then
$$
 \Lambda_0(W)\ge z_W/4-o(1),\qquad
 \Lambda_1(W)\ge z_W/4+\frac{2}{3\pi^2}(b_W-z_W)-o(1).
 \tag{1}
$$
In particular $\Lambda_1(W)\ge 2(\omega-1/2)_+/(3\pi^2)-o(1)$ and $\Lambda_0\ge c_X/8-o(1)$. The first-harmonic coefficient increases from $(4-\sqrt{15})/16$ to $2/(3\pi^2)$. The all-weight threshold becomes $1/(3\pi^2)$.

**[PROOF] Harmonic step.** Around each relative cycle read the doubled signs $X_i$ and put
$$
 U_i=(-1)^iX_i(1-2\,1_{X_{i-1}=X_i=X_{i+1}}),\qquad
 D_j=(X_{2j}-X_{2j-1})/2.
$$
Hence $D_j$ is zero or $U_{2j}$. Within any six consecutive doubled slots with constant $U_i$, at least one of the corresponding three consecutive $D_j$ is nonzero, starting the six slots at an odd index. Indeed if all three pairs are equal, each pair needs exactly one centre of a constant triple to keep $U$ fixed. Such centres are separated by at least three indices. Adjacent centres give a transition, and centres two apart force the intervening centre. Three centres cannot fit in six slots. This works also on periodic repetitions.

When $s_{xt}=0$ the full cycle-constant projection of $D$ already has squared norm at least $\mu^2$ for $\mu=\mathbb E_y |D|$, by testing with the unit vector $U_{2j}$. When $s_{xt}=2$ at most one cycle has a nonconstant even subsequence. On constant cycles take the same unit test with its sign. There the active fraction is at least $1/3$ by the six-slot observation, averaged cyclically. If the two transitions disappear on taking the even subsequence, use instead the $\mu^2$ bound on the entire pair.

For a nonconstant cycle of length $l$, let the positive interval occupy fraction $a$. Place angle zero at the centre of its equally spaced slots. On this cycle take
$$
 w(\theta)=\cos\theta-\cos(\pi a),
$$
with precisely the desired sign. For $l\ge3$ its squared mean norm is $1/2+\cos^2(\pi a)$. Its absolute mean differs by $O(1/l)$ from the circular integral, by the Lipschitz bound. With $x=|\cos(\pi a)|$ that integral is
$$
 \frac2\pi\left(\sqrt{1-x^2}+x\arcsin x\right)
 \ \ge\ \frac{2+x^2}{\pi}.
$$
Differentiate the parenthesis and use $\arcsin x\ge x$. Since $(2+x^2)^2\ge6(1/2+x^2)$ the normalized absolute mean is at least $\sqrt6/\pi-O(1/l)$. At most a bounded number of three-slot windows meet the doubled transitions. On each other window at least one slot is active, and $|w|$ varies by $O(1/l)$. Summing all windows gives $\sum |w|1_{D\ne0}\ge\sum |w|/3-O(1)$. Normalize the test separately on this cycle. The same lower bound with an absolute $O(1)$ loss in the unnormalized sum covers $l=2$. Combining the unit tests across cycles now gives correlation at least $\sqrt6/(3\pi)-O(1/n)$ on the whole row pair.

Test the Rayleigh quotient on the actual rows of $f$. Apart from $o(n^2)$ pairs, $\mu=1/2+o(1)$ by the local bounded fourth moment. The global constant costs $O(s_X/n)$ in the averaged squared projection. These estimates give (1). From the local transition identity $\mathbb E s_{xt}=2-c_X+o(1)$ and evenness we get $b_W\ge\omega-1/2-o(1)$ and $z\ge c_X/2-o(1)$.

**[CONDITIONAL] Consequences for intermediate energy.** The exact arithmetic of even changes gives
$$
 \mathbb E (s_{xt}-2)_+=2z-c_X+o(1)\le8\Lambda_0-c_X+o(1).
$$
Since $|L_X(x,t)|\le2s_{xt}$ by [three Gram (3)](../../three-gram.md) and $|L_X|\le2n$, splitting at two gives
$$
 \|L_X\|_F^2/n^3 \le 4\mathbb E(s_{xt}-2)_+ +O(1/n).
$$
Indeed the part bounded by four in $|L_X|$ costs at most $4\sum|L_X|=O(n^2)$. Thus $\Lambda_0=o(1)$ forces $S=o(1)$ and $\|L_X\|_F^2=o(n^3)$, with no macroscopic cycle assumption. [Cycle projections §7](../../cycle-projections.md) would then give the incident energy cap $(8-\sqrt2)/(3-1/\sqrt2)+o(1)$ and at two such axes the all-board cap $2+1/\sqrt2+o(1)$. At the other extreme if $E_f\to4$, [one-board quartets §§2–5](../../one-board-quartets.md) confines the two-opposite events through $Y,Z$ to $O(n)$ row pairs up to mass $o(n^2)$. Thus $z=1-o(1)$ and $\Lambda_0\ge1/4-o(1)$ on $X$ and similarly $Y$. By the second saturated board this holds at all three axes. These are host tests over the entire range. They do not prove a universal gap for $\Lambda_1$, and a gap only at $\Lambda_0$ need not force witnesses by this argument.

## 4. Other transfer attempts and a finite filter at 48

* **[SOURCE] Completion.** [Allsop–Bowtell–Lesgourgues–Petrova, v1, 29 Sep 2026, Cor. 1.4, p. 3](https://arxiv.org/pdf/2609.37877#page=3) complete sufficiently large partial Latin squares with at most $.231n$ entries at each row, column and symbol. The residual triangle decomposition in Thm 1.3 uses dense available pairs. Our retained entries have density tending to one and the residual pairs are sparse.
* **[SOURCE] Repair.** [*Hadamard matrices and the art of getting stuck*, Hexagon 2612.04791v1, Thm C p. 4 and Prop. 5.6 p. 27](https://hexagonmath.org/pdf/2612.04791v1#page=27) claims deterministic listing in $2^{20c^2}m^{O(1)}$ for at most $cm$ prescribed holes, $c\ge1$. I inspected the statement and row-order construction. A list can be empty, and $c$ may grow here. For a finite certificate, test each completion against the old skew diagonals and search for a disjoint cover of the remaining cells. [Kline, Hexagon 2612.07930v1, Thm 1 p. 3](https://hexagonmath.org/pdf/2612.07930v1#page=3) instead assumes a true Hadamard matrix sampled uniformly without replacement on $\lfloor17m^2/40\rfloor$ entries or independently at rate $17/40$. Its high-probability recovery guarantee has no adversarial-mask inference. These are statement checks of recent manuscripts.
* **[SOURCE] Clifford stability.** [Slofstra v2, Def. 2.10 and Prop. 2.11, p. 7](https://arxiv.org/pdf/1007.2248#page=7) uses operator norm for bounded self-adjoint generators. For Clifford rank $r$ the threshold is $1/(250r^2)$ and correction $5r^2\epsilon/2$. For normalized real orthogonal skew generators one may multiply by $\mathrm i$ and complexify. But $M_i^\top M_j+M_j^\top M_i$ for distinct signed permutations vanishes exactly when the relative cycles are transpositions with negative closing product (for disjoint lists). A longer cycle gives a column of norm $\sqrt2$. Even one missed position in a partial permutation incurs unit operator defect in its isometry relation. Thus small relative Frobenius errors and average skewness against $H$ leave both the required relations and the norm control open. The [intercalate cube](../../intercalate-cube.md) treats the nearly involutive regime by a finite sample instead.

### A smaller necessary system in the mixed cases

**[CONDITIONAL]** For a full quotient at $m=48$ with two ordinary directions, use [relative order §§1–3](../../relative-order.md), [cycle norms §1](../../cycle-norms.md) and [the order-40 method](../../order-forty.md). Each pair on a tested axis has even lengths, common 2-part, even multiplicities, each dividing the maximum $L<11$. The fraction on twos is at most $2/(L+2)$ when $L>2$. This leaves pure $2,4,6,8$ and mixed $6^6 2^6,10^4 2^4$. For a completely transpositional axis the commuting regular action has power-of-two size, impossible.

In either mixed case let $p=3,5$ respectively and $b=6,4$ the number of cycles of each size $2p,2$. On the common frequency $\mathrm i$ use [cycle norms (1)](../../cycle-norms.md) with its unnormalized frequency columns $F$, length diagonal $D$ and skew $W$. Write
$$
 R=(1+\mathrm i)^{-1} D^{-1/2}F^\top W F D^{-1/2}.
$$
Then $R^\top=-R$, $R^*R=23I$. On two distinct cycles the block is the negacyclic sum pattern in [order forty §2](../../order-forty.md). For lengths $h,k$ and $d=\min(h,k)$, the normalized coefficient before division by $1+\mathrm i$ is $\sqrt{hk}/d$ times $\sum_{u<d}c_u\mathrm i^u$ for the generating signs $c_u$, since the index $u$ repeats with the closing sign. Both real and imaginary sums are odd. Consequently the squared modulus is at least one within types and exactly $p$ across types. The row minimum $(b-1)+pb=23$ is attained everywhere. In particular every long-long strip has both sums equal to $\pm1$.

Write $R$ in blocks $A,\sqrt p\,C,-\sqrt p\,C^\top,B$. All entries except the skew diagonals in the unscaled blocks are fourth roots of unity. The off-diagonal entries of $AA^*$ are sums of $b-2$ fourth roots, hence of modulus at most $b-2$. Those of $CC^*$ are sums of $b$ fourth roots. A nonzero sum of an even number of fourth roots has modulus at least $\sqrt2$. Since $b-2<p\sqrt2$ in both cases, $AA^*+pCC^*=23I$ forces $CC^*=bI$ and $AA^*=(b-1)I$, and similarly $BB^*=(b-1)I$. Also $CB^*=A\bar C$. Thus one can first enumerate one complex skew conference matrix $A$ and one fourth-root Hadamard $C$, and **force** $B$ before searching the other frequencies. This filter uses no full Hadamard classification. It does not exclude either type. In particular the uncompensated autocorrelation of a length-two strip contributes only two to a physical row comparison.

## 5. Checks and limits

I checked the six-slot observation on all 87,376 doubled sign words of lengths $4,6,\ldots,16$. For order four with the omitted list diagonal, I enumerated all unordered triples of disjoint derangements, ordering each triple lexicographically. Over those triples the first-board tests admitted 128 assignments with zero diagonal and 256 with signed diagonal. The second-board tests admitted 128 assignments on the three retained columns separately. Every one admitted the stated extension by trying all sixteen missing signs as a vector. These small checks are independent of the earlier finite enumeration. No full classification search at 48 was run. The useful open questions are an obstruction to multiple erased components with inconsistent cycle products, and a bound on the host projections compatible with many short cycles. No conclusion for unrestricted BES follows here.

**Update.** [Track E §2](05-repositories.md) normalizes the six-by-six mixed block, proves the character test directly and counts the surviving algebraic possibilities. The concurrent [matching defects](../../matching-defects.md), [clean orders](../../clean-orders.md) and [single-cycle analysis](../../single-cycle-defect.md) use additional exact or small-defect hypotheses. They do not give a general intermediate-energy alternative. See the [handover](HANDOVER.md) for the joint cutoffs.
