# Four-position same-set hitting, independent audit

I checked [the proposed deduction](../../literature/round5/01-four-positions.md) including the lifting argument and the two separate complex perturbations. I found no gap. In particular **the four-slot count at fixed positive density follows in bounded Latin products in a specified orientation**. The argument for unordered Steiner blocks is given in §6 below. This is a local mathematical assessment of a new deduction from the cited papers. It does not certify publication priority or the results beyond their stated hypotheses.

## 1. Statement and reduction

Let \(E\subseteq\Omega^4\) be the support of a finite probability law \(\mu\) whose four marginal distributions coincide with \(\pi\). Discard unused letters. Assume \((a,a,a,a)\in E\) for every letter. If \(X_i\) is the word in slot \(i\) of \(n\) independent columns from \(\mu\), then for every \(\delta>0\) there is a constant \(c(\mu,\delta)>0\) such that
\[
   \pi^{\otimes n}(A)\ge\delta
   \quad\Longrightarrow\quad
   \Pr(X_1,X_2,X_3,X_4\in A)\ge c(\mu,\delta).
\]
This includes arity four of [Hązła, Conjecture 4](https://arxiv.org/pdf/1811.09947#page=3). It also covers unequal atom weights. Necessity of diagonal support follows by testing one letter at length one. I use [Costa v2](https://arxiv.org/pdf/2612.39308v2#page=6) for the analytical method and [Belhia v1](https://hexagonmath.org/pdf/2612.06077v1#page=3) for the four-map lifting. Costa's stated main theorem concerns three positions.

Write \(\Delta\) for the common-letter law, \(\lambda=\mu-\Delta\), and \(\nu_z=\Delta+z\lambda\). If \(\lambda=0\) take \(c=\delta\). Otherwise some \(b>1\) works so that every \(\nu_t\), \(0<t<b\), is strictly positive on \(E\). This only requires a minimum over the finitely many decreasing diagonal entries. The direction \(\lambda\) has every letter margin zero.

## 2. Audit of the algebraic input

For the four maps \(x_i:E\to\Omega\) let \(K\) be the kernel over the integers of their stacked incidence matrices. Let \(O_s\) be the exponent vectors of words whose images in the four free groups lie in \(\gamma_{s+1}\), the lower central series. Write \(O\) when the four images must be identities. The needed statement is \(\operatorname{span}_{\mathbb R} O=\ker_{\mathbb R} M\), where \(M\) is the stacked matrix.

For \(v\in K\) take any word \(w\) with exponent vector \(v\). In each projection the word belongs to \(\gamma_2\). Send each generator to its square by an endomorphism \(\phi\) of the clause group, compatible with the same operation on each letter group. It multiplies \(\gamma_2/\gamma_3\) by four by commutator bilinearity. Thus \(w^4\phi(w)^{-1}\) projects into \(\gamma_3\) and has vector \(2v\). This verifies \(2K\subseteq O_2\) by a different word from the reversal construction. [Belhia, Theorem 2, pp. 3–5](https://hexagonmath.org/pdf/2612.06077v1#page=3) gives \(O_2=O\). Rational elimination now proves the required real span. There is no need to divide a word by two.

I checked the following steps of that theorem because a class-two calculation alone does not give free cancellation.

* Split by the full join of letter identifications. Different components have disjoint letter sets at each player, so one may erase and concatenate. For a disconnected triple join choose clauses \(e,f\) in different triple components with a common fourth letter. After identification, lift a generator \(z\) in the component of \(e\) by \(fe^{-1}z\), retaining other generators. This is well-defined at the identified class and on each of the three letter sets, since component membership is determined by any of their letters. The prefix disappears at the fourth player. Its total exponent correction vanishes by a margin sum over that component. The induction reaches connected triple joins even if clauses with the same projections remain separately labelled.
* Erase one clause \(o\) and its four letters to obtain pointed free groups \(D,F_i\) with kernels \(R_i\) of their projections. Returning by \(e\mapsto eo^{-1}\) restores the erased count since the total is zero. Quotients by products of kernels are free on join classes other than the base class. For two projections the joint image is a fibre product over the common free quotient. With sections \(s_i\) and common image \(t\), a compatible pair \((a,b)\) factors as \((a,s_2t)(s_1t,s_2t)^{-1}(s_1t,b)\). Each factor is the homomorphic image of an element of the same lower central term. Hence the pair lifts at that term.
* After clearing two projections at \(\gamma_3\), the third lies in \(A\cap B\cap\gamma_3 F\) with \(A,B\) normal, \(AB=F\) and both quotients free. Kill \([[F,A],B][A,[F,B]]\). In the resulting quotient the cross commutator is central. Free sections inside \(A,B\) for the quotients by \(B,A\) generate the respective subgroups up to \(A\cap B\). This intersection centralizes both derived subgroups. Triple commutators therefore reduce to the two section subgroups, detected separately by the projections. This proves the claimed description of the intersection, whose generators lift without changing the first two projections.
* For the last projection the three normal images \(A,B,C\) have every pair product equal to \(F\). Kill the product \(J\) of the three cyclic permutations of \([[A,B],C]\). The third lower central group now factors into \([F,[B,C]]\) and its two cyclic counterparts. Modulo \(A\) only the first can remain. The key injectivity check for this first factor uses lifts of a signed free basis of \(F/A\) into \(B,C\). In a nested commutator of length at least three with both colours present, changing a lift changes nothing. A bracket involving all three normal groups vanishes. For a sole \(B\) entry the extra factor lies in \(A\cap B\), whose bracket with \(C\) is central because it centralizes \(A\) and \(B\), and whose bracket with \([C,C]\) vanishes. A single colour switch preserving mixedness leaves both colours among the unchanged entries, so the value is independent of the colouring by connectivity of the mixed assignments.
* These mixed commutators generate \([F,[B,C]]\). Their subgroup is normal because \(A\) centralizes them and conjugating by a basis lift adds another such bracket. Modulo them \([B,C]\) is central, including the intersection factors just checked. In a product in the kernel of projection, choose one basis letter \(z\). Use a section lifting \(z\) to \(C\) and the other letters to \(B\). Every term using \(z\) and another letter is fixed by section after projection, by independence of lifts. Terms using only \(z\) are trivial by choosing identical underlying lifts in the innermost pair. Conjugates are fixed too since the terms centralize \(A\). Move all these factors to the front. Erasing \(z\) after projection leaves a kernel relation on fewer letters. Induction removes the latter, and the section detects the front product. This proves injectivity. Cyclically the remaining two factors are detected as well. Each factor of \(J\) can be lifted by lifting its three entries from the three earlier kernels, so the correction lies in all three and has zero counts.

This validates the point where disconnected pair supports could have broken the application. Pairwise connectivity is unnecessary at four.

## 3. Uniform perturbation, including the number of maps

The precise consequence of [Costa, Lemma 3.1 and Proposition 3.2](https://arxiv.org/pdf/2612.39308v2#page=6) used here is that on a connected open \(U\) containing \((0,b)\),
\[
 \left|\sum_{e\in E^n}\nu_z^{\otimes n}(e)
                 \prod_{i=1}^{4} f_i(x_i(e))\right|\le 1
 \quad(z\in U,\ n\ge0,\ |f_i|\le1).
 \tag{1}
\]
Each \(x_i\) acts componentwise. The set \(U\) is independent of all the tests and lengths. It need not contain zero.

I checked the proof for arbitrary finite numbers of maps, including the increase in that number during induction. For a signed cancelling word of fixed length use the lexicographically largest prefix reduction-length sequence over all maps. Collect the maximizers in one map \(u\). They share the same stack pairing. Write \(\tau(l)\) for the earlier index in the pair of \(l\). The signed list \((e_l,e_{\tau(l)})\) has row sums given by the original exponent vector, zero column sums, and support on equal \(u\)-fibres. For a remaining map both component words cancel, the second by the noncrossing pairing. At the first disagreement with the maximum the remaining map pops while the maximum pushes. Up through this step the two new words agree with each other, and both are already strictly earlier than the maximum. Transposition just exchanges them. Thus induction terminates at the same fixed word length even though maps are duplicated.

For a positive law \(\nu\), the base matrix on each \(u\)-fibre is half the diagonal law plus half the conditional independent-pair law. It is positive entrywise on this support with least eigenvalue at least \(\min_e\nu(e)/2\). Perturb by \(z\) times the signed list matrix plus its adjoint perturbation. For sufficiently small radius, uniform on compact positive laws, it remains positive definite, with prescribed row sums. Its tensor power applied to a fibre-constant test multiplies that test by the product of those row sums. The squared norm of the fibre-constant test in this inner product is at most one by the unchanged fibre weights. Cauchy leaves the quadratic form on the remaining tests and their conjugates, which is exactly the doubled-map problem above.

The simultaneous perturbation of a list and its transpose, and of a basis for the real kernel, uses the annulus lemma. On \(1/2\le |w|\le 2\) interpolate a target scalar \(z\) at \(w=i\) by
\(\operatorname{Re}z+\operatorname{Im}z\,(w+a^2/w)/(1-a^2)\).
It is real on radius \(a\), bounded by \(5|z|\) there and throughout the annulus for \(a=1/2,2\). Put the first direction on one real boundary and all the rest on the other. The real parts may be absorbed into a compact thickening of the original laws. The maximum principle and induction give uniform simultaneous radii. All lifting directions have zero total sign by a margin sum. Take the union of the resulting small discs about each \(\nu_t\) along \(\lambda\) in the parameter plane. Each disc meets the interval, giving (1).

## 4. A nonzero analytic limit and two pinned parameters

Suppose the conclusion fails along \(A_j,n_j\). Write \(H_j(z)\) for the expression in (1) with all four tests equal to \(1_{A_j}\). By normal families pass to a locally uniform holomorphic limit \(H\) with \(H(1)=0\).

Take \(m\ge2\) from [density Hales–Jewett, Theorem 1.4](https://arxiv.org/pdf/0910.3926v2#page=2) at alphabet size four and density \(\delta/2\). Independently in each destination column draw \(Y\sim\mu\) and a uniform coordinate \(J\in[m]\), sending \(v\in[4]^m\) in that column to \(Y_{v_J}\). A fixed word has the required product marginal. The pullback has density at least \(\delta/2\) with probability at least \(\delta/2\). On any fixed line with \(k\) variable positions the four image words have column law \(\nu_{k/m}\). Summing over the finitely many lines proves \(H\not\equiv0\), without conditioning on a line selected by the map. Its zero at one therefore has finite order \(d\), with \(H(s)\asymp|s-1|^d\) on a small real interval. Nonnegativity on both sides also forces \(d\) even.

Assign each destination column independently and uniformly to one of four blocks. In a column assigned to \(r\) sample its slot \(r\) from \(\pi\) as a pin. Given all these data, independently sample the arrays in each block using \(\nu_w\) conditioned on that block's pins. These arrays are the four vertices. The event that row \(r\) belongs to \(A_j\) is a test of the other three vertices alone. Let \(W\) be the product of these four face indicators. Write \(P_r(v)\) for its conditional average over vertex \(r\) using parameter \(v\). Then
\[
  \mathbb E_w W=H_j(w),\qquad
  \mathbb E_w P_r(v)=H_j((3w+v)/4).
\]
The second identity averages the independent block assignments too. At a fixed partition the columns generally have different laws.

Fix \(r\) and real \(s,u\) near one. Set \(J_j(w,u)=\mathbb E_w[P_r(s)P_r(u)]\) with \(s\) held fixed. The following two separate holomorphic bounds suffice. No joint complex estimate is needed.

1. To vary \(w\), freeze the partition, the pins in block \(r\), and the two independent conditional completions there at \(s,u\). The pins elsewhere are averaged out. In each remaining row test multiply its evaluations with the two frozen completions. This is exactly four bounded row tests on the outside coordinates, so (1) bounds the modulus by one.
2. To vary \(v\) in \(J_j(s,v)\), freeze the partition and all outside arrays at \(s\). The first conditional expectation is a bounded function \(g\) of the pin word on block \(r\). The second conditional completion has denominators \(\prod\pi(\text{pin})\), independent of \(v\). Summing over pins cancels them. The factor \(g\) depends on exactly the \(r\)th row of the remaining block and can be multiplied into that test. Apply (1) on the inside coordinates. This works even if either block is empty.

For real \(w\), \(0\le J_j(w,u)\le H_j((3w+t)/4)\) for each \(t=s,u\). At **distinct** \(s,u\), every subsequential holomorphic limit in \(w\) has zeros of order at least \(d\) at both \(w_t=(4-t)/3\) by this real bound. On a fixed circle of radius \(R\) about one in \(U\), both zeros are inside radius \(R/2\) for the chosen small interval. Divide by the two degree-\(d\) factors and use the maximum principle. In a subsequence realizing the limsup at \(w=s\) this gives
\[
 \limsup_j J_j(s,u)\le (2/R)^{2d}|s-w_s|^d |s-w_u|^d .
\]
The second holomorphic bound and Cauchy's estimate imply \(|J_j(s,u)-J_j(s,s)|\le C|s-u|\) uniformly. Only now let \(u\to s\), obtaining
\[
 \limsup_j \mathbb E_s P_r(s)^2\le C_1 H(s)^2 .
\]
The constant works for \(s\) throughout a fixed punctured interval and for all four faces. Coalescing the parameters before forming the two zeros would lose an entire power of \(H(s)\).

## 5. Removal and order of limits

[Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) applies with four parts and four triples. For rational vertex weights replace each vertex by proportional clones, apply the unweighted statement with per-face budget \(\epsilon/4\), then choose one clone per original vertex independently, once for all faces. Any surviving original tetrahedron would give a surviving clone tetrahedron. Expected total deleted face mass is at most \(\epsilon\). Approximate real positive weights by rational ones with slack in the density threshold. On a fixed finite instance a constant deletion choice recurs on a subsequence, so the same budget holds in the limit. The threshold is independent of the number and weights of vertices.

In each environment with conditional tetrahedron density at most this threshold \(\eta\), use such deletions. Otherwise delete all faces. The latter environments have probability at most \(H_j(s)/\eta\). Each deleted face event \(R_r\) is independent of vertex \(r\) conditional on the environment and the other vertices. Hence
\[
 H_j(s)^2\le\left(\sum_r\mathbb E_s 1_{R_r}P_r(s)\right)^2
 \le\left(\epsilon+4H_j(s)/\eta\right)\sum_r\mathbb E_s P_r(s)^2 .
\]
First fix \(\epsilon,\eta\) and \(s\ne1\). Take \(j\to\infty\), divide by \(H(s)^2>0\), and then send \(s\to1\). This gives \(1\le4C_1\epsilon\) for arbitrarily small \(\epsilon\), a contradiction. This completes the local proof using the named external inputs.

## 6. Host transfer and a uniformity extension

In a factor of order \(m\) choose independent uniform \(x,u,y\) and solve \(L(x,v)=L(u,y)\). Each of the four cells has the uniform marginal by Latin bijectivity. All four equal any prescribed cell with probability \(m^{-3}\). For \(m\le b\) there are finitely many labelled laws, including the three choices of pivot. Sample their independent product in each column and project to the desired factor there. The common diagonal is positive on the source alphabet. Pulling a dense set back preserves its density. Thus the bound depends only on \(b,\delta\), uniformly over all lists and lengths, in each chosen orientation.

At product order \(N\) there are \(N^3\) ordered experiments. Equal rows cost \(N^2\), and all other experiments have four different cells on at most seven vertices. There are at most \(4!\) cell orderings per final set. In a product Steiner system orient every marked unordered block in all six ways. A fraction \(\delta\) of the blocks gives cell density \(\delta(1-1/N)\). Since every hit is off-diagonal, coincident rows aside, the two row and two column vertices are four different points. If any three belonged to one block, the subtable on that block would be closed under all three determining operations, forcing the fourth into it by the matching equation. Thus no three do. No cell output can be among the other inputs. The four unordered blocks are distinct, and the description multiplicity is at most \(4!6^4\). This also avoids a need for simultaneous independence of the other row and column conditional on one slot.

**Additional consequence.** Allow the column laws to vary over arbitrary alphabets of size at most \(B\) with common marginal within each column and a uniform bound \(\mu_i(a,a,a,a)\ge t\pi_i(a)\) for fixed \(t>0\). The conclusion still holds with \(c(B,t,\delta)>0\). Use the [finite-source construction](../../ramsey/dense-fillings.md) with a fixed \(0<t_0<\min(t,1)\). After padding letters, each \((\mu_i-t_0\Delta_i)/(1-t_0)\) belongs to the same finite equal-marginal polytope. Decompose into its finitely many extreme points \(\rho_j\). Restoring the diagonal yields the same convex mixture of \((1-t_0)\rho_j+t_0\operatorname{diag}(\pi_{\rho_j})\). Sample the mixture index independently per column and use the product of these finitely many restored laws as common source. Conditional pullback density has mean at least \(\delta\). It exceeds or equals \(\delta/2\) with probability at least \(\delta/(2-\delta)\), so the common source bound applies. No such uniformity was inferred for growing alphabets or vanishing diagonal ratios.

The bounded-factor result supplies cubic counts at all fixed positive densities, hence for a largest class of a fixed palette. It does not give a four-hit theorem for unrestricted Latin tables or arbitrary Steiner systems, or the general BES problem.
