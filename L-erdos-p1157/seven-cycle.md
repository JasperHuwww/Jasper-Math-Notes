# An odd cycle with fifteen prescribed cells over every group of class two

[PROOF mod partite removal, provisional hand proof] The new feature is to require a return only at the two matched ends of each square around a closed path, together with the starting cell. We can do this at arbitrary positive density. It suffices for the adjacent-product argument even on unrelated full Latin lifts. See [quotient vectors](quotient-vectors.md) for the earlier criterion requiring a positive-density theorem for a whole square. The path of [odd group words](odd-group-words.md) motivates the choice of steps but its abelian projections would have collisions here. The additive description of a group of class two is also used in [central words §2](ramsey/central-words.md).

## 1. Statement

Let $Q$ be any finite group of class at most two. The table convention is $xy^{-1}$. There is a law of cells
$$
      (X_i,Y_j),\qquad i,j\in\mathbb Z/7,
$$
with the following properties. Write $D_i=(X_i,Y_i)$ and use the fifteen positions
$$
    \mathcal P=\{(0,0)\}\ \cup\
         \{(i,i+1),(i+1,i):i\in\mathbb Z/7\}.                    \tag{1}
$$

* For each $i$, the two positions $(i,i+1),(i+1,i)$ have equal labels. Together with the two crosses $D_i,D_{i+1}$ they have the usual uniform ordered matched-square law, including trivial squares.
* For every $\delta>0$ and every $E\subseteq Q^2$ of density at least $\delta$,
$$
           \Pr\{(X_i,Y_j)\in E\ \forall (i,j)\in\mathcal P\}
                         \ge c(\delta)>0                         \tag{2}
$$
uniformly in $Q$. This includes groups of even order, with no bound on ranks, exponents or element orders. In fact (2) holds with a different set at each position if the intersection has density at least $\delta$.

In (2) only $D_0$ is required among the seven crosses. In particular we are not asserting the positive-density square theorem on $Q$. The proof uses the ordinary simplex removal lemma. No polynomial density Hales–Jewett assumption enters.

## 2. Additive coordinates and the circuit

Take $Z=Q'$ and $V=Q/Z$. Write $p:Q\to V$. Use the convention $[x,y]=xyx^{-1}y^{-1}$. The commutator is an alternating biadditive form on $V$ with values in $Z$. There exists a biadditive $B:V\times V\to Z$ with skew part equal to the commutator. Indeed decompose $V$ into cyclic groups and keep the commutator on strictly upper triangular pairs of ordered generators, putting zero elsewhere. The two orders annihilate each entry. On the set $Q$ let addition be multiplication corrected by $-B(px,py)$ in the centre. Biadditivity gives associativity, the skew condition gives commutativity, and the identity and inverses exist by solving first modulo $Z$, then in $Z$. This defines a finite abelian group $A$, possibly a nonsplit extension, with multiplication in $Q$ given by
$$
                     xy=x+y+B(px,py).
$$
In the sequel $B$ on elements of $A$ implicitly takes their projections. In particular either argument in $Z$ gives zero.

Draw $x,y,a,b,c$ independently and uniformly in $A$. Put $t=(a,b,c)$, and define the seven linear forms $r_i$ on three letters by the list
$$
                0,\quad b,\quad a,\quad a+c,\quad a+b,\quad
                       b+c,\quad a+b+c .                         \tag{3}
$$
Use $r_7=r_0$ and set $R_i=r_i(t)$ in $A$. Define in $Q$
$$
    g_i=R_i^{-1} R_{i+1},\quad C_0=1_Q,\quad C_{i+1}=C_i g_i^{-1},
           \qquad X_i=xR_i,\quad Y_i=yC_i .
$$
For $\Delta_i=R_{i+1}-R_i$ we have
$$
 \begin{split}
       g_i&=\Delta_i-B(R_i,\Delta_i),\\
       C_{i+1}&=C_i-\Delta_i+B(R_i+R_{i+1},\Delta_i).
 \end{split}                                                     \tag{4}
$$
The second formula uses $pC_i=-pR_i$ by induction. In the sum of its corrections the diagonal terms telescope. The rest is zero since
$$
                          \sum_i r_i\wedge r_{i+1}=0
