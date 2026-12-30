# A strict global gap below half for the prescribed-set problem

[Proof modulo finite vector Ramsey, provisional, priority independent review]

## 1. Statement

There are absolute $\varepsilon,\rho>0$ such that in every sufficiently large binary projective Latin lift, every four-colouring and **every** prescribed set $A$ of at least $(1/2-\varepsilon)M b$ points satisfy the conclusion of [masked transversals (1)](masked-transversals.md). This includes the extra requirement of a retained opposite point on the spoke of the middle hit. The number $\varepsilon$ is qualitative here. The [one-third construction](third-mask.md) shows that the corresponding threshold is at least $1/3$. This gap concerns neighbourhoods with three possibly different centres, not the BES half-density question.

In the test use a uniformly ordered transversal base line and a uniform actual block on it. The two outside hits must be in $A$, and all three hits must have at least $\rho b$ partners from $A$ in their own colour over a uniform external base point. The middle hit must count only partners for which the third point on its spoke also belongs to $A$. The lower bound on the test probability is $\rho$. The designation of the two outside hits is a part of this sampling, so all three choices of the remaining hit can be tested at bounded cost.

Suppose this is false, with total density at least $1/2-o(1)$ and vanishing test probability at cutoff $\theta b$, $\theta\downarrow0$. By [masked obstruction §6](masked-obstruction.md), the mean positive excess of the fibre mask densities over $1/2$ tends to zero. Indeed otherwise some fixed positive fraction exceed half by a fixed margin. Consequently the densities tend to $\alpha=1/2$ in mean absolute deviation. On growing homogeneous binary subspaces the densities can therefore be taken uniformly $\alpha+o(1)$, with every ordered individual test probability $o(1)$. Use the simultaneous fixed-dimensional record selection of [heavy transversals §2](heavy-transversals.md) with the records below, taking the counterexample sufficiently far along at each stage. All roles from now on use reduced row order.

## 2. Supports for all ordered pairs of retained positions

Call the members of $A$ retained. At an actual point in position $i$ on a line and for each $j\ne i$, use the support $U_{ij}^c$ indicating at least $\theta b$ partners in colour $c$ among the retained points of position $j$. Also use the joint support $J_i^c$ indicating at least $\theta b$ blocks in that colour with **both** other positions retained. All are functions of one hit. Record on each subspace the joint law of these indicators at each hit on all incident lines, including the retention bit. Also record the joint law of the colour and the three retention bits on each individual line. These are bounded lists at fixed dimension. In particular all limiting statements on any one line of a given type are uniform throughout the selected spaces.

Here are the list details because a hit on the transversal need not be retained even though both its target positions are. Use the same three rows as [grouped transversals (2)](grouped-transversals.md). In dimension $2m$ write $T_j=e_1+\cdots+e_j$, $P=T_m+e_1$ and fix $B=(e_1,P,T_m)$. The hit directions on the three rows are
$$
\begin{array}{c|c|c|ccc}
 &h&\text{indices}&1&2&3\\ \hline
 a & e_1+e_j &m<j\le2m &13&21&31\\
 b & T_j &2\le j<m &13&23&31\\
 d & P+e_j &m<j\le2m &12&13&32
\end{array}                                                            \tag{1}
$$
First take two retained inputs at 1 and 3. Use directional supports at those inputs and joint supports at 2 in rows $a,b$. The outside equality argument of masked obstruction §6.1 applies with these masks. In particular, conditional on a uniform retained source, the external averages at 1 and 3 in each row are $1/2$ almost surely in the limit, for every colour. The masked pair colour masses are $1/4$. We will use the two half averages also in samplings where **only one** of these positions is a prescribed retained input. This is valid for the indicated position since its empirical average depends only on its own actual point and its conditional law at that position remains uniform in its mask.

