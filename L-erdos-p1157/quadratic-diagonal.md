# Quadratic changes on the matched diagonal

[PROOF, provisional hand proof] This is a transfer lemma for the seven-factor test of [quadratic fibres](quadratic-fibres.md). Its finite-dimensional input is [compact diagonal §§6–7](compact-diagonal.md). All denominators on restrictions are the full sizes.

## 1. Statement

Use the partial bijections $P_z:X_z\to Y_z$ of compact diagonal §1, with disjoint graphs, both incidence cuts tending to constant $a>0$, and names on $X,Y$ uniform up to $o(1)$ in total variation on the same varying binary space. Assume
$$
                   \overline{P_z u}=\bar u+s_z                   \tag{1}
$$
on the entire matching. Use the same limiting spaces as in quadratic fibres. Fix countably many bounded real row functions $h\in\mathcal L_R$ and column functions $h'\in\mathcal L_C$ of modulus at most one with their expansions (1) there. Use $g,g'$ for the tests (6) there evaluated at zero, with bounded physical representatives.

Select a typical pivot sequence as specified in §2. Write $y=P_z x,v=P_z u$. For any one of these pairs, restrict $x$ to an arbitrary unary set $A\subseteq X_z$, allowing every active $u$. Let
$$
    \gamma(x,u)=\theta(u)(-1)^{q_x(\lambda_1(x)(\bar u),\ldots,
                                               \lambda_b(x)(\bar u))}
$$
with binary quadratic $q_x$, any unary sign $\theta$, arbitrary maps to frequencies and $b$ fixed. All these choices may depend on the pivot sequence. Then
$$
   h(x,v)=\gamma(x,u)h'(u,y)\text{ in restricted mean}
   \quad\Longrightarrow\quad
   g(x,y)=\gamma(x,x)g'(x,y)\text{ in restricted diagonal mean}. \tag{2}
$$
The means concern absolute differences. No extension of the $L^2$ equality itself to the diagonal is asserted.

## 2. Selecting pivots

For each finite vector of the listed compact coefficients, also allowing zero coordinates, require the row-restricted typical-pivot assertion of compact diagonal §§6–7. Rescale both vectors by the same dimension-dependent constant if needed. This is a countable list. It works for every fixed finite type budget and every orthogonal change depending only on the two types. The vector proof there applies on a row restriction because the two first indices used in the distance comparison are in that restriction.

For each listed $h$, fix its raw finite partial Walsh sums $H_L(t)$ from quadratic fibres (5). For a finite board implement the required relation decisions for this finite list by representatives of the unary sets (4) there. On a vanishing fraction of indices the decisions might not define a linear relation space, in which case use the zero space. Define $g_L$ by the finite test after clipping $H_L$ to $[-1,1]$. Require, on the selected diagonal, along an increasing sequence of cutoffs tending to infinity after the order limit,
$$
 \begin{split}
 &\sum_{a>L}\mathbb E_{\rm diag}|c_a(x,y)|^2\longrightarrow0,\\
 &\mathbb E_{\rm diag}\left(|g-g_L|+
                  \int (|H_L(t)|-1)_+^2\,dt\right)\longrightarrow0. \tag{3}
 \end{split}
$$
Here the sum in the first line is taken in the limit over finite indices. Require the corresponding conditions for $h'$.

These requirements are available inside any prescribed positive-density pivot sets. The pivot averages of the costs in the second line are at most the full product averages by disjointness. Those tend to zero by quadratic fibres §§4–5. For the first line take a representative of the $L^1$ sum of the nonnegative coefficient squares. Require small diagonal means for the positive parts of this representative minus each selected prefix, along a sufficiently fast subsequence as in the second line. Every finite partial sum is bounded by the representative up to vanishing product $L^1$ error, whose positive excess can be required to vanish on the diagonal as well. This gives the first line, including finiteness of the series. Use summable exceptional fractions, Markov and the finite initial list procedure of compact diagonal §6. All ordinary conditions of vanishing mean in the pivot can be imposed simultaneously for any prescribed countable list.

At this pivot, use the limiting law of the countably many diagonal variables. Then the raw sums give a square-integrable series on the auxiliary functionals for almost every active $x$. Distinct supported frequencies remain distinct modulo levels since this assertion is unary. By (3) the limiting function is bounded by one almost everywhere, and $g(x,y)$ is its dual at zero almost surely by (7) of quadratic fibres. The same holds for the column expansion. These assertions persist after adding countably many new variables to the limiting law. In particular they hold on any further selected unary piece.

## 3. Comparing coefficient vectors off the diagonal