$$
over the integers. Indeed, the even vertices are $0,a,a+b,a+b+c$ and the three intervening vertices $b,a+c,b+c$ are given by the symmetric matrix with rows $(0,1,0),(1,0,1),(0,1,1)$ applied to $a,b,c$. The wedge sum is the sum of the intervening vertices wedged with the three successive increments $a,b,c$. The closing edge to zero contributes nothing. Hence $C_7=C_0$.

Every $\Delta_i$ has a coefficient $\pm1$. Given $pt$, $g_i$ is uniform over its projected coset by the free central shift of that letter. Its projection is itself uniform. Given $t$, $X_i,Y_{i+1}$ are independent uniform by the two starting translations. The two matched positions are $(X_i,Y_{i+1})$ and $(X_i g_i,Y_{i+1}g_i)$, proving the first assertion.

## 3. Two faces at a time

For any two distinct positions $(i,j),(k,l)$ of (1) consider the two integer rows
$$
                         r_i-r_k,\qquad -r_j+r_l .               \tag{5}
$$
If one row vanishes, the other is primitive. Otherwise there is a minor $\pm1$ unless the two positions are the reversals of one another. In that case the rows agree and are primitive. To verify the assertion, reduce modulo two. The vertices in (3) are distinct and the seven edge differences run once through the seven nonzero vectors. Equality of the two differences in (5) would say that $r_i+r_j=r_k+r_l$ modulo two. The only possible repetition is the same undirected edge. Two distinct nonzero rows modulo two have an odd minor, which must be $\pm1$ since the entries belong to $\{0,1,-1\}$.

We now give an exact simplex representation of the test in (2). Take independent variables $t_e\in A^3$ for $e\in\mathcal P$ and two outside parameters $x_*,y_*\in A$. Begin with
$$
 t=\sum_e t_e,\qquad
 x=x_*-\sum_{e=(i,j)}r_i(t_e),\qquad
 y=y_*+\sum_{e=(i,j)}r_j(t_e).                                  \tag{6}
$$
At position $e=(i,j)$ the two readings in additive coordinates have linear parts $x+r_i(t),y-r_j(t)$, independent of $t_e$. The rest consists of terms in $Z$ of degree at most two in the projected variables, by (4) and multiplication by the starts. Specifically these are $B(x,R_i)$ and $C_j+R_j-B(y,R_j)$. For fixed outside parameters each is a sum of functions of single projected variables and of pairs, by biadditivity.

Add corrections $u,v\in Z$ to $x,y$ and $w\in Z^3$ to $t$, depending only on the projections of all variables including the outside parameters. They add
$$
                           u+r_i(w),\qquad v-r_j(w)              \tag{7}
$$
to the readings at $e$. We choose the corrections additively, one term for each singleton or unordered pair of variables. For a singleton $t_e$, cancel its two contributions at $e$ by $u,v$ alone. For $t_e,t_f$, use the mixed differences of the two readings with the other variables zero, i.e. evaluate at both, subtract the evaluations at each alone and add the evaluation at zero. Cancel these at **both** $e=(i,j)$ and $f=(k,l)$. After subtracting the equations at $f$ from those at $e$ this is a system for $w$ with rows (5). A unit minor suffices over every abelian group. A zero row requires equal mixed differences there, automatic because that coordinate is the same reading. Then take $u,v$ to solve the two equations at $e$.

For a reversed pair it remains to justify the identical right sides in this system. Suppose $e=(i,i+1)$, $f=(i+1,i)$. The difference of their first readings minus the difference of their second readings has zero mixed term. Indeed
$$
       (X_{i+1}-X_i)-(Y_i-Y_{i+1})
                   = B(X_i-Y_{i+1},g_i).                         \tag{8}
$$
The first argument modulo $Z$ is the projected matched label at $e$ and at $f$. By (6) it omits $t_e$ and also omits $t_f$. The other argument projects to a linear form. The mixed difference therefore vanishes, as required. This completes the construction. Each corrected position now omits its own vertex variable exactly, including its central components.

## 4. Counting the roots of the simplex

