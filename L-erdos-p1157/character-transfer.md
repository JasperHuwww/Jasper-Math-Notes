# A finite character criterion for additive lifts of Latin squares

[PROOF, provisional] This abstracts the walk argument of [rational translations](rational-translations.md). It makes no field assumption on the base or the internal finite abelian group. The structural hypothesis in (2) below must still be verified. No bound on the number, order or ranks of the characters is needed.

**Different criterion.** [Letter profiles](letter-profiles.md) allows many intermediate biases under a doubled unweighted assumption and a three-vertex discrepancy bound on the centred phases. Its §6 separates this criterion from the implication in (2) here.

## 1. Base and tests

Take a Latin base $B:X\times Y\to S$ of order $m\to\infty$ with matchings $H_s$. Use uniform probability. Suppose there are pair and triple domains $X_t\subset X^t$, $Y_t\subset Y^t$ for $t=2,3$ of proportion $1-o(1)$ taken bijectively to one another by each $H_s^{\otimes t}$. We may take the pair domains symmetric under exchange. Assume the three following properties.

* The ordinary simultaneous crossing on base rectangles has norm $o(1)$ off constants on a common invariant set $\mathcal U$ of proportion $1-o(1)$. The crossing sends the two rows to their columns under $H_s$ and the two columns to their rows under $H_s^{-1}$.
* On the pair and triple domains the average of the simultaneous matchings has second singular value bounded away from one.
* The base has (Q), i.e. discrepancy $o(1)$ against three bounded single-vertex functions. This follows already from the first condition by the one-cell test as in [all scalar assignments §2](all-scalar-assignments.md).

For an arbitrary finite abelian group $A$ and offsets $b(x,y)\in A$ consider
$$
      ((x,u),(y,v))\mapsto(B(x,y),v-u-b(x,y)).                    \tag{1}
$$
For $\xi\in\widehat A$ put $a_\xi(x,y)=\xi(b(x,y))$ in multiplicative notation. Define $R_\xi$ on the pair domains as in rational translations §4, with weight $a_\xi(x,y)\overline{a_\xi(X,Y)}$ for $y=H_s x$, $Y=H_s X$. Denote by $W_{\boldsymbol\xi}$ the restriction of the simultaneous crossing of (1) from the internal Fourier sector $\boldsymbol\xi=(\xi_1,\xi_2,\xi_3,\xi_4)$ to the swapped sector on base rectangles in $\mathcal U$. We only need balanced sectors $\xi_1\xi_2=\xi_3\xi_4$, since the others vanish on averaging the internal letter.

Here is the test, with limits along arbitrary subsequences and arbitrary choices of balanced sectors on them,
$$
  \liminf\|W_{\boldsymbol\xi}\|>0
                \quad\Longrightarrow\quad
      \min_{1\le i\le4}\|R_{\xi_i}\|\longrightarrow1.               \tag{2}
$$
Then every positive fixed density mark in (1) has $\Omega((m|A|)^3)$ ordered boxes on exactly seven vertices. A trace version of the antecedent uses the ordinary trace on this sector of an even power of the full walk bounded below by a positive constant. This is a sufficient replacement since it is at least the corresponding norm power. The pair conclusion follows, for example, if the weighted tenth pair trace is $1-o(1)$ and the unweighted eighth pair trace is $1+o(1)$, as in rational translations §§2,4. The twisted examples of that note therefore pass the test.

## 2. Individual character estimates and a subgroup

Call $\delta(\xi)$ the infimum of $\mathbb E|a_\xi-f(x)g(y)h(s)|^2$ on the base edges over unit phases. It is attained. If $\|R_\xi\|\to1$, then $\delta(\xi)\to0$. Use the argument in rational translations §5 with two changes. Retain the unit singular-vector phases without raising to a power or rounding. On a triple use the product $U_{12}U_{23}\overline{U_{13}}$ of the row-pair phases and the corresponding column product. By the pair approximation they agree in squared mean up to $o(1)$. The pair projections of the uniform triple-edge law differ in total variation by $o(1)$ from the pair-edge law simply by the domain sizes. The triple gap makes the two products close to one common constant in squared mean. Divide both pair phases by this constant. On fixing a good third row, and separately a good third column, they become close to $f(x)\overline{f(X)}$ and $g(y)\overline{g(Y)}$ in squared mean. At a fixed letter compare two independent rows and select a representative phase there, with the complex conjugations absorbed into the factors. This proves the assertion.