Now take retained inputs 1 and 2. In rows $a,d$ use the directional supports at these two inputs and **joint** supports at 3. In row $a$, the first average is half, the second is positive on the true colour since position 1 is retained, and the third is positive there since positions 1 and 2 are retained. The limiting pair sums are at most one by the same empirical argument. Thus the average of the $21$ supports is at most half there. In row $d$, the second average is half under retention at 2 because its external support list has the same first two moments as the role-1 list of row $a$. The first and third averages are positive on the true colour because the first targets 2 and the third uses the joint support. Thus the average of the $12$ supports is at most half there.

In detail, for any of the lists with a corresponding own-line support $U$ (directional or joint), the limiting reference law at its hit satisfies $\mathbb E[U\mid R]=R$ for the external average $R$. This follows from the equal products on distinct sublists in grouped transversals §2. For the unprescribed position its own-line support is the joint one, the reference law is unrestricted and $U=1$ implies $R>0$ in that law. This implication transfers by bounded domination to the two-mask transversal. The external paired means factor in $L^2$ before conditioning, first using the independent input law at each pair, then the bounded cost of the two masks. On the true colour all three own supports used for positivity are active by the degree cutoffs. The forbidden all-positive event implies $R_i(R_j+R_k-1)\le0$ by [heavy transversals (3)–(4)](heavy-transversals.md). No product law conditional on the actual colour was assumed here.

Use the $12$ average from row $d$ and the $21$ average from row $a$. On a given colour both own supports are active and the two averages are at most half. Hence the probability of this colour under the two retained inputs is at most the product of the two expectations of $R1_{\{R\le1/2\}}$ under independent retained inputs. Each is at most $1/2$. Summing over colours forces equality and both averages equal half. For retained inputs at 2 and 3 the same proof uses row $b$ for $23$ and row $d$ for $32$, with joint supports at 1. This proves for each pair of retained inputs the quarter colour masses, half support sizes and the rectangle approximation to the actual colour event in that pair.

Write $F_{ij}^c=2U_{ij}^c-1$. At a retained hit any one such sign has mean $o(1)$ and has inner product $o(1)$ with any one sign on another incident line. Indeed the six half averages just proved give precisely the six replica types of [grouped transversals (5)](grouped-transversals.md), on the retained source law. The fixed-line replication there is unchanged. For opposite directions on one pair of positions the two four-sign patterns are balanced, and their patterns modulo global sign use disjoint subsets of the three complementary pairs. This follows by the same rectangle integration as in grouped transversals §7.

## 3. Equality in the charge at a given pivot role

For a fixed base point $p$ and a growing family of lines through it, all with $p$ in position $i$, let $d_B^c(y)$ be the degree divided by $b$ at a middle input $y$ over $p$, counting blocks in colour $c$ whose other two points are retained. Here "middle" means the unprescribed position of the test, not necessarily role 2. Put $W_B^c=J_i^c=1_{\{d_B^c\ge\theta\}}$. As in [masked obstruction (3)](masked-obstruction.md),
$$
       \mathbb E d_B^c=\alpha^2/4+o(1),\qquad
       \mathbb E(d_B^c-\alpha/2)_+=o(1),\qquad \alpha=1/2.              \tag{2}
$$
The second bound uses the support towards the other retained endpoint on that line. Order the family so the charge is directed from earlier $B$ to later $D$. Suppose the upper bound
$$
                    \mathbb E_{B\to D}\mathbb E W_D^C(Y_B)
                                 \le1/4+o(1)                            \tag{3}
$$
holds also on its first and second halves separately. Here $Y_B$ is the actual point over $p$ and $C$ the true colour when generating $B$ from its independent retained pair. The average is uniform over unordered pairs with the indicated orientation.

