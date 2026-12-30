# Exact attainment of the universal square parity threshold

[PROOF, provisional, 2026-12-30] This solves the equality question for [group crossing (1)](group-crossing.md). It is a statement about parity for a two-colouring at one matching convention. All squares are counted with uniform independent starting points and step, including the identity. No vanishing of the monochromatic probability is claimed.

## 1. Statement

The minimum of the probability of positive sign product
$$
     e=\Pr_{x,y,g}\big[f(x,y)f(xg,y)f(x,yg)f(xg,yg)=+1\big]
$$
over finite groups and signings is **exactly $1/16$**. The lower bound is [group crossing §§1–3](group-crossing.md). A group of order $2^{14}$ and nilpotency class three attains it. The example pulls back through any group surjecting onto this one, so the infimum of limiting probabilities at growing orders is also $1/16$.

The signing will have constant square sign for each individual step. Precisely, the group maps onto $\mathbb F_2^4$, and the square sign is positive exactly in the kernel. A commutative example has the stronger lower bound $1/8$, attained by the classical octonion sign on three bits in group crossing §8.

## 2. A finite group of subsequence counts

All coefficient arithmetic is in $\mathbb F_2$. For a word $x$ on the ordered alphabet $1,2,3,4$ let $x_{i_1\ldots i_d}$ denote the parity of the number of subsequences on those letters in order. Only distinct letters are used as subscripts. Use concatenation for multiplication. For example
$$
 \begin{split}
 (xg)_i&=x_i+g_i,\\
 (xg)_{ij}&=x_{ij}+x_i g_j+g_{ij},\\
 (xg)_{ijk}&=x_{ijk}+x_{ij}g_k+x_i g_{jk}+g_{ijk}.
 \end{split}                                                       \tag{1}
$$
With $D=\{1,2,3,4\}$, retain the following fourteen bits:
$$
        x_i,\qquad x_{ij}\ (i<j),\qquad
        U_l(x)=\sum_{\substack{\{i,j,k\}=D\setminus\{l\}\\i<j}} x_{ijk}
                 \quad(l\in D).
$$
Here and below the three indices in a sum run through ordered triples with the indicated condition. The corresponding descending sum $V_l$ uses $i>j$. We have
$$
   x_{ij}+x_{ji}=x_i x_j,\qquad
                  U_l(x)+V_l(x)=\prod_{i\ne l}x_i                 \tag{2}
$$
by sorting the chosen positions. Equations (1)–(2) make the fourteen-bit projection a congruence for concatenation. The image is a finite group $G$. Each single letter squares to the empty word in this projection, so reversing a word gives an inverse.

Here is an order check. The four single-letter coordinates are independent. In their kernel the six pair coordinates are additive and can be set independently by the words $ijij$ with $i<j$. Elements with zero single and pair coordinates are central by (1). For $i<j<k$, the word $w=ijij$ has the two nonzero ordered pairs $ij,ji$ and no singletons. Comparing $wk$ and $kw$ in (1), the difference in $U_l$ for $\{l\}=D\setminus\{i,j,k\}$ is one. The other three differences are zero. Indeed $wk$ adds $ijk,jik$ of which one is ascending in the first two places, and $kw$ adds $kij,kji$ of which neither is. Thus the commutator $(wk)(kw)^{-1}$ realizes a single central bit. The four such bits give the full last layer. This proves the claimed order and class, since a commutator has zero singleton layer and a triple commutator also has zero pair layer. In particular the first four bits are independent uniform on a uniform element.

## 3. Realizing a quartic by the mixed square derivative

For a Boolean exponent $F$ let $\partial_g F$ be the sum of its four evaluations in the square. For a separated product $L(x)R(y)$ this is the product of the increments of $L,R$. For $i<j$ let $k,l$ be the two remaining letters in either order. Define
$$
 T_{ij}(x,y)=x_{ijk}y_l+x_{ijl}y_k+x_k y_{jil}+x_l y_{jik}
                                +x_{ik}y_{jl}+x_{il}y_{jk}.
$$
Individual $T_{ij}$ are evaluated on word representatives. Their sum $F_4=\sum_{i<j} T_{ij}$ descends to $G^2$, since the terms of lengths three and one sum to
$$
                       \sum_l\big(U_l(x)y_l+x_l V_l(y)\big).
