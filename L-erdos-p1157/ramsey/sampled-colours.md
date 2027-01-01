# Arbitrary decisions within base cells from a fixed number of readings

[Provisional hand proof.] This uses the sampled rank method of [affine shadow](affine-shadow.md). It covers some markings with unrestricted variation across the base cells by first taking a small dense subtable. There is no independence hypothesis on the Latin fillings and no restriction on the relative sizes. The two inputs below are the elementary rank bound in affine shadow §2 and density Hales–Jewett.

## 1. Statement

Let $G=\mathbb F_q^p$ with $q$ fixed and $p\to\infty$. Above its addition table of order $m=q^p$, fill every base cell with an arbitrary Latin table of order $h$, $n=mh$. All internal identifications are fixed. Use the orientation with the output as pivot. Let $i,j$ be the base row and column, $x,y$ the corresponding physical coordinates. For the row coordinates use distinct names in $\mathbb F_q^r$ with $q^r/h\le C$ where $C$ is fixed. Each column coordinate can have arbitrary names.

Use a bounded list of $\mathbb F_q$-valued readings on $(i,x;j,y)$. Each reading is a sum of a bounded number of terms, each of one of the following two kinds.

1. For fixed $(j,y)$ a polynomial of bounded total degree in $(i,x)$ with arbitrary coefficients depending on $(j,y)$.
2. For fixed $(i,x)$ a polynomial of bounded total degree in $j$ with arbitrary coefficients depending on $(i,x)$, independent of $y$.

One can also take any fixed bounded-degree polynomial combination of such terms. At each base cell let membership in a mark be an **arbitrary function of this list**, chosen separately for every cell. All complexity bounds are uniform in $m,h$. If the mark has density at least $\delta>0$, then it has $\Omega(n^3)$ ordered occupied squares at this pivot, even requiring different matched base cells. Each gives four distinct triples on at most seven points. Constants may depend on all fixed parameters. This gives the monochromatic conclusion for any fixed palette with such decision rules by taking a largest colour. Swapping the two endpoint sides gives the transposed assertion.

For example, over Boolean addition fillings, each bit
$$
                       \lambda(i+j)\cdot(x+y)
$$
is admissible if all coordinate functions of $\lambda$ have uniformly bounded degree. The term in $x$ is of type 2 and the term in $y$ is of type 1. One may relabel the outputs arbitrarily within each cell since this is an old-letter reading. The restriction on the readings matters. An auxiliary colour depending arbitrarily on the **physical** output within a cell need not have this form.

## 2. A small affine copy with one rule

For a fixed $d$ put $M=q^d$. At least $\delta/2$ of base cells have marked fraction at least $\delta/2$. Choose one common decision rule on a subset $A$ of those cells of density at least $\eta>0$. There are finitely many possible rules since the field and list length are fixed. All these restrictions are on the given marked lift.

Sample a uniform linear injection $T:\mathbb F_q^d\to G$ and independent uniform $u,v\in G$. With probability at least $c(d,q,\eta)>0$,
$$
                  (u+Ta,v+Tc)\in A\qquad\text{for all }a,c.     \tag{1}
$$
This is the common-direction version of [group maximum §4](group-maximum.md). For completeness choose a fixed $D$ divisible by $d$ with $D/d$ at least the [density Hales–Jewett number, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) for alphabet $(\mathbb F_q^d)^2$ at density $\eta/2$. Pull back $A$ to dimension $D$ by a uniform injection and independent shifts in the same manner. With probability at least $\eta/2$ the density is at least $\eta/2$. A combinatorial line gives a copy as in (1) inside this fixed domain, since the nonempty set of variable blocks repeats the two supplied vectors on exactly the same blocks. Composition of each fixed such embedding with the sampled one has the desired uniform law by linear symmetry and the two independent shifts. A union bound over the finite list yields (1).

## 3. Force an off-diagonal hit

Work on one such copy. Pair $i_a=u+Ta$ with $j_a=v-Ta$, $a\in\mathbb F_q^d$, at common output $u+v$. Draw a uniform physical output there. Independently sample a uniform affine **map** $X:\mathbb F_q^d\to\mathbb F_q^r$. Use $x_a=X(a)$ as the physical row above $i_a$, discarding padding. The matching determines one physical column $y_a$ above $j_a$. Retain the indices where this matched entry is marked. Their expected number $t$ is at least $\delta M/(2C)$, by the density bound on each base cell and uniformity of the output and sampled row.

Consider the matrix of actual marks on the cells $(i_a,x_a;j_c,y_c)$ on the retained indices. A term of type 1 has rank at most $\binom{d+B}B$ if its degree is at most $B$, since for each fixed column it is the restriction of a polynomial in $a$. A term of type 2 has the same rank bound by using the polynomial in $c$ at a fixed row. Adding matrices adds their rank bounds, and entrywise multiplication multiplies the bounds. The single rule on (1) is a polynomial of bounded degree by finite-field interpolation. Consequently the mark matrix has rank at most $P(d)$ for some fixed polynomial $P$, independent of the copy, the matching and the ambient dimensions. It has diagonal one. The support argument of affine shadow §2 gives at least $t^2/P(d)^2$ ordered pairs with both crosses marked, including diagonal indices.

Choose $d$ large but fixed so that
$$
                  M^{-1}\le\delta^2/(8C^2 P(d)^2).
$$
Averaging and paying $M$ diagonal pairs gives expected off-diagonal success mass at least $\delta^2/(8C^2 P(d)^2)$ with denominator $M^2$, conditionally on any copy in (1).

Finally drop condition (1) after multiplying by its lower probability. For each fixed $a\ne c$ the unconditioned triple $(u+Ta,u+Tc,u+v)$ is uniform on distinct base rows and an independent uniform output. The two actual row samples are independent uniform on the padded range and the physical output is independent uniform. Thus the mass of successes with no padding is at most $m/(m-1)$ times the true normalized count in the full lift. This proves §1. The transfer from the restricted sample uses no lower bound for a prescribed pair conditional on the good-copy event.

The same argument permits an $o(1)$ fraction of incorrect mark decisions globally. Apply the result to the ideal mark at density at least $\delta/2$, and each altered full cell costs at most $4n$ ordered descriptions. No conclusion on exactly seven points is implied in a lift with many intercalates.

## 4. Finite checks

[Integer checker](check_sampled_colours.py), seed 11571374. It enumerates 7,224 embeddings over the binary and ternary fields with 55,920 output atoms across the tested source pairs, with constant multiplicities for each fixed pair. For a first-kind linear term and a second-kind linear term it checks 192 instances of the decision rules with 6,184 retained diagonal positions, including affine samples with padding. The checks concern the rank and the transfer law. The large-dimension existence input is the cited density Hales–Jewett theorem.
