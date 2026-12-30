# Local star laws and pattern compression orthogonal to compatible colours

[PROOF, local draft] This combines [compact colours](compact-colours.md) with [pattern compression](pattern-compression.md). All conclusions are necessary conditions. In particular no classification of compatible colours or general inverse statement is presumed.

## 1. Setup and conclusions

Assume positive lower density and $o(n^3)$ boxes in one orientation. Use the separable limit of [compact-colours §§1–3](compact-colours.md) on a subsequence. Write a single-cell record as $(x,y,t,F,p)$ with vertex bits $x,y$, a countable vector $t$ of compatible circle colours, occupancy $F$ and $p=\mathbb E[F\mid x,y,t]$. The uniform limiting cell measure is $\mu$, and $\lambda_{xy}$ is the conditional law of $(t,F,p)$ given the endpoints. Write $\sigma_{xy}$ for its colour marginal. Recall $0\le p\le1/2$ almost surely. Any fixed countable collection of compatible colours can be included at the start.

For every fixed integer $N\ge2$ and every desired small accuracy there is a positive-mass restriction on the matched edges of a star, together with a small colour cylinder $D$ and numbers $0<u\le1/2,\ 0<m\le1$, with the following properties in the limit.

* On a typical restricted star of at most $N$ arms, one can require both crossed colours in $D$ at each unordered pair of arms. This costs approximately a factor $m$ per pair. Conditional on these requirements, the two ordered occupancies at each pair have approximately the product law across pairs with individual probabilities $u,u,1-2u$ for $10,01,00$ respectively. The two opposite occupancies at one pair are mutually exclusive. Accuracy and the meaning of typicality are specified in §4.
* There is a single subfamily of matched edges $G_n$ of positive lower density and a single bounded residual $Z_n$ satisfying the full orthogonality (2) of the compact-colours note. For the walks built from $G_n$ and the pattern tests built from $Z_n$, the signed transpose conclusion (6) of the pattern-compression note holds with absolute coefficients bounded below by a positive constant for all $a+b\le N$. Thus the high-rank symmetric and antisymmetric obstructions persist in a matched restriction with the generating residual orthogonal to **every** bounded collection of compatible colours of the original system, even those chosen on further subsequences. No claim is made for all colours compatible only with the smaller matching family.

## 2. A conditional marginal with the other pairs exposed

Sample a uniform symbol and $h$ independent uniform rows, keeping the subprobability where all rows are in that matching. Write the resulting arms as $(i_j,c_j,s)$, $1\le j\le h$, where $c_j=M_s i_j$. Record the $h$ by $h$ array of cell records at $(i_j,c_l)$, with the predictors $P_n$ of [compact-colours §2](compact-colours.md) in place of $p$ before passage to the limit. For each fixed $h\le N$ take a joint weak limit, denoted $\nu_h$. Repetitions cost $O_h(1/n)$. Every single-cell marginal is dominated by $\mu$, since integrating out unused arms costs at most one. A pair of opposite crosses together with its matched arms has limiting law dominated by the two-arm measure. Hence $F_{jl}F_{lj}=0$ for $j\ne l$, and the compatibility inequality (6) of the compact-colours note holds there.

For $j\ne l$ let $\mathcal B_{jl}$ record **all** the vertex bits, all diagonal records and every other unordered pair of crosses, but omit the two records $jl,lj$ except for their vertex bits. Then
$$
\mathcal L_{\nu_h}\big((t,F,p)_{jl}\mid\mathcal B_{jl}\big)=\lambda_{x_j y_l}.
\tag{1}
$$
This specifies a marginal, not a joint coupling of the two opposite records. To verify (1), first take a continuous cylinder test $H(t,F)$ with vertex conditional mean $h_0(x,y)$. By maximality (4) of the compact-colours note, if $h_j$ is a continuous vertex approximation to $h_0$, the limsup cut norm of $H-h_j$ on the finite cells is at most $\|h_0-h_j\|_1$. Multiply by a product of bounded continuous tests from $\mathcal B_{jl}$. For fixed symbol and other arms, all the factors split between the two remaining arms since **both** cross records were omitted. The second arm can be parametrized by its column $c_l$. Therefore the cut estimate applies with at most a factor four. Approximate the other tests involving $P_n$ by fixed continuous predictors using marginal domination, let the errors tend to zero, and use products to determine the law. This proves (1), since $p$ is determined by the recorded vertex and colour data. The letter $j$ in $h_j$ here is just an approximation index.

