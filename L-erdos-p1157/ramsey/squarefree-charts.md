# Several simultaneous commutator primes

[PROOF mod LIT, provisional.] Uses [integer charts](integer-charts.md) and its inputs, [coprime box](coprime-box.md) and [soft products](soft-products.md). In particular the full four-mark claim uses a single-field three-direction inverse theorem as a preprint input. No step here assumes a transference principle for a varying set of primes.

## 1. Statement

Fix an odd squarefree integer $D>1$ and let $P$ be its prime factors. On the family of all finite groups $G$ of class at most two with $\exp G'\mid D$, the sharp limiting density threshold for vanishing matched square count at one specified pivot is
$$
                 \boxed{\quad\lambda(P)=\max_{p\in P}\lambda_p^\infty.\quad}  \tag{1}
$$
This means that (1) of [integer charts](integer-charts.md) holds with this threshold, including any fixed number of bounded refinements of the two matched ends. Conversely the threshold can be approached by indicators on this family with vanishing counts. The exponent of $G$ is arbitrary. Only the derived exponent is restricted. In particular for $p_0=\min P$ we have
$$
               \lambda(P)<\frac1{2p_0-1}-\frac1{80p_0^3}
$$
by the [single-prime scalar bounds](../horizontal-margin.md). One may substitute $.19818$ when $p_0=3$ and $.11101$ when $p_0=5$. The lower examples in [horizontal squares §1](../horizontal-squares.md) at the maximizing prime also work with the refinement concentrated in one colour.

## 2. A single finite graph for all the primes

At dimension $m$ take the product of the horizontal graphs over the residue fields, with an edge only when the two vertices are adjacent **in every factor**. A graph $J$ is eligible if its vertices have labels
$$
        (r_{i,p},b_{i,p})\in
        \mathbb F_p^m\times\bigwedge^2\mathbb F_p^m\quad(p\in P),
$$
with $b_{j,p}-b_{i,p}=r_{i,p}\wedge r_{j,p}$ at every edge and with the differences from each vertex to its neighbours independent over each field separately. We show
$$
                 \inf_{J\ {\rm eligible}}\alpha(J)/|J|=\lambda(P). \tag{2}
$$
In one direction, left-translate a maximum independent set in any one factor uniformly, then pull it back. The expected density is that of the chosen set, at least the limiting independence fraction for that field.

For the converse, the vanishing threshold of the **uniform nonzero horizontal step** on the individual field graphs at growing dimension is $\lambda_p^\infty$. Indeed at density above it by fixed slack choose a fixed smaller dimension with maximum independent fraction below the given density. Pull back by a random linear map, its exterior square and an independent uniform left translate. A positive fraction of pullbacks contain an occupied edge. Every fixed source edge has a uniform step including zero and an independent uniform start on the target. Remove the zero step of probability $p^{-m}$ and use the finite union bound. Conversely use maximum independent sets. To apply [soft products §2](soft-products.md) without bounded dimensions contributing a larger threshold, one may keep the **zero step included** in the families over all dimensions. It forbids a positive limiting density with vanishing count in bounded dimensions. The product conclusion for nonzero steps at growing dimension then follows by deleting total probability at most $\sum_{p\in P}p^{-m}$. In particular any set of density at least $a'>\lambda(P)$ has edge probability at least a fixed $\xi>0$ for all large $m$ in the indicated product.

Now fix $\lambda(P)<a'<a<1$, and write $n$ for the number of vertices of this product. Sample $\lceil C n\rceil$ independent uniform edges of the product. A union bound $2^n(1-\xi)^{\lceil Cn\rceil}$ precludes any independent set of density $a'$ with high probability for sufficiently large fixed $C$. At a vertex the number of sampled incidences is binomial with success probability $2/n$ and bounded expectation. Given a fixed count, the differences to the other endpoints in any given field are independent uniform nonzero vectors. For every fixed count the chance of any dependence in any field tends to zero, since there are finitely many fields. Hence the expected number of failing vertices is $o(n)$. Isolate them and remove any repetitions. The independence number increases by at most the number isolated, so some eligible graph has ratio below $a$. This proves (2). The full product graph by itself generally fails the incident independence test.

## 3. Formal integer steps and a common interpolation multiplier

First consider the cover $V\times Z$ with $V$ any finite abelian group supported on $P$ and $Z=\prod_{p\in P}Z_p$ a product of vector spaces at those primes. Use an alternating biadditive $B:V\times V\to Z$. Each component $B_p$ reads only $V/pV$ in each variable. We prove [integer charts (2)](integer-charts.md) at threshold (1), with private tests allowed to use arbitrary bounded unary colourings on the full central group and ordinary quadratic values on any primary component. In the proof fix one eligible graph in (2) and work at its independence ratio.

Use common representatives $\widetilde r_i\in[0,D-1]^m$ of the lists $(r_{i,p})_{p\in P}$ by the Chinese remainder theorem. Define primitive differences of formal integer vectors to mean nonzero reduction **for every** $p\mid D$. For a primitive $h$ the map $(v_l)_l\mapsto\sum h_l v_l$ is onto $V$, since it is onto in each primary group (the unit coordinate can depend on the prime). Thus the sampling and maximum argument of integer charts §3 holds. Use a multiplier prime to $D$ in the copying maps. No modulus equal to the exponent of $V$ enters the width.

In integer charts §5 replace the representative bound $p$ by $D$ in the position alphabet and width inequalities. The same integer parameter matrix is injective modulo every $p\mid D$ with probability $1-o(1)$ by the finite union bound. Hence the differences at each selected edge are primitive. Define $e_i$ in (6) there componentwise by applying the induced alternating map to $b_{i,p}$ in each field. At every edge $e_j-e_i=B(d_i,d_j)$ because this is true in every primary component. This gives the actual matched equalities, with no change of the four positions between primes. All central variables in that formula are uniform on the **whole** restricted central group.