$$
For each pair the increments from (1) give
$$
 \partial_g T_{ij} =
   (g_{ijk}+g_{jik})g_l+(g_{ijl}+g_{jil})g_k
                                 +g_{ik}g_{jl}+g_{il}g_{jk}.       \tag{3}
$$
In detail the two $x_{ij}g_k g_l$ terms cancel, as do the two $y_{ji}g_k g_l$ terms. The terms linear in $x_i$ have coefficient $g_{jk}g_l+g_{jl}g_k$ from the triples and the same from the pairs. The two coefficients at $y_j$ also agree. The two $x_i y_j g_k g_l$ terms cancel.

Now in the sum of (3) fix the singleton $l$. Its coefficient from the triples consists of all six orders of the other three letters, each once. Its contribution is $\prod_i g_i$ by (2). The four singleton choices cancel. In the pair terms fix an unordered partition $\{a,b\},\{c,d\}$ of the four letters. The four choices of first letter in each pair give exactly
$$
       (g_{ab}+g_{ba})(g_{cd}+g_{dc})=\prod_i g_i.
$$
The order $i<j$ simply decides which factor is written first. There are three such partitions. This proves the identity
$$
                             \partial_g F_4=\prod_i g_i.           \tag{4}
$$
No shuffle independence or uniformity at higher word levels is required.

## 4. The example

Take $f=(-1)^F$ with
$$
 F=F_4+\sum_{i\ge j} x_i y_j+
       \sum_{i<j<k}(x_i x_j y_k+x_i x_k y_j+x_j x_k y_i).
$$
The second term produces the elementary symmetric sums of degrees one and two on the singleton bits of $g$. For each of the four triples the last term produces the corresponding cubic, by cancellation of the terms linear in $x$. Consequently
$$
                    \partial_g F=1+\prod_{i=1}^4(1+g_i),
$$
which is zero just when the four singleton bits vanish. This proves §1. The very same derivative calculation on a smaller subset of letters yields the parity example in group crossing §8.

## 5. A smallest example on 4096 elements

The order comparisons in the construction can be replaced by **any orientation of the six pairs**. For each pair use $T_{ij}$ with $i$ the tail and $j$ the head. Replace $U_l$ by the sum over $i\to j$ on the complement of $l$, and $V_l$ by the reversed sum. The terms of length two can still use the original six numerical pairs, by (2). The projection is a congruence by (1). The right side of (3) is symmetric in $i,j$, so the square sign is unchanged.

On a cyclic triple with arrows $a\to b\to c\to a$, its $U_l$ is determined already by the first two layers, since
$$
          x_{abc}+x_{bca}+x_{cab}=x_{ba}x_c+x_{cb}x_a+x_{ac}x_b.
$$
Sorting the positions on the right, each order on the left occurs once and every other order twice. On a transitive triple the commutator construction of §2 works using its own order. Reverse just $1\to4$ in the original numerical order. Exactly the triples containing both $1$ and $4$ are cyclic. Consequently the image has $4+6+2=12$ independent bits. The two central bits are for missing letters $1,4$, respectively. This group is a quotient of the fourteen-bit example. Reversing the arrow changes each affected $U_l$ to a sum determined by the two lower layers.

By [parity rigidity §§1–8](parity-rigidity.md), any finite group attaining $e=1/16$ has order divisible by $4096$. Thus this realizes the least possible order, and (1) of group crossing is sharp even restricted to groups of nilpotency class three. The rigidity proof only uses the fourteen-bit construction of §§2–4 as an auxiliary lift, so the order argument is independent of this compression.

## 6. The least monochromatic probability at the parity minimum

In the limit $e\to1/16$, the monochromatic probability $p$ satisfies
$$
                         \liminf p\ge1/64 .                        \tag{5}
$$
This is attained exactly at order 4096. In particular a sequence minimizing parity cannot have $p=o(1)$.