The law of the matched records alone is $\int\eta^{\otimes h}\,d\tau(\eta)$ for the same measure on subprobabilities as in [compact-colours §3](compact-colours.md). To ensure this simultaneously for all $h$, take the limit of the empirical laws of the individual matching measures on the same subsequence. Their vertex marginals are dominated by the respective limiting vertex measures.

## 3. Localization uniformly over a bounded number of arms

Fix a small $\xi>0$. We can choose $u\in(0,1/2]$, $m\in(0,1]$, a cylinder $D$ of radius $r$ in finitely many colour coordinates about a centre $v$, and an annulus between radii $r-\rho,r+\rho$, with the following inequalities defining a vertex-pair event $A$:
$$
\begin{aligned}
|\sigma_{xy}(D)-m|&\le \xi m,\\
\int_D |p-u|\,d\lambda_{xy}&\le \xi u^2m,\\
\sigma_{xy}(\mathrm{annulus})&\le \xi u^2m .
\end{aligned}
\tag{2}
$$
There is a positive mass of marked records whose endpoints satisfy $A$ and whose colours are within $\rho/(10+10L)$ of $v$ on the chosen coordinates, where $L$ bounds the compatibility constants. Denote this event by $H$. This is precisely the differentiation and countable choice argument in [compact-colours §5](compact-colours.md), with arbitrarily small relative errors. In detail take a typical marked record with $p>0$, set $u=p$ there, choose the cylinder by (7) there with tolerance much smaller than $\xi u^2$, and set $m$ initially to its conditional mass. Shrink the annulus at a zero-boundary radius. Perturb all the parameters within strict slack to a countable list, keeping $u\le1/2$. Some choice works on a positive mass. One can choose the radii from fixed countable dense sets avoiding atoms of the unconditional colour distance distributions at the countably many candidate centres. Measurable events in what follows may also be approximated in $L^1$.

Given **any** $\epsilon>0$ there is an event $G\subset H$ of positive matched mass such that for every $2\le h\le N$, conditional on all $h$ arms in $G$, the probability that any ordered cross has vertex pair outside $A$ is at most $\epsilon$. Here $\epsilon$ may be fixed after $u,m,D$ are known. To prove this let $h_0=\int\eta(H)\,d\tau>0$, and choose $e>0$ with $2N^2e/h_0<\epsilon$. Use the row partition selection of [compact-colours §4](compact-colours.md) with this $e$. It gives a row part of mass $r_0$ and $G$ in that part with $g=\int\eta(G)\,d\tau\ge h_0 r_0/2$, and every retained column sees at most $e r_0$ mass of rows in the part outside $A$. Null exceptions are harmless by marginal domination. Put $q=\eta(G)$. For one ordered pair the bad mass among the $h$ arms is at most
$$
e r_0 \int q^{h-1}\,d\tau
\le (e r_0/g)\int q^h\,d\tau.
$$
The inequality uses nonnegative covariance of $q$ and $q^{h-1}$. A union bound proves the assertion. The total mass of restricted stars is $b_h=\int q^h\,d\tau\ge g^h>0$.

## 4. Conditional laws of the crossed pairs

Write $I_{jl}=1_D(t_{jl})$. Let $\mathcal A$ contain all matched records and all vertex bits. Call its data good if all arms belong to $G$ and all ordered cross endpoint pairs lie in $A$. Goodness is measurable in every $\mathcal B_{jl}$. On good data, the two opposite colours have distances to $v$ differing by less than $\rho$ by compatibility applied with the matched colours close to $v$. An indicator mismatch therefore requires at least one colour in the annulus. By (1)–(2),
$$
\Pr(I_{jl}\ne I_{lj}\mid\mathcal B_{jl})\le2\xi u^2m.
\tag{3}
$$
For each pair the conditional mass of $I_{jl}I_{lj}=1$ is $m+O(\xi m)$. With ordered occupancies $10$ it is $um+O(\xi m)$, by (1) and $\int_Dp\,d\lambda_{x_j y_l}=um+O(\xi m)$, since $11$ is impossible. The same holds for $01$, and for $00$ the mass is $(1-2u)m+O(\xi m)$. The constants here are absolute.

For any list of $d$ unordered pairs with prescribed outcomes, multiply their joint indicators including the two cylinder tests on each pair. Conditional on $\mathcal A$ on good data, the result has expectation
$$
m^d\left(\prod_{\text{pairs}} p_{\rm outcome}+O_N(\xi)\right),
\quad p_{10}=p_{01}=u,\quad p_{00}=1-2u.
\tag{4}
$$
Indeed when taking the conditional expectation of one factor against $\mathcal B_{jl}$ the others are measurable. Iterate the upper and lower bounds on these nonnegative factors, clipping the lower bounds at zero. With only cylinder tests the probability is $m^d(1+O_N(\xi))$. This proves the claimed approximation by a product law after conditioning. The errors on probabilities in the product law are additive. No joint independence was assumed.