In §6 it is not sufficient to choose a single minor nonsingular modulo a single prime. Let $A$ be the integer matrix of augmented incident columns, one row per incident column including the designated row's own column. It has full row rank over each $\mathbb F_p$ by incident independence and the repeated blocks of (5) there. For each maximal square minor of determinant $d$, putting its adjugate in the corresponding coordinates gives an integer matrix $U_d$ with $AU_d=dI$. Their determinants have greatest common divisor $c$ prime to $D$. Take a Bézout combination to get $AU=cI$ over the integers. This interpolates the desired value $c$ at a single column and zero at all others. Use the same argument for columns, and for a matched label use the gcd of the integer entries of the difference vector. Thus **one** choice of integer parameters freezes the partner functions on the entire central domain. For each graph and position alphabet the finite list of multipliers and coefficients is fixed, as required in the backwards choice of widths.

## 4. All central restrictions at once

Here are the changes in integer charts §§4,7,8.

* Use subgroups $W=\prod W_p$ and allow a codimension bound $L$ in each component. The cost in the maximum square estimate is at most $D^{3L}$. For an observable on $W^j$ a restriction to such a subgroup retains at most $D^{jL}$ characters in the averaging formula. A nontrivial character tuple annihilates each independent uniform sample with probability at most $1/\min P$. The Parseval argument of [central sampling (5)](../central-sampling.md) therefore protects a bounded list of observables on all the required superspaces of the sample span. The projections of the generated subgroup to the primary groups can be separated by integer multiplication.
* For each field use $K_p$ generated by the corresponding cocycle corrections and cut by the polar forms in that field. Include in the DHJ alphabet **all** the auxiliary matrices modulo all primes as independent letters. Copying an integer identity block induces the same identity in every residue field. The recorded code includes the values of the tests at all nonempty subset sums field by field. At a fixed projected cell the four toggles in one field keep every other field fixed. Hence the fourth-difference argument yields the simultaneous invariances, with $K=\prod K_p$ contained in the restricted central subgroup. The number of constraints per component depends on the new dimension, fixed alphabets and the number of retained polynomials, independently of the sample length.
* The ordinary and plus-box inverse inputs on $W$ and its subgroups are given by [coprime box §§1–6](coprime-box.md). Conditional energies and the coarse and fine stopping rules are for the full central distributions. In the common-atom expansions a constraint on a primary quadratic has a character expansion with absolute coefficient sum one. Products of such phases still have third differences one. Every direction multiplier used to kill the other forms in integer charts §7, and in the two matched and one-vertex residual bounds of [horizontal squares §§4–6](../horizontal-squares.md), is $\pm1$ or $\pm2$ on the tested argument, hence a unit at every prime here. The label argument is kept on its common coset in the full group.
* The ideal lower bound uses abelian counting on the full $W^2$ intersection at a common pair of central inputs. No separate positive-density intersections at different primes are multiplied. The accuracies and energy gains can depend on $D$ and the fixed graph, so the finite backwards width selection and two slow dimension choices per pass still apply. The actual count with the bounded refinement is nonnegative, as required in the maximum argument.

These checks give the two estimates at the end of integer charts §8 for the **same** product $D_{\rm hit}$ of all the model indicators on that graph. Thus the independence-number contradiction applies unchanged. Taking (2) gives the relative cap.

## 5. Group and design consequences

On the product of the Sylow groups at primes in $P$, take the abelian law obtained by subtracting half the central commutator and take $Z=G'$ on this factor. The map $(x,u)\mapsto x+u$ from the redundant cover is onto. The other Sylow groups give an abelian direct factor, removed using the step comparison of [integer charts §9](integer-charts.md). This proves (1) for the stated groups, including the bounded refinement. The same upper bound passes to products of two subgroups as in that section if the extra subgroup has the uniform positive-density square property, and to quotients by pullback.

For any $c$ colours, coverage at least $c\theta$ of such a table suffices for $\Omega_{D,c}(|G|^3)$ monochromatic matched squares in one colour at the prescribed pivot whenever $\theta$ is one of the explicit strict upper bounds in §1 and $c\theta\le1$. Indeed the largest colour has density at least $\theta$ and a vanishing normalized count is excluded. Discard the identity step and divide by bounded multiplicity. For aligned partial Latin charts and links of partial designs the rectangle and multiplicity arguments of [integer charts §10](integer-charts.md) apply verbatim, using the same single $\theta$ and the relative cap on the available rectangle. In particular with those hypotheses a single colour gives $\Omega(n^{t+1})$ distinct four-block sets spanning at most $4(r-t)+t+1$ points. No chart extraction from an arbitrary design is claimed.

The maximum in (1) is for the class with **fixed** $D$. The tail argument of soft products §3 concerns two marked positions only. It does not remove this fixed-$D$ requirement in the four-position argument.
## 6. Checks and subsequent extensions

[Checker](check_coprime_box.py) tested a primitive difference $(3,5)$ with no individual unit coefficient on all 50,625 pairs modulo 225. In a separate alternating chart modulo 225 with central group modulo 15 it verified 2,375 matched edges. Reducing the integer steps modulo 15 before applying the projected map failed 1,425 times. The checks concern the lifting identities only.

For several simultaneous pivots with $3\nmid D$ see [horizontal product CRT](../horizontal-product-crt.md). For the removal of the squarefree hypothesis subject to further inputs see [ring charts](ring-charts.md).