Put $N=|A|^3$. For fixed outside parameters (6) with the corrections gives fifteen tests on faces of a simplex with fifteen vertex parts of order $N$. After averaging over **uniform independent** outside parameters the joint probability is exactly that in (2). In fact on projections the change of variables to $px,py,pt$ and all but one of the $pt_e$ is bijective. Conditional on the original projections the change on the central fibres is affine with the same invertible linear change, since the corrections were fixed there. Thus the corrected $x,y,t$ have the required independent uniform law.

For fixed outside parameters use as roots the tuples on which the **corrected** $t=0$. Given all but one $t_e$, this determines $pt_e$ first, then its central component uniquely. There are exactly $N^{14}$ roots, and no two roots have the same face in any of the fifteen parts. At a root all readings coincide with the corrected pair $(x,y)$. Averaged over the outside parameters the fraction of these roots passing all tests is at least $\delta$, by the joint uniformity conditional on $t=0$ and the constant root count. In particular for a fraction at least $\delta/2$ of the outside parameters there are at least $(\delta/2)N^{14}$ passing roots.

These successes cannot be destroyed by deleting fewer than $(\delta/2)N^{14}$ faces in total. Apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) to the fifteen partite faces, taking the allowed total deletion smaller than this lower bound. This gives a positive lower bound for the joint probability, uniformly in $N$. For bounded sizes use the roots directly. This proves (2).

## 5. Propagation of conditional inner products

Let $L$ be an arbitrary complete Latin lift of $Q$ as in [quotient vectors §1](quotient-vectors.md), with common fibre size $l$ and arbitrary internal Latin tables. Colour its cells in two colours, identified with signs $f$. Suppose the monochromatic probability $p_L$ on uniform ordered matched squares tends to zero. Then
$$
          \mathbb E_{i,j}\left|\mathbb E(f\mid i,j)\right|^2=o(1)    \tag{9}
$$
where $i,j$ are the base row and column. The base and fibre orders are unrestricted. In particular (9) holds for the quotient of any group by an arbitrary normal subgroup with quotient of class at most two.

Use the vectors $v_{ij},w_{ij}$ of [quotient vectors §1](quotient-vectors.md), the row and column means in the fibre. Express the $v$'s for each given base row in one orthonormal covariance basis in decreasing order, and do the same for the $w$'s at each column. Pad with zeros. Denote the two-vector at a cell $A$ by $z_A=(v_A,w_A)$. Its Hilbert norm is at most $\sqrt 2$. At any of the seven base squares, write $A,B$ for the matched cells and $D,D'$ for the crosses, with $A,D$ sharing a row. In this notation
$$
 L_*=\langle v_A,v_D\rangle+\langle w_B,w_D\rangle+
                \langle v_B,v_{D'}\rangle+\langle w_A,w_{D'}\rangle,
                   \qquad \mathbb E |L_*|\le8p_L.               \tag{10}
$$
This is the conditional adjacent-product identity. Two adjacent colours have independent other inputs within their fibres conditional on the common input, by the Latin property. The sum of adjacent products is four times the monochromatic indicator minus four times the alternating indicator. The latter event has probability at most $p_L$ by averaging the products as squares of line means. The square law at each step in §2 is exactly the one required for (10).

Here are finite details to handle small probabilities in (2). If (9) fails then on a subsequence
$$
       \mathbb E_{i,j}\big(|v_{ij,1}|^2+|w_{ij,1}|^2\big)\ge\sigma
$$
for some fixed $0<\sigma\le1$, by testing the covariances against the constant function. Consequently a fraction at least $\sigma/4$ of the cells have squared norm on those two coordinates at least $\sigma/2$. Choose $\rho=\sigma/1000$.

For an integer $K\ge1$ partition the first $K$ coordinates of each vector into $N_K$ joint bins of Hilbert diameter at most $\rho$. Set
$$
        b_K=c(\sigma/(8N_K)).
$$
Pick $K'>K$ so large that $28/\sqrt{K'+1}<\sigma b_K/16$. Iterate $K\mapsto K'$ from 1. In more than $16/(\sigma\rho^2)$ stages one has a stage with mean combined squared norm on the band $(K,K']$ at most $\sigma\rho^2/8$, since the total energy is at most two. This selection uses a bounded list independent of the orders. Discard cells with band norm above $\rho$. In one bin at least $\sigma/(8N_K)$ of all cells remain with the specified first-coordinate lower bound. Let $z_*=(v_*,w_*)$ be the head through $K$ of a representative, extended by zeros.