At the chosen pivot transfer all frequencies of both expansions to maps of $x$ acting on $\bar u$. For a row term of frequency $\alpha(x)$ there is the scalar $\chi_{\alpha(x)}(s_z)$ from (1). For a column term the map is $\beta(P_z x)$. Include the $b$ new maps in the same list. Apply the level rule (4) of quadratic fibres to the combined list on $A$. The relations already imposed on each of the two separate lists restrict unchanged. Indeed positive levels restricted to a set either remain positive or disappear there, and every new positive restricted level was positive globally. Partial bijectivity gives this also on the column list.

For almost every $x$ let $L$ be the subspace generated by the $b$ new maps modulo levels. It has at most $2^b$ members. Group all frequencies by cosets of $L$. It suffices to compare one coset at a time, named by any of the countably many row or column indices meeting it. On a countable partition of the current unary domain, the following data can be fixed for that coset.

* Choose basis generators $\ell_1,\ldots,\ell_d$ of $L$ among the $b$ maps, and a representative $\alpha_0$ of the coset. Each new map is a fixed binary linear combination of the basis plus one fixed frequency. Each supported row or column term in the coset is of the form
$$
                \alpha_0(x)+\sum_j a_j\ell_j(x)+\nu
                 \qquad(a\in\mathbb F_2^d)                       \tag{4}
$$
with a fixed frequency $\nu$ for that term.
* At each $a$ there is at most one term on each side, since different simultaneous terms on a single side are inequivalent modulo levels. Fix those finite index lists, allowing missing terms. The two sides can have different lists.

This partition exists by the countably many equality sets of the level rule. For each of the finitely many required fixed differences pass to its individual positive levels. Absence of a term is a countable intersection. Representatives on each piece may be taken to satisfy the finitely many specified frequency equalities literally and the specified active supports. Null exceptional indices are harmless on the diagonal. No requirement about simultaneous literal absences in an infinite list is used.

On such a piece use formal bits $t_j$ for $\ell_j(x)(\bar u)$. Discard the common character $\chi_{\alpha_0(x)}(\bar u)$ of the coset. Its two coefficient vectors indexed by $a$ are the respective compact kernels, zero for missing entries, times the signs $\chi_\nu(\bar u)$ and on the row side also the shift signs above. The new multiplier is a function
$$
                         \gamma_{x,u}(t)
$$
of those $d$ formal bits, with coefficients depending on $x,u$ only through finitely many separate types. It is the unary sign times a quadratic sign, using the fixed differences for the new maps. Multiplication by it is orthogonal on Walsh coefficients. Absorb the height-one signs on the two coefficient vectors by diagonal orthogonal matrices. Thus the raw compact vectors $c,d'$ satisfy
$$
                    c(x,P_z u)=O(x,u)d'(u,P_z x)                 \tag{5}
$$
in the restricted active product mean, with $O$ orthogonal of bounded type. To see the coefficient equality, in the premise of (2) multiply by each representative character of (4) with $\nu=0$ and project onto compact kernels in $(x,u)$. Frequencies outside the coset contribute zero, even after multiplication by the new Walsh polynomial, by quadratic fibres §2. An active cutoff in $u$ is a compact multiplier. The other coordinates inside the coset are orthogonal by the same argument. Separate partial permutation substitutions are contractions with full denominators, so one may pass through the expansions by $L^2$ convergence. The resulting equalities are exactly (5). The two types in the diagonal lemma may be combined into one common refinement, extending signs outside the piece arbitrarily.

## 4. Evaluating the test

Apply the compact diagonal lemma to (5). On the matched diagonal the same coefficient identity holds almost surely in the limiting law. Use the **actual** values of each fixed character, shift, type and quadratic sign there. For each functional $t$ on the combined frequency space, translate each bit $\lambda(x)(\bar x)$ by $t([\lambda])$, where brackets denote its class modulo levels. The fixed differences in (4) are unaffected. Undoing the Walsh transform in (5) now gives for this coset the row series equal to the column series times
$$
         \widetilde\gamma_x(t)=\theta(x)
            (-1)^{q_x((\lambda_j(x)(\bar x)+t([\lambda_j]))_{j=1}^b)}.
$$
Indeed the representative character of the coset, including its extra sign from $t$, is the same on both sides. The row shift signs give exactly the evaluations at $\bar y$ by (1).

This is a countable set of almost sure assertions, one per named coset and piece. Include their variables and finite decisions in the joint limiting law. Each coset can be counted once by its first active index. The diagonal expansions are square summable by (3). Multiplication by the sign is an isometry preserving each coset of frequencies. Hence the full equality holds in $L^2(dt)$ at almost every selected diagonal point. We have not rearranged a pointwise sum at $t=0$.

Finally apply (8) of quadratic fibres to this equality and evaluate the continuous dual at zero. Its multiplier is $\widetilde\gamma_x(0)=\gamma(x,x)$. The diagonal identifications following (3) give (2).
