# Reconstructing the table from short records at half density

[PROOF, provisional hand proof for independent audit] This concerns a deterministic partial Latin table $E$ on $X,Y,Z$ of order $n$. Suppose
$$
          |E|=(1/2+o(1))n^2,\qquad N=o(n^3),\qquad R=1+N/n^2,
$$
where $N$ counts four-sets of actual cells on at most seven vertices. The only stability inputs are vanishing discrepancies from half for the three shadows and the three angular flips in [half cap §7](half-cap.md). We give one decoding procedure on the labelled vertex sets, independent of the rates of these errors.

## 1. Results

There is a record of $O(n\log^2(2n))$ bits with all the following outputs.

* Each of the three shadows is reconstructed within $o(n^2)$ disagreements.
* Given any two vertices in different parts, the decoder ranks the possible third vertices. In each direction there is an exceptional set of $o(n^2)$ actual cells outside which the sum of the ranks of the true answers is at most $C(n^2+N)$ with absolute $C$. Thus lists of length $\lceil L R\rceil$ miss at most $(C/L+o(1))n^2$ actual cells, for every $L\ge1$. The ranking is independent of $L$.
* If $N=O(n^2)$ the decoder can instead output a **single** answer for each apparently occupied pair. In each direction, outside $o(n^2)$ true cells, this answer agrees with the true third vertex in both its neighbourhoods up to $o(n)$ symmetric difference. Moreover if the prediction differs from the truth then the two vertices have $(1/2-o(1))n$ double-positive angles at **each** of the other two pivots. Consequently if $N=o(n^2)$, one record determines the entire table within $o(n^2)$ cell edits. The same holds at $O(n^2)$ if all but $o(n)$ possible outputs have no such partner. Here a prediction rule need not itself be Latin. Removing conflicts in the case of $o(n^2)$ wrong positions still gives a partial Latin table within that edit tolerance.

The exception sets in the theorem are for analysis only. The decoder does not store them. In particular at $N=o(n^2)$ we obtain a universal family of $\exp(O(n\log^2(2n)))$ partial tables whose distance to every such sequence tends to zero in normalized edit distance. This does not imply a bound of that size on the number of tables before edits. No entropy hypothesis on the host occurs.

## 2. A record for the three shadows at vanishing error

Write $F,G,H$ for the shadows on $XY,XZ,YZ$, and use $f,g,h$ for their signs, with $+1$ on edges. Write $M_zx=y$ for an actual cell. Consider the symmetric partial permutation on $X\times Y$ at $z$ with
$$
     (U_z f)(x,y)=f(M_z^{-1}y,M_z x)
$$
when defined and zero otherwise. Let $D_z$ be the diagonal indicator of its domain. The averages $A=\mathbb E_z U_z$, $D=\mathbb E_z D_z$ have
$$
    \operatorname{tr}A^2\le n,\qquad
    \mathbb E_{x,y}|D(x,y)-1/4|=o(1),\qquad
    \langle f,(D+A)f\rangle=o(1).                                \tag{1}
$$
In the second formula $D(x,y)$ denotes the corresponding diagonal entry. The trace statement follows by [short certificates (2)](short-certificates.md). For the second, $D(x,y)=\mathbb E_z G(x,z)H(y,z)$, whose first two moments tend to $1/4,1/16$ by the cuts. The last inner product uses probability measure and counts twice the failures of the flip in normalized units.

Sample $l=C_0\lceil\log(2n)\rceil$ labels independently with replacement. Record their partial matchings in $O(n\log^2(2n))$ bits. Use primes for their averages. With probability tending to one
$$
           \|A'-A\|\le1/64,\quad
           \mathbb E|D'-1/4|=o(1),\quad
           \langle f,(D'+A')f\rangle=o(1).
$$
Use [Latin menus (3)](latin-menus.md) for the operator at a sufficiently large absolute $C_0$. For the diagonal the expected sampling error in mean absolute value is at most $l^{-1/2}$, and for the nonnegative energy use (1) and Markov. Replace $D'$ by $D''=\max(D',1/8)$ entrywise. The positive semidefinite matrix $D''+A'$ still has energy $o(1)$ on $f$, because the floor costs $o(1)$ and each $D_z+U_z$ is positive semidefinite.

Take its eigenspace $V$ for eigenvalues at most $1/16$. On $V$ the quadratic form of $A$ is at most $-3/64$ times squared norm. Hence $\dim V\le (64/3)^2n$ by the trace bound on $A$. Also the squared distance of $f$ to $V$ is $o(1)$ by the energy bound. This uses a **fixed** operator tolerance to obtain a **vanishing** reconstruction error. Record a $1/n$-net point in the probability $L^2$ unit ball of $V$ near the projection. This costs $O(n\log(2n))$ bits by the Euclidean net bound. All bases and nets are fixed from the recorded matchings. Taking signs yields an approximation to $F$ with $o(n^2)$ mistakes. Repeat for $G,H$. Write the resulting indicators with hats.