For necessity let $K=\ker\pi$ from [parity rigidity (1)](parity-rigidity.md). Restrict the step $g$ to $K$. With probability $1-o(1)$ the product of the four signs is positive. For this restricted choice the four adjacent pair products each have nonnegative mean by averaging the free step on a coset. The same holds for the matched pair $f(x,y)f(xg,yg)$ by averaging over the orbits of simultaneous right translation by $K$. The remaining pair agrees with the matched product except with probability $o(1)$. The expansion of eight times the monochromatic indicator is one plus the six pair products plus the fourfold product. Thus the conditional probability is at least $1/4-o(1)$, proving (5). In fact outside $K$ the monochromatic probability is $o(1)$ in full units, again by (1).

For sufficiency use the twelve-bit example of §5. Its $K$ is elementary abelian on the six pair bits and the two free triple bits, by (1) at zero singleton bits in both factors. Choose one lift $x_r$ of each $r\in\mathbb F_2^4$ and write $x=x_r a,y=x_s b$ in right $K$ coordinates, $a,b\in K$. On every pair of cosets, the exponent of §4 has the form
$$
       F(x_r a,x_s b)=c_{rs}+L_{rs}(a)+M_{rs}(b)+C(a,b),
$$
where $L_{rs},M_{rs}$ are linear. Indeed the pair and triple readings are affine in $a$ or $b$ separately, by (1)–(2) and the cyclic-triple formula in §5. Only the two-by-two word terms couple them. In $C$ the coefficient of $a_{\{i,k\}}b_{\{j,l\}}$ for disjoint pairs is the parity of the number of arrows from the first pair to the second. For $12|34,13|24,14|23$ these numbers are respectively $3,2,2$ with the arrow $4\to1$. Reversing the part order preserves parity. Hence
$$
                     C(a,b)=a_{12}b_{34}+a_{34}b_{12}.
$$
It is alternating and its image in the dual is $W=\langle e_{12}^*,e_{34}^*\rangle$.

Multiply rows by $(-1)^{\lambda_r(a)}$ and columns by $(-1)^{\mu_s(b)}$ for linear functionals on $K$. This preserves every square product. In $K^*/W$ there are 64 choices. First choose each $\lambda_r$ to make $L_{rs}+\lambda_r$ nonzero modulo $W$ at all $s$, avoiding at most 16 values. Then choose each $\mu_s$ to make $M_{rs}+\mu_s$ nonzero and distinct from $L_{rs}+\lambda_r$ modulo $W$ at all $r$, avoiding at most 32 values. For fixed $a,b$ and uniform $g\in K$, the row and column changes in the exponent are now two independent linear functionals of $g$. Their classes are exactly the two chosen nonzero distinct classes, since the $C$ terms lie in $W$. Therefore the three signs at the start and its two neighbours agree with probability $1/4$. The fourth is forced by positive parity. All steps outside $K$ have negative parity. This gives $p=1/64$ as claimed.

The number $1/64$ is the sharp conditional conclusion at the extremum of $e$. There is no assertion of a universal lower bound of this size for $p$ under arbitrary signings.

## 7. Scope of the checks

[DATA] [Word checker](check_quarter_words.py), seed 1157985. Boolean polynomial arithmetic checked the mixed derivative and associativity as four symbolic identities on the two coordinate systems. An independent walk using subsequences checked 81,920 generator edges. The step test used each of the 4096 and 16,384 steps with a sampled base and found 256 and 1024 positive products, respectively. The determinant test used 131,072 quadruples of singleton vectors and 512 basis tests. [Fibre checker](check_parity_fibres.py) checked all 256 pairs of cosets, 16,384 bilinear entries, 4096 shifts of the two linear forms, and all 3264 distinct resulting frequency pairs, each with 64 common zeros in the kernel of size 256. The symbolic checks and sampled evaluations have different coverage.

[LEAN, local] [QuarterWords.lean](QuarterWords.lean) checks six bit identities for the separated terms, pair partitions, quartic, commutator, cyclic triple and lower terms. Local Lean 4.36 used only permitted axiom dependencies. These checks do not formalize the group or the extremal statements.

[LITERATURE] The degree-three comparison sign is the octonion formula cited in [group crossing §8](group-crossing.md), see [Morier-Genoud and Ovsienko, p. 3](https://arxiv.org/pdf/1003.0429#page=3). Their subsequent [work on cubic forms](https://arxiv.org/abs/1304.0949) concerns related questions on binary vector spaces. The nonabelian quartic construction and minimality argument here are local derivations. No priority claim is made.
