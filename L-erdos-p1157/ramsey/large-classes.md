# Separated classes of arbitrary size

[PROOF modulo the cited local results and density Hales–Jewett, provisional research handoff]

**Claim.** Assume the half-density regime with $o(n^3)$ boxes, $K_5(X,Z;Y)=o(1)$ and $R=1-o(1)$ as in [alternating](alternating.md). Then the following condition is impossible even on a subsequence.

* On **one** side of the sign matrix $g$ on $X\times Z$, all but $o(n)$ vectors can be partitioned into classes of projective Hamming diameter $o(1)$ with distance at least a fixed $\sigma>0$ between any two classes.

There is no bound on class sizes or any required operator norm rate. We use a fractional matching in each middle column $b\in Y$ throughout the initial reduction. The angular tests involving a common vertex always use actual red triples. Denote the other shadows by $F,H$ on $XY,YZ$ and use lowercase letters for signs. All exceptional counts below are relative to the indicated scales. One can choose tolerances tending to zero slowly to make each finite list of typicality conclusions uniform after the stated discards.

## 1. Weights and distances

Use weight one on each red triple $(x,b,t)$ and weight $4m(x,b,t)/n$ on each missing outer triple, with the triangle multiplicity of [reverse words §4](../reverse-words.md). Call the weights $w_b(x,t)$. Every pair marginal is one up to $o(1)$ in mean absolute error, and is bounded by four. Indeed a covered pair has its unique edge, while at a missing pair the common-neighbour estimate gives $n/4+o(n)$ possible internal vertices in mean. The flip at each of the three angles removes only $o(n^3)$ choices overall, giving all three holes of the outer triple. This is the common-neighbour argument of [angle completion §5](../angle-completion.md). In particular $f(x,b)=h(b,t)=g(x,t)$ on the support.

Saturation and reversal give
$$
             Z_p(x,b)=-f(x,b)g(p,t)
 \tag{1}
$$
apart from $o(n^3)$ total weight over $x,b,t,p$, by [spectral tails §1](spectral-tails.md). Skew symmetry is [alternating](alternating.md). Delete triples of total weight $o(n^2)$ so that for each remaining one,
$$
             f(x,b)g(p,t)=-f(p,b)g(x,u)
 \tag{2}
$$
holds except for $o(n)$ weight over $p,u$ with measure $w_b(p,u)$. Indeed the integrated exceptions cost $o(n^3)$ by (1), skew symmetry and bounded pair marginals. Delete also the $o(n)$ columns for which the two marginal errors at that column have sum greater than a slowly vanishing multiple of $n$. Comparing (2) for **any two** remaining triples $(x,b,t),(x',b,t')$ shows
$$
       |\bar d(g^x,g^{x'})-\bar d(g_t,g_{t'})|=o(1)
 \tag{3}
$$
uniformly. Here superscripts denote rows and subscripts columns. Use the original weights for testing (2), cancel $f(p,b)$, allow a global sign, and replace the two marginals by uniform counting measure. Weights discarded in what follows always have total $o(n^2)$.

If only one side has the asserted partition, transfer it to the other side by one typical $b$. Each vertex on the other side having a remaining incident triple inherits the class of any such neighbour on the partitioned side. By (3) the class is unique, its diameter is $o(1)$ and different classes are separated by $\sigma-o(1)$. Unclassified vertices have total size $o(n)$ by the marginal estimates. Restrict to classified endpoints. For every $b$, (3) now induces a partial bijection $\phi_b$ between row classes $A$ and symbol classes $T$ on the retained support. Write $w_b(A,T)$ for the retained mass over this arrow.

## 2. Equalizing the sizes

Summed over arrows, both $\sum |w_b(A,T)-|A||$ and $\sum |w_b(A,T)-|T||$ are $o(n^2)$ by the pair marginals and the partial bijection property. The classes unused in their respective matchings have total size $o(n^2)$ over $b$. Thus on a uniform red edge the ratio $|A|/|T|$ tends to one in probability. For instance on an arrow with sizes differing by a fixed fraction of the larger one, the number of red entries is bounded by a constant times the sum of the two deviations.

Take a median $k=k_n$ of class sizes as seen from a **uniform classified vertex** on the row side. For each fixed $\delta>0$ the mass of symbol vertices with class size greater than $(1+\delta)k$ is $o(n)$, by the cut estimate on $G$ between that set and the at least half the classified row vertices with sizes at most $k$. The same applies below $(1-\delta)k$. Test back to the row side to get concentration there too. No class can have linear size, since within a large class a positive fraction of the sign vectors would be close without a sign reversal, contrary to cut discrepancy tested against their common centre. Thus $N=n/k\to\infty$.