## 3. Testing a proposed third point

Write $P_x j$ for the symbol in row $x$, column $j$, and $Q_y i$ for the symbol in row $i$, column $y$. For **any** proposed triple $x,y,z$ put
$$
 \begin{split}
  L_x(y,z)&=\mathbb E_{j\in Y}1_{\{P_x j\text{ defined}\}}
                         1_{\{H(j,z)=H(y,P_x j)\}},\\
  L_y(x,z)&=\mathbb E_{i\in X}1_{\{Q_y i\text{ defined}\}}
                         1_{\{G(i,z)=G(x,Q_y i)\}},\\
  L_z(x,y)&=\mathbb E_{i\in X}1_{\{M_z i\text{ defined}\}}
                         1_{\{F(i,y)=F(x,M_z i)\}} .
 \end{split}                                                       \tag{2}
$$
Each expectation is divided by $n$. On true triples these costs sum to $o(n^2)$ over the table by the angular flips. For **false** triples no such claim is made. We will also use ordinary degree tests in each incident shadow and the two numbers
$$
            n^{-1}|I_y\cap C_z|,\quad n^{-1}|J_x\cap B_z|,
 \quad I_y=\{i:F(i,y)=1\},\quad J_x=\{j:F(x,j)=1\},\quad
 C_z=\operatorname{dom} M_z,\quad B_z=\operatorname{im} M_z .       \tag{3}
$$
The degrees are near $n/2$ and the two numbers near $1/4$ in mean absolute error in the corresponding pair laws. This uses the cuts as in (1). In particular all these assertions apply on actual triples since their pair projections are bounded by product in full units.

For each of (2) substitute hats on the two indicators **but retain the actual domain and matching**. Estimate this average by $l'=C_1\lceil\log(2n)\rceil$ independent uniform inputs with replacement per matching, recording the input and the actual value or a null symbol. This costs $O(n\log^2(2n))$ bits in the three directions together. Take the samples independently after the hat arrays are fixed. Fix $\tau=10^{-5}$. With a large enough absolute $C_1$, with probability tending to one, every estimate differs from its hatted average by at most $\tau$ by the bounded sum tail and a union bound over $3n^3$ tests.

Use the following additional information costing $O(n)$ bits. Flag as unusable every vertex at which an incident hat row or column has error more than $\tau n$ or a true degree differs from $n/2$ by more than $\tau n$. There are $o(n)$ such vertices, and the encoder can use the true table to set the flags. Then for unflagged vertices each test in (2) is estimated to within $3\tau$ of its true value, by partial injectivity. The two numbers in (3) can be computed with error at most $2\tau$ directly from the hats.

