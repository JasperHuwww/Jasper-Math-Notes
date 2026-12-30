# A counterexample to QH, even with one-cell spectral mixing

[PROOF, local draft] This refutes Conjecture QH in [structure-randomness.md](structure-randomness.md), §4 and the proposed implication (U) ⇒ (H) in §6.4. The example is a full Latin square. It is not a counterexample to BES(7,4). The mechanism is an exact four-cell identity invisible to the row-column cut norm. It arose from the skew maps in [the negative example](negative-example.md).

## 1. Construction

Let $B$ be an order-$m$ Latin square with one-cell walk $A_B$ of norm $\rho_B=o(1)$ off constants, $m\to\infty$. A self-contained choice is given in §5. Choose an odd finite field $K$ with $|K|>m$, put $V=K^2$, $v=|V|$, and choose $m$ distinct nonzero scalars $\lambda_u$ indexed by the symbols of $B$. For the ordinary dot product let
$$
J(a_1,a_2)=(-a_2,a_1),\qquad M_u=\lambda_u J.
$$
Each $M_u$ is skew-adjoint and invertible, as is each difference $M_u-M_{u'}$ for distinct labels. On $n=mv$ rows and columns use the table
$$
L((x,a),(y,b))=(u,b-M_u a),\qquad u=B(x,y).
$$
A symbol $(u,s)$ fixes a matching $b=s+M_u a$ over its base matching, so $L$ is Latin. The same choice of the skew map for **all** cells of the base matching is crucial.

## 2. One-cell spectrum and (Q)

Let $T_u^B$ denote the involution of the base matching. For a fixed $u$, averaging the full cell move over $s$ gives the tensor product of $T_u^B$ and the orthogonal projection
$$
P_u F(a,b)=\mathbb E_{h\in V} F(a+h,b-M_u h).
$$
Indeed $a'=M_u^{-1}(b-s)=a+h$ and $b'=s+M_u a=b-M_u h$. The image of $P_u$ consists of functions of $b+M_u a$. For $u\ne u'$ the two linear forms $b+M_u a$ and $b+M_{u'}a$ are jointly uniform because the difference of the maps is invertible. Thus the images of $P_u$ on mean-zero functions are mutually orthogonal.

On functions constant in the internal coordinates the one-cell walk $A_L$ acts by $A_B$. On the orthogonal complement its norm is at most $1/m$ by orthogonality of both the inputs and the outputs of the summands. In particular
$$
\rho_L=\|A_L-\Pi_{\bf1}\|\le\max(\rho_B,1/m)=o(1).
$$
For real unit-bounded row, column and symbol tests centre the row test $f$, writing $f_0=f-\mathbb E f$. With normalized inner products and $H_z$ the matching of $z$,
$$
\mathbb E_z|\mathbb E_i f_0(i)g(H_z i)|^2
=\langle f_0\otimes g,A_L(f_0\otimes g)\rangle\le\rho_L.
$$
The mean term gives exactly the independent prediction by Latin bijectivity. Cauchy–Schwarz against the symbol test proves (Q) with parameter $\sqrt{\rho_L}$. For any fixed $K_0>1$ and fixed $\eta>0$ this implies $(U_{K_0,\eta})$ eventually.

## 3. A phase with zero defect on every counted rectangle