The proof of masked obstruction §6.4 gives lower bound $\alpha/2-o(1)$ on each half. Since this is $1/4-o(1)$, every variance in its Jensen step tends to zero. Thus in either half
$$
              \frac1{\#\text{lines in the half}}\sum_B d_B^c
                               =\alpha^2/4+o_{L^2}(1)                  \tag{4}
$$
for each $c$, in the unrestricted law of $y$. In fact after allowing equal lines the lower bound is $2/\alpha^3$ times the sum over colours of the squared norms of these averages, up to $o(1)$, and (2) fixes all four means.

The upper bound on the whole family and the lower bounds on the two halves imply (3) on the cross pairs. For those pairs the exact charge, up to $o(1)$ from the two mask proportions, is
$$
       \alpha^{-2}\sum_c\mathbb E_y
           \big(\mathbb E_{B\text{ first}}d_B^c(y)\big)
           \big(\mathbb E_{D\text{ second}}W_D^c(y)\big).
$$
By (4) it equals $\tfrac14\sum_c \mathbb E_{D\text{ second},y} W_D^c(y)+o(1)$. Each support has mean at least $\alpha/2-o(1)=1/4-o(1)$ by (2). Therefore each such mean tends to $1/4$. These are single-line records. Uniformly at lines in role $i$ we obtain
$$
 \mathbb E|d_B^c-(\alpha/2)W_B^c|=o(1),\qquad
 \Pr(C=c,\ \text{all three points retained})=\alpha^3/4+o(1)           \tag{5}
$$
in the unrestricted laws. The first uses (2) and the loss below the cutoff. The second follows by integrating (4) on the retained subset over $p$, then using the common single-line record.

## 4. First pivot family and alignment

Take $p=e_n$ in growing dimension $n$ and use the prefix-ordered family of masked obstruction §6.2. The two inputs are the retained roles 1 and 3. One of these two roles has a fixed complementary pair on the direction towards the other. The proof of (3) there applies directly, with either half of the same ordering as well. This gives (5) at role 2.

We deduce the following identities in the limiting single-line records, on each respective retained input:
$$
                        F_{12}^c=F_{13}^c,\qquad
                        F_{32}^c=F_{31}^c                               \tag{6}
$$
for all colours. To check the first, the count at a retained middle point $y$ using both other masks and colour $c$ is bounded, in the normalized degree, by
$$
          (|A_1|/b)\Pr(U_{12}^c=U_{13}^c=1\mid\text{retained at 1})
$$
up to an error of vanishing mean, since the total loss outside either support is at most $2\theta$ in the unrestricted input law. The first part of (5) makes that degree $\alpha/2+o(1)$ in mean absolute error on the active set. The second part gives this active set positive limiting mass within the retained middle points. Thus the two half-size supports have intersection of size half. The same proof at 3 gives the second identity.


## 5. A second family with the pivot in role 1

Use $p=e_1$ and the lines through $p$ with other generator $v_j=e_j+\cdots+e_n$, $2\le j\le n$. For $j<k$ the three-space has reduced rows $p,v_j+v_k,v_k$. In the Fano shorthand the two lines are $D_2=(1,6,7)$ and $D_1=(1,4,5)$ respectively. We choose a single ordering of all lines, either increasing or decreasing $j$, using the rule below. The unprescribed position is 1. Denote the two independent retained inputs on $B$ by $Y,Z$ in roles 2 and 3. The four spoke directions from those inputs to the two ends of $D$ are
$$
\begin{array}{c|c|c|cc}
   B & D & (h,h')& Y & Z\\ \hline
   D_2 & D_1 &(4,5)&(32,21)&(32,31)\\
   D_1 & D_2 &(6,7)&(23,23)&(12,13).
\end{array}                                                            \tag{7}
$$
In a fixed row of (7) denote by $K_Y^c$ the product of the two signs at $Y$ towards $h,h'$, and similarly for $K_Z^c$. Both have mean $o(1)$ for every fixed $c$ by §2. We need an upper bound under the actual colour, which could depend on the signs.

The Cauchy argument of masked obstruction §6.3 gives the following reduction. On $W_D^C(Y_B)=1$ the signs at $Y,Z$ must be opposite for each endpoint of $D$, up to vanishing probability in the average over the ordered pairs. Indeed the all-positive event is forbidden. For each fixed $B,c$ take as independent reference inputs one retained point and the unrestricted pivot. Test the common event of true colour $c$ with the other input retained against a sign at the first input times the joint support at the pivot. As $D$ varies, the signs on distinct lines at the first input have inner products $o(1)$ by §2. The lines are distinct since any one line through that input contains at most one chosen endpoint across the other lines through the pivot in the family. To verify the last assertion directly, all $v_j$ have first bit zero, all $p+v_j$ have first bit one, and no three distinct suffix vectors sum to zero. A collision would require the sum of two chosen endpoints to be the first input, which after ignoring the first bit would contradict this independence. Summing absolute correlations therefore costs $o(m)$ for a family of size $m$. Applying this at each input and adding the two signed means excludes the all-negative event as before.

Write $F_Y^c(h),F_Z^c(h)$ for the external signs. In the independent masked input law the probability that the signs are opposite at both centres in the true colour is
$$
  \tfrac14\left(1-\mathbb E[F_Y^C(h)F_Z^C(h)]
                 -\mathbb E[F_Y^C(h')F_Z^C(h')]
                 +\mathbb E[K_Y^C K_Z^C]\right).
$$
The two single-centre products have mean $o(1)$ by replacing each colour with the rectangle on $B$ and using §2. We show the last mean is $o(1)$ as well.

* If the direction 13 uses more than one complementary pair, 31 uses just one, say $P$. By (6), 32 also uses $P$, and 21 must use $P$ because 12 uses the other two. Choose the first row of (7). Each product $K_Y^c,K_Z^c$ is independent of the colour up to vanishing exceptional probability. The assertion follows by independence of $Y,Z$ and the individual zero means.
* If direction 13 uses a single complementary pair, choose the second row. Here $K_Z^c$ is independent of $c$ up to vanishing error by (6). Write $G_Y^c=F_{23}^c$ and $G_Z^c=F_{32}^c$ on $B$. The required mean after rectangle replacement is
$$
        \tfrac14\sum_c \mathbb E[(1+G_Y^c)K_Y^c]\,
                         \mathbb E[(1+G_Z^c)K_Z^c]+o(1).
$$
The separate means of the $K$ terms vanish. The remaining dot product is zero as follows. In the four colour coordinates, the vector $(G_Y^c K_Y^c)_c$ is the product of three sign patterns of direction 23. This direction uses at most two complementary pairs since direction 32 uses at least one. Three factors from at most two pairs multiply to a pattern from one of the same pairs, up to global sign. The pattern of $(G_Z^c K_Z^c)_c$ belongs to a complementary pair of direction 32 since the multiplier is constant over the colours. Distinct complementary pairs are orthogonal. This identity holds for any two supported patterns, so also for the dot product of their expectations.

Both reductions apply to the full ordered family and either half. This proves (3) and hence (5) at role 1 as well.

## 6. The incompatible conditional probability

On a single line generate the block from retained inputs in positions 1 and 2, and condition on colour $c$. Denote by $H$ the event that the remaining point in position 3 is retained. The second assertion of (5) shows that its probability tends to $\alpha=1/2$, since the conditioning event in the unrestricted law has mass tending to $\alpha^2/4$.

For $i=1,2$ let $W_i$ be the joint support $J_i^c$ of the actual input on this line. On the conditioned event, $H$ implies $W_i=1$ up to vanishing probability by the cutoff. In the other direction, the fraction at the input with the opposite generating point retained and colour $c$ is at most $\alpha/2$ up to vanishing mean positive excess. Indeed the opposite input lies in its own half-size directional support except for the cutoff loss. By (5) at role $i$ the portion with both other points retained on $W_i=1$ already has this whole size up to vanishing mean error. Thus $H$ differs from $\{W_i=1\}$ with probability $o(1)$ under the conditioning, for both $i$.

But the conditioned input law is within $o(1)$ total variation of the product of the two retained input laws restricted to their respective directional supports towards each other. In that product $W_1,W_2$ are independent. Their probabilities tend to $1/2$ and their disagreement must tend to $1/2$, contrary to the two approximations to $H$. This proves §1.


## 7. Components checked

The [checker](check_two_pivots.py) passed 2,278 comparisons of suffix lines and 9,112 distinct-spoke checks, 12,816 products of admissible sign patterns with a deliberate change of direction as a negative control, and 35,072 indicator-matrix tests of the two conditional approximations.