On the other hand $\delta(\xi)=o(1)$ implies $\|W_{(\xi,\bar\xi,1,1)}\|\to1$. In the corresponding sector the weight is the quotient of the phases at the two backward or the two forward matched cells, up to complex conjugation. The common letter phase cancels. Row and column phases can be absorbed as unit multipliers on the two sides of the base operator. Testing with the corresponding phases gives $1-o(1)$ since each matched base cell is uniform before restriction to $\mathcal U$, whose complement has negligible measure.

Consequently
$$
                 N=\{\xi:\|W_{(\xi,\bar\xi,1,1)}\|\ge1/2\}
$$
satisfies $\sup_N\delta=o(1)$ by (2). It contains the identity and is a subgroup for all sufficiently large orders, by taking quotients of the approximating phases and using the converse estimate. Moreover
$$
       \sup_{\boldsymbol\xi:\ \exists i,\ \xi_i\notin N}
                         \|W_{\boldsymbol\xi}\|=o(1)               \tag{3}
$$
by (2) and the two implications just proved. These uniform statements follow by choosing witnesses on any contrary subsequence.

## 3. Simultaneous recovery with no dimension loss

Let $H$ be the annihilator of $N$ in $A$, and $Z=A/H$. We claim that for some $U:X\to Z$, $V:Y\to Z$, $J:S\to Z$,
$$
     b(x,y)\bmod H=U(x)+V(y)+J(s)
                      \quad\text{outside }o(m^2)\text{ cells}.    \tag{4}
$$
Write $f_\xi,g_\xi,h_\xi$ for the individual approximants above. For any $\xi,\eta\in N$, the product of $f_\xi f_\eta\overline{f_{\xi\eta}}$ and its analogues on the other parts is $1+o_{L^2}(1)$ on the actual base edges. By (Q) each of the three functions has mean of modulus $1-o(1)$ uniformly, so it is close in squared mean to a constant phase. Thus after dividing each $f_\xi$ by its value at a single suitable row $x_0$, the resulting functions $f'_\xi$ satisfy
$$
       \mathbb E_{x,\xi,\eta}|f'_\xi(x) f'_\eta(x)-f'_{\xi\eta}(x)|^2=o(1).
$$
Indeed first take $x_0$ independently uniformly and then fix it. Do this separately in the columns and letters.

For a unit phase $a$ on $N$, the real part of $\mathbb E_{\xi,\eta}a(\xi)a(\eta)\overline{a(\xi\eta)}$ is at most $\max_\chi\Re\widehat a(\chi)$, by the Fourier expansion $\sum_\chi|\widehat a(\chi)|^2\widehat a(\chi)$. Hence for each row use a nearest character of $N$, which has form $\xi\mapsto \xi(U(x))$ by finite duality. This gives squared error $o(1)$ averaged over $x,\xi$. The same holds for columns and letters. The constants divided out give one extra unit phase $c_\xi$ independent of the three vertices. Thus $\xi(b-U-V-J)$ is close to $c_\xi$ in squared mean over actual cells and uniform $\xi\in N$. On comparing two independent cells and averaging in $\xi$, character orthogonality shows the two residues are identical with probability $1-o(1)$. Add the most frequent residue to $J$. This proves (4), with no union bound over the dual.

## 4. Correcting the offsets

Lift $U,V,J$ by arbitrary representatives in $A$. Base-dependent translations of the three internal coordinates replace $b$ by $b-U-V-J$. For example take $u'=u+U$, $v'=v-V$, and internal output $t'=t+J$. The norms in (3) are unchanged since translations act diagonally on characters and the letter relabelling permutes the matching average. Change the offsets on the $o(m^2)$ exceptional cells so that all new offsets lie in $H$. This may erase those blocks from the marks.

For clarity, these sparse changes cost $o(1)$ in the sector norms, uniformly. The absolute matrix difference is dominated entrywise by twice the base walk restricted to moves hitting a changed cell in any of the four positions. Its normalized total mass is $o(1)$ by uniform sampling before restriction. Let $P$ denote the unweighted walk on $\mathcal U$. For nonnegative unit test vectors truncate each at height $K$. The part where both are bounded costs $o_K(1)$ for fixed $K$. In the rest pair a tail with a full input against $2P$. The tail has mean at most $1/K$, so the bound is at most $2/K+o(1)$ per side by the gap. Taking absolute values first gives the same conclusion for complex tests.

Restrict to the lift with internal group $H$ and these new offsets. Every balanced sector on $\widehat H$ extends to a balanced sector on $\widehat A$ by extending three characters and determining the fourth. A nontrivial sector has some extension outside $N$. The entries are the same since the offsets lie in $H$. By (3) every nontrivial sector therefore has norm $o(1)$, and the zero sector uses the base gap. The restricted lift satisfies (H), (Q) and the diagonal test (C) by the good-set argument of fixed exponents §3 and all scalar assignments §2.