Given $x,y$ unflagged, keep the unflagged candidates $z$ for which the estimated two numbers in (3) are within $4\tau$ of $1/4$ and all three estimated costs in (2) are at most $4\tau$. On all but $o(n^2)$ true cells the truth passes. The same applies in the other two directions by permuting parts, using the same sample records. For any two passing symbols $z,z'$ at the same pair $x,y$ one has
$$
       |(C_z\triangle C_{z'})\cap I_y|\le14\tau n,\qquad
       |(B_z\triangle B_{z'})\cap J_x|\le14\tau n.                 \tag{4}
$$
Indeed the predictions on each strip from the other matching in (2) are identical, regardless of the nominated symbol.

## 4. Ranking by the actual double-positive counts

For $z\ne z'$ define
$$
 e_X(z,z')=\#\{i\in C_z\cap C_{z'}:
                     M_z i,M_{z'}i\in B_z\cap B_{z'}\}.
$$
Define $e_Y$ by interchanging rows and columns. These are counts of both-positive angles at a common row or column. Summing over the distinct ordered pair of symbols gives $O(N)$ for each count, since each initial angle supplies the two other cells of a four-set, with bounded reconstruction multiplicity. For the diagonal $z=z'$ use zero in these counts. Store
$$
          r_z=1+\left\lceil n^{-1}\sum_{z'\ne z}
                           (e_X(z,z')+e_Y(z,z'))\right\rceil.      \tag{5}
$$
These are integers of $O(\log(2n))$ bits, with sum $O(n+N/n)$. Store the analogous budgets on the two other parts. Sort the passing symbols by increasing $r_z$, with arbitrary fixed tie breaking, and put failed candidates last.

Here is a finite packing estimate used twice. Suppose $m$ symbols each hit all but $a n$ entries of a common set $J\subseteq Y$ of size at least $d n$, in the sense $|J\setminus B_z|\le an$. Use only the rows carried into $J$ by each matching. Summing their common-input sizes over all ordered pairs, including the diagonal, gives at least $n m^2(d-a)^2$ by Cauchy, for $a\le d$. Outside the diagonal at most $2an$ inputs per pair can fail to give the two positive crosses by injectivity. Hence
$$
            m^2((d-a)^2-2a)\le m+n^{-1}\sum_{z\ne z'} e_X(z,z').
                                                                    \tag{6}
$$
This is the common-input estimate of [multiplicity gap §2](multiplicity-gap.md) with an explicit load. Apply it to the prefix ending at the truth among the passing candidates, taking $J=J_x\cap B_z$ for the true $z$. By (3)–(4) we may take $d=1/5$, $a=14\tau$. The right side in (6) is at most $m r_z$ by sorting. Thus the rank is at most $30r_z$ for all passing truths. Each symbol occurs at most $n$ times, proving the rank-sum assertion. The same argument applies when the output axis changes.

## 5. Ruling out spurious pairs of low load

Use the half-regime skew estimate
$$
     d(z,z')=\frac1n\sum_{i\in C_z} g(i,z')h(M_z i,z'),\qquad
                  \mathbb E_{z,z'}|d(z,z')+d(z',z)|=o(1).          \tag{7}
$$
For clarity expand $g=2G-1$. The terms with both activations cancel between the two orders except at failed flips at $i$, costing $o(1)$ in mean. The remaining term for each $z$ is the sum of $h(j,z')$ over $j\in B_z$ divided by $n$, small in absolute mean over $z'$ by the cut of $h$.

For a pair of different passing candidates suppose
$$
                       e_X(z,z')+e_Y(z,z')< n/200 .                \tag{8}
$$
We claim that the two sign predictions
$$
              g(i,z)g(i,z')=f(i,y),\qquad
              h(j,z)h(j,z')=f(x,j)                                \tag{9}
$$
each fail at fewer than $.02 n$ arguments. On $I_y$ the first claim is (4). On its complement both sets $C_z,C_{z'}$ have size there at least $(1/4-7\tau)n$ by the degree and (3). Their intersection there has size at most $e_X(z,z')+42\tau n$. Indeed away from at most $14\tau n$ failures of the two third tests of (2), a common row outside $I_y$ is carried into $J_x$ by both matchings. On $J_x$ the two column sets agree except at $14\tau n$ columns by (4), costing at most $28\tau n$ further rows by injectivity. All remaining rows contribute to $e_X$. Therefore the total number of failures in the first equation of (9) is at most
$$
          14\tau n+(1/2+\tau)n-2(1/4-7\tau)n+
                       2(e_X+42\tau n) < .02 n .
$$
The second claim uses the inverse matchings.

In particular, on $i\in C_z$ one has $g(i,z')=f(i,y)$ outside $.02n$ errors. At $M_z i$ the corresponding relation for $h$ holds with the same error bound. By the third test of (2) for $z$ the product in (7) is negative outside at most $(.04+7\tau)n$ rows. Thus $d(z,z')<-.4$. The same argument **uses the third test for the other candidate** to give $d(z',z)<-.4$. This is an exceptional pair in (7), of which there are $o(n^2)$ in all.

For fixed $z,z'$ the possible $y$ with budget $r_y\le K$ satisfying (9) number $O(K)$, uniformly in $z,z'$. To see this use the positive set of $g(\cdot,z)g(\cdot,z')$, of size at least $.47n$ if even one unflagged $y$ is possible. Each such $y$ misses at most $.02n$ of that set in its shadow on $X$. Apply (6) with roles permuted, using $d=.47,a=.02$ and (5) for $y$. For fixed $y,z$ there is at most one true cell. At $N=O(n^2)$ the number of true cells with $r_y>K$ is $O(n^2/K)$. It follows, first with fixed $K$ and then sending $K$ up, that only $o(n^2)$ true cells admit **any** different passing candidate of type (8) paired with the truth. No bound on how often a false candidate is nominated was required.

## 6. High-load pairs and the one-answer decoder

At $N=O(n^2)$ there are only $O(n)$ ordered pairs not satisfying (8), among pairs of distinct symbols. At $N=o(n^2)$ this is $o(n)$ and we can simply discard all their first symbols in the analysis, at a cost of $o(n^2)$ cells. Thus in this last case the candidate is unique at almost all actual positions.

To see the stronger assertion about near-identical neighbourhoods at $O(n^2)$, among the passing candidates choose one minimizing the sum of the three **estimated** costs of (2). The true costs for the truth are $o(1)$ in mean over actual triples. The errors in the hatted averages there are also $o(1)$ in mean, by summing the incident hat row and column errors with their actual marginal weights. The further sampling error on the true triples is $o(1)$ in mean with high probability by the $O((l')^{-1/2})$ expectation bound. Thus the chosen estimated sum tends to zero in mean.

For the other candidates this last transfer deserves care. A fixed tolerance uniform over $n^3$ experiments does not tend to zero. Fix $K$, and in the analysis restrict true symbols to $r_z\le K$. There are at most $200K$ high-load partners per such $z$. On all these candidate triples above actual positions combined, in units of $n^2$, the expected sum of absolute sampling errors is $O(K/\sqrt{l'})$. We may take $K$ growing sufficiently slowly, or use Markov with $K=(l')^{1/4}$, while preserving all the fixed-tolerance estimates. For errors of the hats at the *chosen* output $z'$, first discard output vertices of actual incident error larger than any fixed $\xi>0$. There are $o(n)$ such vertices, but they might be chosen often. To handle this, include in the stored flags every vertex above a slowly vanishing incident-error threshold, chosen such that the number flagged is still $o(n)$ and the threshold at most $\tau$. The threshold value is not needed by the decoder. This modification was allowed at all preceding steps, which need only the upper bound $\tau$ on the unflagged vertices. Therefore on the actual cells with a wrong high-load answer both candidates have true costs (2) tending to zero in mean. All claims hold with one realization of the three sample records, including after permuting the output axis.

It follows that the two errors in (4) are $o(n)$ on these comparisons outside $o(n^2)$ cells. For a fixed pair with $|C_z\triangle C_{z'}|\ge\xi n$, only $o(n)$ different $y$ can have $|(C_z\triangle C_{z'})\cap I_y|=o(n)$, uniformly by the cut bound on $F$. Each such $y$ specifies at most one actual position for the first symbol $z$. Sum this over the $O(n)$ high-load pairs. Use the other cut direction with $x$ for $B_z\triangle B_{z'}$. Sending $\xi$ to zero slowly proves both neighbourhood assertions. For two symbols with neighbourhoods this close and degrees $n/2+o(n)$, all but $o(n)$ of their common rows send both images to common columns by injectivity. Hence $e_X=n/2+o(n)$, and likewise $e_Y=n/2+o(n)$.

To specify the domain of the reconstructed table use $\widehat F$ and ignore positions at which no candidate passes. This introduces at most $o(n^2)$ omissions and extra positions. In the case of at most $o(n^2)$ incorrect answers discard every triple involved in a repeated pair. Each erroneous triple can conflict with at most three correct ones, by linearity of the truth. The resulting partial table still differs in $o(n^2)$ positions.

## 7. A quantitative form of the reduction

The last two sections use $N=O(n^2)$ in three different sums. Here is a sufficient extension, to specify the rate issue. Put $\Delta=\mathbb E|d+d^\top|$, let $\beta$ be the maximum normalized rectangular cut discrepancy of the shadows from half, and suppose
$$
                R\Delta=o(1),\qquad R\beta=o(1).                 \tag{10}
$$
For the low-load calculation take $K/R\to\infty$ slowly with $K\Delta\to0$. For high-load pairs a difference of size at least $\xi n$ has at most $O(\beta n/\xi)$ possible exceptional inputs on the other part with intersection below $\xi n/4$, by the same cut calculation. There are $O(nR)$ high-load pairs. To ensure vanishing test errors even for their adaptively chosen alternatives, use $l'=C_1\lceil\log^3(2n)\rceil$ samples instead of the earlier length, taking tolerance $o(1)$ uniformly, for example $1/\sqrt{\log(2n)}$. The flags still use slowly vanishing tolerance. This variant costs $O(n\log^4(2n))$ bits and gives the same one-answer conclusion up to near-identical neighbourhoods under (10). The rank sum of §4 requires neither rate.

A separate cardinality consequence using only §4 is that the number of labelled tables along any prescribed family tending uniformly to the half regime is at most
$$
            \exp\big((1/2+o(1))n^2\log R_{\max}
                                  +o(n^2\log n)\big)
$$
when $R\le R_{\max}\le 2n$. Indeed the entire occupied domain costs at most $n^2$ bits. Pay $o(n^2\log n)$ for the exceptions and store the sequence of the remaining true ranks by stars and bars with total sum $O(n^2R_{\max})$. This costs $|E|\log R_{\max}+O(n^2)$ in natural units, uniformly in $R_{\max}\ge1$. The uniform error convention follows by taking a worst subsequence in the sequential statements. This consequence and the edit reconstruction do not preclude a single exceptional sequence.