After discarding $o(n)$ vertices on each side in whole classes, there are $(1+o(1))N$ classes per side, each of size $(1+o(1))k$. Discard the affected arrows, of total weight $o(n^2)$ because comparable retained sizes give the same estimate for their partners, or by charging to the two deviations. Each retained class has signs $\epsilon_x,\eta_t$ relative to its representative, and
$$
       g(x,t)=\epsilon_x\eta_t\,g_0(A,T)
 \tag{4}
$$
off $o(n^2)$ actual pairs, with $g_0$ a sign. To avoid a union bound growing with $k$, compare two independent uniform entries of a block after multiplying by their row and column signs. Changing the row and then the column costs $o(1)$ in total probability by the within-class diameters, with classes sampled by size. Take a majority sign on each block. Delete weights on exceptional pairs using the bounded marginal. This does not require the representative entry of a block to be typical.

We may retain only arrows with mass $(1+o(1))k$ and individual total absolute errors $o(k)$ in each of their two vertex marginals relative to one on the classes. Indeed the summed errors are $o(n^2)$ by the previous deletions. Write $\mathcal B(A,T)=\{b:\phi_b(A)=T\}$. By summing the weights at $A,T$ first by $x,t$ and then by $b$,
$$
             \sum_{A,T}\left||\mathcal B(A,T)|-k\right|=o(kN^2).
 \tag{5}
$$
Here variation of the class sizes costs $o(k^2N^2)$ before division by $k$, as do the errors of the weights. We may discard $o(N^2)$ whole blocks so all retained sets have size $(1+o(1))k$. These deletions cost $o(kN^2)=o(nN)$ arrows. There remain $(1-o(1))nN$ arrows, missing only $o(nN)$ positions per side in total. The number of discarded actual red edges is $o(n^2)$.

## 3. Transport on actual angles

For a retained red pair $x,t$ write $b=b(x,t)$ for its actual label. For a second such pair $p,t$ with label $d=b(p,t)$ we have
$$
                 \phi_b(P)=\phi_d(A)
 \tag{6}
$$
and exactly one of $(p,b),(x,d)$ is red, apart from $o(n^3)$ choices of $x,p,t$. In fact the red cross gives another original triple, and the blue one has as its outer symbol in that triangle the letter of the red cross. The deleted weight on missing outer triples was $o(n^2)$, so only $o(n^3)$ triangles are lost there. Each deleted red edge occurs in $O(n)$ angles or triangles. Likewise, for $x,t$ and $x,u$ with labels $b,d$,
$$
                 \phi_b^{-1}(U)=\phi_d^{-1}(T)
 \tag{7}
$$
by the same triangle with roles interchanged. These are [signed quotient (5)–(6)](../signed-quotient.md) on the original sampling scale.

On all but $o(nN^2)$ pairs of arrows $\phi_b(A)=T,\phi_b(P)=U$,
$$
              g_0(A,T)g_0(P,T)g_0(A,U)g_0(P,U)=-1.
 \tag{8}
$$
Indeed sample their actual entries by the retained weights. Equation (2) fails on weight $o(n^3)$ overall. An exception to (4) on a crossed pair costs $O(n)$ weight by fixing that pair and summing the bounded marginal products over $b$. Each pair of arrows carries $(1+o(1))k^2$ weight, proving the assertion after cancellation of the individual signs.

## 4. Classes with both signs of positive proportion

Suppose $\Omega(N)$ row classes, called $\mathcal M$, have both sign groups of size at least $\delta k$, for a fixed $\delta>0$. We prove the analogue of [mixed twins (4)](mixed-twins.md) in the following precise sense. There are symmetric involutions $S_{AP}$ of the symbol classes for $A,P\in\mathcal M$ with
$$
           S_{AP}T=\phi_{b(x,t)}(P)
 \tag{9}
$$
for all but $o(N^3 k^2)$ choices $A,P,T,x,t$ where $x\in A,t\in T$ and the predicted sign in (4) is positive. An absent actual edge or arrow here counts as a failure. The dual side need not have balanced or even mixed classes.

**One actual input.** For $A,P,t$ choose $x,p$ independently uniform on the predicted active groups. Both groups have size at least $\delta k$. Equation (6) asserts equality of two independent outputs except with probability $o(1)$ in the averaged sampling law. Choosing the most frequent common output $U_t$ works for both separately with probability $1-o(1)$, by bounding collision probability by the largest atom and using the triangle inequality for disagreement. Use the same choice for both orders of $A,P$. Arbitrary missing values may be treated as failures. Triple atom probabilities are $O_\delta(n^{-3})$.