Fix any nontrivial additive character $\chi$ of $K$ and set $k((x,a),(y,b))=\chi(a\cdot b)$. Its normalized box fourth power is $1/v$ by orthogonality in $a-a'$ and $b-b'$. On every box whose antidiagonal letters coincide, write the internal antidiagonal cells as $(a,d),(a',b)$ so
$$
d=s+M_u a,\qquad b=s+M_u a'.
$$
Then
$$
a\cdot b+a'\cdot d-a\cdot d-a'\cdot b
=(a-a')\cdot M_u(a'-a)=0 .
$$
Consequently $n^{-3}N(k,\bar k,\bar k,k)=1$. This already disproves (C) by expansion into real and imaginary parts. For precision, both real parts and imaginary parts are real unit-bounded with normalized box fourth power at most $1/v$ by the Schatten-4 triangle inequality and conjugation symmetry. Their normalized cut norms are at most $v^{-1/4}$, by testing against two indicator vectors. At least one of the sixteen real multilinear terms has absolute normalized count at least $1/16$. By Lemma 2 in [Theorem Q](theorem-Q.md), its last real slot $f$ satisfies
$$
\|f\|_\square^4/n^4\le 1/v,\qquad \|f\|_G^8/n^6\ge16^{-8}.
$$
This contradicts QH with its stated real test convention. The complex form is even sharper: $k\circ T_{(u,s)}$ equals $\bar k$ times two one-coordinate phases, so every pairwise ratio has box fourth power $n^4$ and $\|k\|_G^8=n^6$.

## 4. Why the example still contains the desired boxes

Within a fixed quotient cell the matching equation is a group table up to relabelling. A dense subset of the full table is at least as dense in some such block. Relabel its columns by $z=-M_u^{-1}b$ and its symbols by $-M_u^{-1}s$, so the table becomes $a+z$. Its squares $(a,z),(a+t,z),(a,z+t),(a+t,z+t)$ have equal antidiagonal letters. For the families used here take the characteristic tending to infinity. Fix all but one prime-field coordinate of $a$ and $z$ by averaging. A dense slice contains such a square by the [finite multidimensional Szemerédi theorem, as stated on p. 4 here](https://arxiv.org/pdf/1603.00894#page=4), applied to the four corners of a unit square in the integer grid before reduction modulo the characteristic. This proves existence, with no assertion of a uniform global count by this argument.

## 5. Elementary mixing bases

Take the multiplication table of $G=\mathrm{SL}_2(\mathbb F_\ell)$ with $\ell$ an odd prime tending to infinity. Every nontrivial complex irreducible representation has dimension at least $(\ell-1)/2$. Indeed some upper unipotent acts nontrivially since its conjugates generate the group by elimination. A nontrivial weight of that additive subgroup therefore occurs, and conjugation by the diagonal torus produces $(\ell-1)/2$ distinct weights.

For the product table $T_s(x,y)=(sy^{-1},x^{-1}s)$. The two-step move is $(x,y)\mapsto(gx,y t^{-1}g t)$ with $g,t$ independent uniform in $G$. On irreducible pieces of the commuting left and right regular actions with dimensions $d_\pi,d_\sigma$, averaging the conjugate over $t$ gives the central scalar $\chi_\sigma(g)/d_\sigma$, up to dualizing the representation according to the pullback convention. Averaging over $g$ and using Schur orthogonality gives zero or $1/(d_\pi d_\sigma)$, with nonzero only for paired irreducibles. The trivial-trivial piece is constants. Thus $\rho_B\le 2/(\ell-1)$. This establishes the required base family independently of any of the new algebraic-geometric drafts.

## Implication for the general problem

One-cell mixing does not remove all genuine four-slot phases. The example suggests examining functions with zero alternating sum on matched rectangles, or approximate versions, **before** trying to deduce a counting lemma from a one-cell pseudorandomness estimate. The four-slot estimate here fails with arbitrary signs. A positive recurrence estimate for a single dense set is a different question.

## 6. Uniform definability and the exact group-piece alternative

[PROOF] The higher-dimensional version of DQH in [§8](structure-randomness.md) also fails if a group piece means agreement on a positive proportion of cells after injective coordinate relabellings into **any** group. The same proof applies to agreement after discarding a vanishing fraction of those cells. No meaning involving a multivalued or approximate group correspondence is assumed.

Take the base of §5 over $\mathbb F_\ell$, so $m=\ell(\ell^2-1)$. Inject its four matrix entries by a linear encoding $u\mapsto e(u)$ into $K_0=\mathbb F_{\ell^4}$ using an $\mathbb F_\ell$ basis. In a degree-three extension $K/K_0$ choose $\tau$ of degree three and take
$$
\lambda_u=1+\tau e(u).
$$
All scalars are nonzero and distinct. Equality $\lambda_u\lambda_v=\lambda_w\lambda_z$ forces equality of the unordered pairs by comparing the coefficients of $1,\tau,\tau^2$ and taking the roots of the resulting quadratic. These squares have bounded formula complexity over $\mathbb F_\ell$ with field parameters: represent the two extensions by coordinates and finitely many structure constants, and use only fixed-degree matrix and field operations. The underlying row dimension is $3+2\cdot12=27$. This statement does not concern one-dimensional hosts.

Let $O$ count ordered pairs of rectangles whose four corresponding full symbols agree. Even degenerate rectangles are included. There are at most $m^5$ pairs of base rectangles with that property on the base symbols: choose a first rectangle and the first row of the second, after which three entries determine the rest. Write $u_{ij}$ for the four base symbols. Choose the first four internal coordinates freely ($v^4$ choices). The differences between second and first coordinates must satisfy
$$
\Delta b_j=M_{u_{ij}}\Delta a_i,\qquad i,j\in\{1,2\}.
$$
Unless $\lambda_{u_{11}}\lambda_{u_{22}}=\lambda_{u_{12}}\lambda_{u_{21}}$, only the zero solution is possible. In the exceptional case there are $v$ choices, and by the unordered-pair property the first base rectangle repeats a row or column. There are at most $2m^4$ such base pairs. Hence
$$
O\le m^5v^4+2m^4v^5=o(n^5).
$$
In a subset of density $\delta$ admitting an injective group labelling there are at least $\delta^4 n^4$ ordered full rectangles by two Cauchy–Schwarz inequalities. Their three first symbols determine the fourth by the group rule $g_{22}=g_{21}g_{11}^{-1}g_{12}$ in the relabelled group. A further Cauchy–Schwarz over at most $n^3$ triples gives $O\ge\delta^8 n^5$. Thus no positive-density exact group piece exists, even without requiring definability of its maps. A uniformly bounded multiplicity in each of the relabellings can also be handled by first choosing one representative independently per label in each part, retaining a positive fraction in expectation.

## 7. All orientations can fail at once

[PROOF] Take the coordinatewise product of the example and its two cyclic parastrophes, treating each of the three original parts once as symbol part. Each parastrophe satisfies (Q) by symmetry. For a product of a fixed number of tables, replace the three coordinates of one factor at a time by independent uniforms, conditioning on the other factors. This bounds the new cut error by the sum of the factor errors. In each orientation lift the bad four-slot tests from the factor which is in the original orientation (or its row-column transpose). Their normalized cut and box bounds are unchanged, and the normalized counts are unchanged by independence of quotient boxes. This gives simultaneous failure of (C) and (H) in all three orientations. Interchanging rows and columns also preserves the real obstruction.

The product still has no dense exact group piece: the rectangle-pair count factors, the original factor contributes $o(n^5)$, and each other order-$n$ Latin square contributes at most $n^5$. Its formula complexity remains bounded. A dense subset can still be restricted by fixing all other factor cells and then using §4.

## 8. A built-in symbol version of the obstruction

One can make a real bad test depend on the symbol alone. Over a fixed odd prime field $\mathbb F_p$ with $K$ an extension choose $\langle a,b\rangle=\operatorname{Tr}_{K/\mathbb F_p}(a\cdot b)$. Add row and column coordinates $r,i\in\mathbb F_p$ and output a third symbol coordinate
$$
t=i-r+\langle a,b\rangle.
$$
This is Latin by solving the old coordinates first. Now the two diagonal values of $t$ sum to twice its common antidiagonal value. For the real function $k=1_{\{t=0\}}-1/p$, every two moves whose last symbol labels agree give identical pullbacks of $k$. This occurs for a fraction $1/p$ of pairs of symbols. The normalized G eighth power is at least $(1/p)((p-1)/p^2)^4$, since the box norm of the squared pullback is at least its mean. Yet (Q) below makes $k$ cut-small and box-small. The same construction allows base tables independent of the characteristic of $K$.

To check one-cell mixing, average the move over the last label first. On the old variables it gives the original walk. On functions with a frequency in $(r,i)$ it kills all except equal frequencies, i.e. functions of $r+i$. For common nonzero frequency $\chi$ the remaining internal operator for fixed $u$ is
$$
B_u F(a,b)=\mathbb E_h \chi(\langle h,b-M_u a\rangle)F(a+h,b-M_u h).
$$
Indeed $r'=i-t+\langle a+h,b\rangle$ and $i'=t+r-\langle a,b-M_u h\rangle$. Squaring and grouping the two increments by their sum $g$ introduces the extra phase $\chi(-2\langle g,M_u h\rangle)$. Orthogonality in $h$ kills $g\ne0$, giving $B_u^2=v^{-1}I$. The operator is self-adjoint by reversing $h$, so its norm is $v^{-1/2}$. Averaging with the base permutations gives norm at most $v^{-1/2}$ on these modes. Thus (Q) still holds. This variant clarifies why testing only unary symbol phases cannot repair QH.

## 9. Simultaneous negative tails with triple cut uniformity

[PROOF] The symbol construction gives a shorter and stronger variant of [negative-example.md](negative-example.md). Take $p=7$ and the label set $D=\{0,1,3\}$, of relative size $\alpha=3/7$. Denote the order in §8 by $N=mpv$. Retain exactly the symbols with $t\in D$, **deleting** all other symbol vertices. This gives a rectangular partial square with sides $N,N,\alpha N$, and $\alpha N^2$ edges. In the probability space of a uniform edge, all three vertex marginals are uniform on the respective parts. The triple discrepancy against independent coordinates is $o(1)$ for bounded product tests: extend the symbol test by zero and divide (Q) for the full square by the fixed number $\alpha$.

The $RS$ and $CS$ shadows are complete, while $RC$ has density $\alpha$. Fix two rows with distinct vector coordinates $a,a'$. Every retained symbol is a common neighbour. Conditional on $u,t$, the two cross labels are $t+z,t-z$, where
$$
z=r'-r+\langle a-a',s\rangle+\langle a,M_u a'\rangle.
$$
This is uniform in $\mathbb F_7$ as $s$ varies, by nondegeneracy of the trace form. Hence either single cross survives with probability $\alpha$ and both survive with probability $1/7$, since $D$ has no nonconstant three-term progression. For two columns with distinct $b,b'$, the same argument applies with $a=M_u^{-1}(b-s)$, $a'=M_u^{-1}(b'-s)$: the cross shift $i'-i+\langle M_u^{-1}(b-s),b'-b\rangle$ is uniform. Exceptions have proportion $1/v$. Relative to $\alpha^2$, the two-cross ratio is therefore $7/9$. In the other two shadows both crosses are automatic.

Now take the product of the three cyclic rotations of this **partial** system. All parts have size $n=\alpha N^3$, with density $\kappa=\alpha$. It inherits triple cut uniformity relative to its uniform edge measure by the same telescoping as §7. All three shadows have constant degree $\kappa n$ and density $\kappa$. Common-neighbour counts of each shadow are $(\kappa^2+o(1))n$ on almost all pairs, either by cut uniformity or directly by the two independent scalar tests on $RC$ and the complete projections. Given a pair of rows in any orientation, common neighbours are a product set. The only nontrivial cross tests are in the factor with $RC$ (or $CR$) as the tested shadow, and independent sampling there is exactly as above. Thus the boxed density on almost every ordered row pair, in **all six orientations**, is $(7/9+o(1))\kappa^4$, normalized by $n$. Expanding the centred kernel and truncating as in §5 of the negative example gives
$$
n^{-2}\sum_{a,b}\big|K_{d_n}(a,b)+(2/9)\kappa^4\big|\to0
$$
for any sufficiently slowly diverging cutoff. The example has a positive density of boxes despite a persistent negative sign everywhere at macroscopic scales.

**Why conditioning still matters.** Restricting to one last label per factor preserves a positive proportion of edges, but now the nontrivial cross ratio becomes $(1/7)/(1/7)^2=7$. Thus one-coordinate refinements on the **third** part, followed by recomputing the two-variable incidence matrix, can reverse the sign. This is different from restricting the tested rows of a fixed matrix. It motivates studying the simultaneous obstruction under all such refinements.