## 5. The quotient carry

The group need not split. Write $a=s(z)+h$ using an arbitrary section $s:Z\to A$. At quotient row $z$ and column $w$ the internal letter differs from that of the restricted $H$ lift by the fixed carry
$$
                     s(w)-s(z)-s(w-z)\in H.
$$
This translation can be absorbed into the internal column coordinate in that block. Thus each quotient block is the same restricted table up to an input permutation, in common output coordinates. The quotient is the additive difference table on $Z$. Apply [extension counting §§1–4](extension-counting.md), using its observation on independent input relabellings and [abelian steps §1](abelian-steps.md) on $Z$. Removing the exceptional marks before counting costs $o(1)$ in density. Base coincident-diagonal boxes have normalized mass $o(1)$ by the one-cell estimate and independent random letter signs, so the count transfers on exactly seven vertices.

This criterion uses a high-norm implication for actual weighted walks. The unweighted gaps alone have not been shown to imply (2).

## 6. An obstruction to deducing (2) from the ordinary walks

Use the twisted bases of [rational translations](rational-translations.md), so all the unweighted hypotheses hold. Let $A=\mathbb F_2$ and let $b(x,y)$ be independent bits with $\Pr(b=1)=1/4$. For the nontrivial character $\xi$ write $a(x,y)=(-1)^{b(x,y)}$. Then
$$
      \|W_{(\xi,\xi,1,1)}\|\ \ge\ 1/4-o(1)
$$
even deterministically whenever the mean of $a$ tends to $1/2$. In fact use constant base vectors on both sides of this sector. Without the exceptional base states their pairing is
$\mathbb E_s(\mathbb E_x a(x,H_s x))^2$
by two independent matched cells. Restricting costs $o(1)$ and the lower bound follows by Jensen.

In contrast $\|R_\xi\|$ stays bounded away from one with probability tending to one. For each fixed product of three signs on the three vertices, the disagreement count is a sum of independent Bernoulli variables each of mean at least $1/4$. The probability of fewer than $m^2/8$ errors is at most
$$
                   [2^{1/8}(7/8)]^{m^2}
$$
by applying Markov to two to the negative count. This beats the $2^{3m}$ sign products. Also the mean of $a$ tends to $1/2$ in probability by its variance. Any sequence on these events with $\|R_\xi\|\to1$ contradicts [rational translations §5](rational-translations.md) with $p=2$, since that step uses only the ordinary gaps to deduce a sign product with vanishing disagreement. This proves the claimed obstruction. The cubic count nevertheless follows even for arbitrary binary offsets by keeping a positive fraction of the marks at one triple of internal values and applying the base theorem.

For a growing example keep the biased first bit and take $h$ further independent fair bits at each base cell, with $2^h\to\infty$ and $h=o(m^2)$. The same character still violates (2) with high probability. The simultaneous count now follows from [independent internal tables §1](independent-internal-tables.md) with its common law. Moreover for any fixed bound on the rational degrees in (1) of rational translations, with high probability no **positive fraction of the base cells** agrees in all $h$ fair coordinates with one such rational model, even allowing arbitrary three-vertex additive translations. Indeed for any prescribed values the probability of agreement on at least $\eta m^2$ cells is bounded by $2^{m^2}2^{-h\eta m^2}$. The allowed translations give at most $2^{3mh}$ choices and the polynomial data at most $q^{O_d(h+1)}$ choices. Common poles cost only $O_d(q)$ exceptional cells, which may be discarded before this argument. The union bound tends to zero at each fixed $\eta>0$. This comparison keeps the base coordinates fixed. No conclusion about arbitrary re-embeddings of the full lifted table is required.

## 7. A bounded kernel can be ignored

It is enough that (2) hold on some subgroup of $\widehat A$ of bounded index, with all four frequencies taken in that subgroup. Indeed write $J$ for its annihilator. The hypothesis passes exactly to the table projected to $A/J$, since the characters there have the same phases. Choose one representative for every quotient element. Classify the original marks by the triple of $J$ coordinates on row, column and letter. Some class has at least $|J|^{-3}$ of all marks, and it projects injectively onto marked base-and-quotient cells of density at least $\kappa/|J|$. A projected box lifts with all its vertex coincidences intact since the three residual coordinates are constant within their respective parts. The exact seven-vertex count also lifts, with bounded losses. No splitting or compatibility of the section with addition is required.

This argument also applies if the original offsets agree with the specified lift on only a fixed positive proportion of cells of interest, provided the actual retained triples agree there. One uses their own density threshold. The bounded-index qualification cannot be dropped by this argument.