**Changing the input within one sign.** Choose also $t'$ uniform in the same class $T$, imposing $\eta_{t'}=\eta_t$ as an event without renormalizing. On this event the same $x,p$ are eligible. Apart from negligible mass one cross from (6) is red. If it is $(x,d)$ with actual symbol $u\in U_t$, apply (7) at $x$ with the two edges through $t',u$. This gives
$$
              \phi_{b(x,t')}^{-1}(U_t)=\phi_d^{-1}(T)=P.
$$
If the other cross is red do the same at $p$. Each exceptional use of (7) at $x,t',u$ costs $O(k)$ choices of $x,p,t,t'$ since $x,u$ determine $d$, $t'$ specifies the class of $t$, and $t,d$ determine $p$. Individual quadruples have mass $O_\delta(1/(n^3k))$. The other errors at $t'$ are controlled by the original marginals after discarding the sign test. Thus $U_t=U_{t'}$ except on negligible mass of same-sign pairs.

By taking modes within each sign this gives values $U_+,U_-$ with $U_t=U_{\eta_t}$ outside $o(1)$ probability. To justify small groups, if a sign group has relative size $v$ and conditional error from the mode $e$, its same-sign pair failure is at least $v^2e$. The total error $ve$ is bounded by $\sqrt{v^2e}$.

**Linking the signs.** For a fixed small $\rho>0$ it suffices to compare the two values when each sign in $T$ has at least $\rho k$ vertices. Otherwise omission of the smaller sign costs $O(\rho)$ in mean. Name the two groups in $A,T$ so positivity is on the two like-sign rectangles, and write $l,m$ for the two plus sizes. At $b\in\mathcal B(A,T)$ let $r_b^+,r_b^-$ count the red edges on these two rectangles respectively. The two arrow marginals and (4) give
$$
                r_b^+-r_b^-=l+m-k+o(k).
$$
Indeed equal-sign entries of the retained weight are precisely the red edges of weight one. Thus, for almost all $A,T$ under consideration,
$$
 \sum_{b\in\mathcal B(A,T)}\min(r_b^+,r_b^-)
     =\min(lm,(|A|-l)(|T|-m))+o(k^2)
     \ge \delta\rho k^2-o(k^2).
$$
The two separate sums count the two positive rectangles apart from deleted or exceptional pairs of total size $o(n^2)$. If $U_+\ne U_-$ for a given $A,P,T$, then the single value $\phi_b(P)$ must miss at least the displayed smaller count per $b$ in the two tests. The estimates above allow only $o(N^3k^2)$ misses. Letting $\rho\downarrow0$ shows that one common mode $S_{AP}T$ gives (9) in mean. Choose it symmetrically.

**Inversion and triangles of involutions.** With a uniform $A,P,T,x,p,t$ as in the one-input step, (9) and (6) give a common $U$. If $(x,d,u)$ is the red cross, testing (9) at $(A,P,U,x,u)$ gives $S_{AP}U=T$ because $\phi_d(P)=T$. The atom bound for the new test holds because $(x,p,t)\mapsto(x,p,u)$ is injective on this event, recovering $d$ from $x,u$ and then $t$ from $p,d$. A class $P$ has $O(k)$ choices of $p$. The other orientation is symmetric. Thus reciprocity fails on only $o(N^3)$ class triples. Retain the reciprocal pairs and fix the remaining points, obtaining exact symmetric involutions, with (9) still true. Parity (8) applies too, since an arrow at $A,T,b$ accounts for at most $O(k)$ choices of $x,t$ with that label, and gives (6) of [mixed twins](mixed-twins.md).

For another uniform $Q\in\mathcal M$, the same cross $x,d,u$ permits testing (9) also at $A,Q,U,x,u$ and at $P,Q,T,p,t$. This gives $S_{AQ}U=S_{PQ}T$. The recovered triple argument again handles the errors, with $Q$ independent. For the other red cross the other identity in [mixed twins (7)](mixed-twins.md) holds. Distinctness there follows by (9) applied twice with the same $x,t$ and injectivity of $\phi_b$. For a typical fixed anchor $O$ one can select a single actual active $x,t$ in each block $O,T$ giving only $o(N^2)$ failures over $P,T$ by averaging. Hence the partial Latin property also holds after $o(N^2)$ deletions. The four-vertex argument and one-colour contradiction of [mixed twins §§3–4](mixed-twins.md) apply verbatim.

Interchange the sides using (6) and (7). Thus the sum of the minority group sizes is $o(n)$ on both sides. By absorbing the majority signs in $g_0$, the sign on a block now agrees with $g_0$ off $o(n^2)$ pairs. The actual weighted entries with minority endpoints can be discarded by the bounded marginals. The sign $g_0$ has cut norm $o(1)$ on the class grid by the original cut estimate and the near-equal sizes.


## 5. Rounding the pure case

Reapply the negligible deletions of §2 after absorbing the majority signs. Thus almost every block has a set $\mathcal B(A,T)$ of $(1+o(1))k$ columns. A red block has $g_0(A,T)=+1$, and each of its arrows contains $(1+o(1))k$ actual red edges, meeting all but $o(k)$ vertices on either side. A blue block has only blue weight. Missing blocks, arrows and edge errors are as in §2.

For all but $o(k^2N^3)$ pairs of red arrows with common symbol class $T$,
$$
       \phi_b(A)=\phi_d(P)=T\quad\Longrightarrow\quad\phi_b(P)=\phi_d(A).
 \tag{10}
$$
Indeed they have $(1+o(1))k$ common actual choices of $t$ in (6). A failed pair thus costs at least $k/2$ actual failures, counting each actual test only once. The inverse statement at common row class follows by (7). Repeated classes cost $O(k^2N^2)$ and may be dropped.

### 5.1. Agreement of the column sets

For two red arrows $A\to T,P\to U$ at one $b$,
$$
                 |\mathcal B(A,T)\triangle\mathcal B(P,U)|=o(k)
 \tag{11}
$$
apart from $o(kN^3)$ pairs. By (8) exactly one cross block $P,T$ or $A,U$ is red. Both may be assumed retained, since each deleted cross block costs at most $n$ choices of $b$. For $b'\in\mathcal B(A,T)$, if $P,T$ is red take $d\in\mathcal B(P,T)$. By (10),
$$
              \phi_{b'}P=\phi_d A=\phi_b P=U.
$$
If $A,U$ is red take $d\in\mathcal B(A,U)$ and use the inverse version, giving $\phi_{b'}^{-1}U=P$. The errors of (10) in either use cost $o(k^3N^3)$ choices with both $b',d$ marked. In the first case, a failed pair with labels $b',d$ specifies $A,P,T$, leaving $O(k)$ choices of $b$ which then determine $U$. A failed pair with $b,d$ leaves only $O(k)$ choices of $b'$. In the second case the same check uses $A,T,U$ and recovers $P$ from $b,U$. Hence the number of failed inclusions, without marking $d$, is $o(k^2N^3)$ since every missing $b'$ would fail with every $d$. This proves (11).

A typical column $b$ has $(1/2+o(1))N$ red arrows by its original red degree and the retained sizes. Choose $D_b$ equal to the column set of one red arrow at $b$ minimizing mean symmetric difference from all its red arrows. Give atypical columns the empty set. Then
$$
 \sum_{A,T\ {\rm red}}\ \sum_{b\in\mathcal B(A,T)}
        |D_b\triangle\mathcal B(A,T)|=o(k^2N^2).
 \tag{12}
$$
This follows by averaging (11) over a second arrow, since atypical columns have $o(nN)$ arrows.

### 5.2. A partition of the actual columns

We detail the rounding, since there is no bounded multiplicity assumption. Write $D\sim_\epsilon D'$ for symmetric difference at most $\epsilon k$. Choose $\epsilon\downarrow0$ slowly enough that, outside $o(N^2)$ red blocks with column set $S$, the following are true:
$$
 \big||S|/k-1\big|\le\epsilon,\qquad
       C_S=\{b\in S:D_b\sim_\epsilon S\},\qquad |S\setminus C_S|\le\epsilon k .
$$
Use (12) and Markov. For two such sets, if they intersect in more than $2\epsilon k$ elements, then they share a member of both cores $C_S$ and their distance is at most $2\epsilon k$. Thus the relation of distance at most $2\epsilon k$ is transitive, since distance at most $4\epsilon k$ guarantees intersection greater than $2\epsilon k$ for small $\epsilon$.

Choose one set $S$ in each equivalence class of sets. The cores $C_S$ of these representatives are disjoint groups $B$, each of size $(1+o(1))k$. Every retained red block's column set is at distance $o(k)$ from its assigned group. Two distinct blocks assigned to the same group cannot have the same row or symbol class, since their column sets overlap and each $\phi_b$ is a partial bijection. Thus the red triples $(A,B,T)$ form a partial Latin square. There are at most $(1+o(1))N$ groups. They cover all but $o(n)$ actual columns, since all but $o(nN)$ red arrows are in their assigned groups, and typical columns have $(1/2+o(1))N$ red arrows. Hence there are $(1+o(1))N$ groups. All but $o(n^2)$ actual red edges project to retained red triples.

### 5.3. Completing the angles

Choose a uniform independent representative $b_B\in B$ in each group. Its matching $\phi_{b_B}$ contains all but $o(N^2)$ prescribed red arrows in total in expectation. Moreover (10) fails on only $o(N^3)$ prescribed pairs at common $T$ in expectation, counting a missing representative arrow as failure. For different groups the selection costs at most $O(1/k^2)$ per exceptional pair in (10). A missing prescribed red arrow costs $O(N)$ pairs. The two groups cannot be equal at distinct red triples sharing a symbol. Fix representatives attaining these two bounds. In each representative matching impose every prescribed red arrow, removing any other arrow sharing an endpoint with an inserted one. This changes $o(N^2)$ positions. For a test with a red pair of arrows $(A,B,U),(P,D,U)$ at $U$, a change to the tested value $\phi_{b_D}(A)$ costs at most $O(N)$ such pairs per position $D,A$, since $U$ then determines $B,P$. The other test is symmetric. Write $\psi_B$ for the resulting matching. Thus for all but $o(N^3)$ red pairs with common $U$,
$$
                    \psi_D(A)=\psi_B(P).
 \tag{13}
$$

Every projected red triple has $(1+o(1))k^2$ actual red edges in its three classes, since the overlap of its column set with its group is $(1+o(1))k$ and each such arrow has $(1+o(1))k$ red edges. For each of its three vertices all but $o(k)$ actual representatives have $(1+o(1))k$ incident lifts, by linearity and the class sizes. In particular every red quotient angle has $\Omega(k^3)$ actual lifts, and any prescribed pair of projected edges meeting at a specified part has $O(k^3)$ such lifts.

All but $o(n^3)$ actual angles give a triangle on three retained red triples with missing outer pairs by the original flips. Indeed each discarded edge occurs in only $O(n)$ angles or triangles. Coincident projected triples cost $O(k^3N^2)$. We may label the three projected edges
$$
              (A,B,U),\quad(P,B,T),\quad(P,D,U)
$$
with outer triple $(A,D,T)$. Then (13) gives $\psi_D(A)=T$, since $\psi_B(P)=T$. The exceptional $o(N^3)$ pairs cost $o(n^3)$ actual triangles by the bound on lifts and uniqueness of the third actual edge for the specified orientation. Also $g_0(A,T)=-1$ apart from $o(n^3)$ errors, as the exceptional actual pairs in (4) cost at most $n$ triangles apiece. Thus almost every actual angle projects to a three-red intercalate once the blue arrow is included.

To ensure linearity, almost every negative block $A,T$ occurs at least once in these matchings. In fact almost all actual missing pairs $x,t$ have $n/4+o(n)$ triangles each and only $o(n^3)$ triangles were excluded. Thus only $o(n^2)$ such pairs have no successful use of (13). A typical negative block contains $(1-o(1))k^2$ missing pairs, by the total error in (4), proving the claim. The total capacity of the matchings is at most $(1+o(1))N^2$, and the prescribed red and distinct negative pairs account for $(1-o(1))N^2$ slots. Keep every prescribed red arrow and one arrow for each negative pair, deleting the remaining $o(N^2)$ entries. Deleting a blue position $A,D$ costs at most $O(k^2n)$ actual triangles by fixing the outer $x,b$ and varying the internal choice. We still have the three-red intercalate conclusion for all but $o(n^3)$ actual angles.

The resulting partial Latin extension on the three class sets, padded by isolated vertices if necessary, therefore has positive red density and $o(N^3)$ bad red angles, since each bad angle would account for $\Omega(k^3)$ failed actual lifts. This contradicts [angle completion §1](../angle-completion.md). The argument is uniform in the class sizes, even when $k\to\infty$.

## Scope

This rules out a fixed positive gap between all distinct projective classes of vanishing diameter under saturation. It does not construct such a gap for arbitrary cut-uniform signs. It also does not establish saturation without additional input. Neither the general half-density case nor the unrestricted BES problem follows.