By (2) with probability at least $b_K$ all fifteen readings belong to this set. Write
$$
                   h_i=\langle z_*, z_{D_i}\rangle.
$$
On this event $h_0\ge \sigma/2-2\rho$. Every matched end differs from $z_*$ through $K'$ by norm at most $2\rho$. Thus
$$
            |h_i+h_{i+1}|
              \le |L_{*,i}|+8\rho+\sum_{\text{four adjacencies}}
                          |\text{inner product beyond }K'| .       \tag{11}
$$
Only the matched ends have been approximated, so no bin is required on the intermediate crosses. The unconditional expected absolute value of each tail product is at most $1/\sqrt{K'+1}$. Indeed conditional on the common base input the two opposite inputs of an adjacent pair are independent uniform, giving a second moment equal to the sum of squared covariance eigenvalues beyond $K'$. The trace is at most one.

The alternating sum of the **seven** signed sums $h_i+h_{i+1}$ equals $2h_0$. Multiplying (11) by the event indicator and summing therefore yields
$$
           (\sigma-60\rho)b_K
                     \le 56p_L+28/\sqrt{K'+1}.
$$
This contradicts $p_L=o(1)$ since the possible indices belong to a fixed finite list. This proves (9). The same proof eliminates every fixed finite number of principal components. No density recurrence for four cells of the base has been assumed.

## 6. Consequences for one prescribed group pivot

Let $G$ have a quotient $Q$ of class at most two through which every complex irreducible representation of $G$ of degrees two through seven factors. Then there are absolute positive constants $\epsilon,c$ such that at sufficiently large order $n$ every two-colouring has at least $cn^3$ monochromatic matched four-sets, and every mark of density at least $1/2-\epsilon$ contains at least $cn^3$ matched four-sets. One fixed orientation suffices. The four cells use at most seven vertices. Equivalently for the hypothesis one can require that $\gamma_3 G$ be in the kernel of every such representation.

To see this apply [quotient vectors §4](quotient-vectors.md) starting **after** its use of the positive-density hypothesis. Its remaining input from the quotient is exactly (9). For clarity the negative part of the interchange operator in dimensions two through seven acts inside the $Q^2$-measurable subspace. By (9) it contributes $o(1)$ on a sign with $p_L=o(1)$. The rest has spectrum bounded below by $-1/8$, giving even parity probability $e\le1/16+o(1)$. The trace inequality $(1-2e)^4\le 1/2+(3e-6e^2)/2+o(1)$ of [group crossing §§2–4](ramsey/group-crossing.md) fails there by $17/4096$. Apply [local flips §5](local-flips.md) for the one-colour assertion. The change to another pivot is by group inversion and relabelling. The at most $n^2$ repetitions are discarded and the multiplicity on distinct sets is bounded. Restriction to pairs of left cosets extends the assertion to groups with a bounded-index subgroup satisfying the stated condition, with constants now depending on the index bound.

For groups of class two themselves the strict gap was already covered by [nilpotent pivot](nilpotent-pivot.md). The present condition is on the simultaneous image of **ambient** representations in a fixed degree range. No orbit growth condition is imposed on the kernel. For general Latin lifts the conclusion proved here is the projection assertion (9). The final spectral and complement steps use a group on the full table.

## 7. Exact checks

[Finite checker](code/check_codex_seven_cycle.py) verifies the integral wedge identity and all 105 pairs in (5), comprising 18 shared coordinates, 7 reversals and 80 unit-minor cases. It enumerates the 512 direction triples for the order-eight example. For six central extensions with centre parameter of order $2,3,4,6,7$ including nonsplit additive coordinates, the checker computes the corrections by the additive bilinear formulas and evaluates the resulting cells by group multiplication. All 86940 mixed equations, 270 omissions and 270 completions to corrected zero steps passed. The assertions on positive limiting mass, covariance and spectra are hand arguments.

The four unrelated test version of §5 and its group consequences are in [adjacent transfer](adjacent-transfer.md).