## 5. Products of signed residuals

Let $Z=1_D(t)(F-p)$ on single-cell records and $K_{jl}=Z_{jl}Z_{lj}$. Put $v_0=u^2m$. On good data we claim
$$
\left|\mathbb E(K_{jl}\mid\mathcal B_{jl})+v_0\right|\le 20\xi v_0,
\qquad \mathbb E(|K_{jl}|\mid\mathcal B_{jl})\le 6v_0
\tag{5}
$$
for $\xi\le1/100$. Replace both $p$ values by $u$, at cost at most $2\xi v_0$ in conditional $L^1$. After replacement the product equals
$$
I_{jl}I_{lj}\,[u^2-u(F_{jl}+F_{lj})].
$$
The conditional mean of $I_{jl}I_{lj}$ differs from $m$ by at most $\xi m+2\xi v_0$. Each of $I_{jl}I_{lj}F_{jl}$ and $I_{jl}I_{lj}F_{lj}$ differs in conditional mean from $um$ by at most $\xi um+3\xi v_0$. These follow from (1)–(3). They give both inequalities in (5), using the triangle inequality for the absolute moment.

For $d$ distinct unordered pairs, telescoping yields on good data
$$
\left|\mathbb E\left(\prod K_{jl}\ \middle|\ \mathcal A\right)-(-v_0)^d\right|
 \le 20d6^{d-1}\xi\, v_0^d .
\tag{6}
$$
Indeed replace one factor at a time by $-v_0$. For the corresponding error condition first on $\mathcal B_{jl}$, gaining $20\xi v_0$, and bound the expectation of the absolute product of the remaining factors by iteration of the second bound of (5). The case $d=0$ is exact. The absolute moment bound prevents a circular choice of accuracy depending on the as yet unknown cylinder mass $m$.

Choose $\xi$ small enough in terms of $N$ that the relative error in (6) is at most $1/8$ for every $1\le d\le N^2$. Then in §3 take $\epsilon<v_0^{N^2}/16$. The exceptional data within the restriction cost at most $\epsilon b_h$ since the tests are bounded by one. Thus on all restricted stars, before normalizing their mass, the signed expectation has sign $(-1)^d$ and absolute value at least $b_h v_0^d/2$.

## 6. Return to finite arrays and compression

For a fixed $a+b=h\le N$, apply §5 to the pairs between the first $a$ and last $b$ arms corresponding to a pattern $D_0\subset[a]\times[b]$. The matched restriction is on all $h$ arms. Its integral is exactly the limiting transpose coefficient for $u_{D_0}$ built from the residual $Z$, as in (6) of [pattern-compression.md](pattern-compression.md). The parametrization of the last $b$ arms uses their columns instead of their rows, a bijective change on each matching. Excluding repetitions costs $O_N(1/n)$.

For explicit transfer to the finite systems approximate $1_D$ by a continuous $[0,1]$-valued colour cylinder $w$ in $L^1(\mu)$, and $1_G$ by continuous $[0,1]$-valued functions of the record times $F$. Errors for all the finitely many products are controlled by telescoping and single-cell domination. Take these errors small compared to $\min_{h\le N} b_h v_0^{N^2}$. Weak convergence now gives the desired lower bounds up to a further constant factor for $Z_n=w(F-P_n)$ and the corresponding matched weights. For indicators on actual edges, select each independently with its assigned probability. The discrepancy of expected products is $O_N(1/n)$ from repeated arms. Changing one edge changes each finite normalized integral by $O_N(1/n^2)$, because it fixes the symbol and one arm. The variance thus tends to zero by the elementary martingale difference bound, simultaneously for these finitely many tests and the mass. Fix a choice $G_n$ retaining all bounds.

By [compact-colours §2](compact-colours.md), $Z_n$ is cut-orthogonal even with all further compatible colour tests. For two distinct patterns, an unmatched cell factor gives $o(1)$ in the inner product of the tests, or in the one-step walk form when the patterns are not transposes. For the walk fix the symbol and all other coordinates and use the matching property just as in [pattern-compression §4](pattern-compression.md). The indicators of $G_n$ are single-arm factors and do not increase that cut bound. Thus the same compression and symmetry arguments apply with these marked matchings, using the positive bounds in §5. This proves the second claim of §1.

The conclusion leaves open whether simultaneous pattern compression of this form forces a new compatible coordinate. No such extraction is used in this argument.

