# Physical tag choices at the four-colour minimum

[Provisional hand deduction from [shifted planes](shifted-planes.md) and its transfer inputs. The finite cube tests below are separate.] The matrix and offset description of the score forgets some information about the colours of individual blocks. The following describes the remaining choices in the same random three-tag model.

## 1. Statement

Let $V$ be the growing binary space, $N=3(|V|-1)$, $G=\mathbb F_4$ with $u^2+u+1=0$. Up to a permutation of the four colours, use the following data.

* Take a surjective linear projection $t:V\to\mathbb F_2^4$ with kernel $K$. Write $g(x)=u$ when $t(x)=0$, and $g(x)=1+u(t_1t_2+t_3t_4)$ otherwise. For a line $L$ put $b_L=\sum_{x\in L}g(x)$.
* At every base point choose an arbitrary numbering $v_x$ of its three physical tags by $G^*$. Choose any subset $D\subset K\setminus\{0\}$ and two distinct **nonzero** colours $i,j$. Let $\sigma$ be the transposition of $G^*$ fixing $(i+j)u$.
* For a colour $c$ read a tag at $x$ using $\sigma v_x$ when $x\in D$ and $c\in\{i,j\}$. In all other cases use $v_x$. Give a transversal block colour $c$ when the sum of its three readings in that colour equals $c b_L$. The intrafibre colours are arbitrary.

With high probability the following holds in the sense of sequences. A four-colouring has $o(N^3)$ monochromatic seven-point nonsails and $(1895/746496+o(1))N^3$ monochromatic sails if and only if it differs on $o(N^2)$ blocks from a rule of this form. In particular at the minimum one colour has asymptotic density $2/9$ and each of the others has density $7/27$ in the convention $6|\mathcal A|/N^2$. No density hypothesis is needed. The subset $D$ cannot in general be discarded.

## 2. Necessity

Apply the simultaneous comparison, repair and chart normalization of [four-palette §§1–5,8](four-palette.md). The colouring is within $o(N^2)$ actual blocks of exact tests. Each physical fibre has either the same numbering in all four tests, or one fixed pair of tests altered by a common transposition, on a minority set $D_0$. The pair, transposition and reference numbering can be taken simultaneously for the whole space. The transposition depends on the system, not on the point. In this normalization the constants of the four tests are permutations on every line. Apply the deterministic stability conclusion of [shifted planes §5](shifted-planes.md). Up to a common linear output change, colour relabelling and a change of basis on the base, the four line constants are $c b_L$ on every line avoiding a set $E$ of $o(|V|)$ points. Linear shears used to normalize the point omissions do not change these constants. Changing the output coordinates conjugates the common transposition.

We may ensure the altered pair omits zero. Otherwise at each altered point change its reference numbering by the transposition and use the complementary pair instead. This preserves all four readings. The sum of the two colour labels is unchanged since the sum of $G$ is zero. Denote the resulting pair by $i,j$ and the transposition's fixed letter by $a$.

On every mixed line avoiding $E$, the two role permutations of constants force
$$
                              (i+j)b_L=a .                         \tag{1}
$$
Indeed, the normalized constants in the other role apply the transposition at just $i,j$, so the set of their two letters is invariant. Two distinct letters in $G$ form such a pair precisely when their sum is $a$, since the transposition extends linearly fixing zero.

Enlarge $E$ to remove the points whose omissions were changed by the deterministic stability step if they have not already been included. To ensure that every pair we use also has its sum outside $E$, omit bad edges rather than assuming that the remaining point set is a subspace. At each point outside $E$ at most $|E|$ neighbours are lost for this reason. Each projection fibre has size $|V|/16+O(1)$. Write $b_*=a/(i+j)$. Pairs whose line multiplier differs from $b_*$ must have identical alteration status provided the line avoids $E$.

If $b_*\ne u$, every kernel point and every outside point are linked by this last test whenever their sum is good. Any two outside points have a common good kernel neighbour and any two kernel points have a common good outside neighbour, by the fibre sizes. Thus all remaining statuses coincide. If $b_*=u$, two points with distinct nonzero projections have multiplier $1$ or $1+u$, giving the same test. Any two outside points have a common good neighbour in a third nonzero projection fibre. Hence all good outside points have the same status in this case too. Since $D_0$ is a minority, that common outside status is unaltered. All alterations off $E$ therefore lie in $K$, and if any remain then $a=(i+j)u$. Correcting the rules on lines meeting $E$ costs only $o(N^2)$ block edits. This gives exactly the rule of §1, with $D$ possibly empty.

## 3. Sufficiency

Any line containing an altered point has $b_L=u$. For these lines the altered sum differs from the original sum by either zero or $a$, independently of which of $i,j$ is being tested. This is because $v+\sigma(v)$ is either zero or $a$. The change by $a$ simply interchanges the two values $i u,j u$ and preserves the two-element set. The other tests are unaffected. Hence the four tests still partition all potential tag triples.

For any one colour give the actual vertex of tag $s$ at $x$ the label $(x,v_{c,x}(s)+c g(x))$ in $V\times G$. This is injective and every selected transversal block has zero label sum. The two private points of a monochromatic seven-point nonsail of transversal blocks would have equal labels by summing the four equations, which is impossible. The score for sails is unchanged since each colour still uses a bijection on each fibre. The number of potential successful assignments is calculated separately for each colour. The formula for count and the uniform concentration follow from four-palette §6. The same marginal concentration gives the densities since exactly the zero colour uses six of the 27 cells and all others use seven. Changing $o(N^2)$ blocks affects at most $o(N^3)$ counts by the one-block bound, including the negligible intrafibre contribution.

## 4. A quantitative distinction on actual blocks

Consider the comparison family of **common** numberings at all points, with the four line constants given by any four point omissions whose sums form permutations on all lines. In particular this covers all admissible matrix and offset rules using common numberings. For a rule of §1 let $\delta=|D|/|V|$. With high probability its distance to every rule of this comparison family, measured in actual block edits divided by $N^2$, is at least
$$
                            5\delta/72-o(1).                       \tag{2}
$$

There are exactly $|D|(|V|-|K|)/2$ lines with an altered kernel point and two outside points. On any such line normalize the common reference numbers, divide the output sum by $u$, and scale the three reference letters together with the colour names so that the altered pair is $2,3$ with sum 1 in binary notation. The rule on the full cube is ordinary binary addition, with outputs 2 and 3 swapped when the first input differs from 1. The [cube checker](check_kernel_charts.py) compares this to every output permutation applied to the sum of three independently permuted input letters. Among the $6^3\cdot24$ comparisons the minimum distance on the 27 cells is four, attained six times. This local normalization concerns only the potential cube.

Every cell occurs with probability $1/3$. For fixed rules the mismatch count is a sum of independent bounded contributions from lines. The log size of the two global families together is $O(|V|)$, including choices of the projection and $D$. Thus the actual counts differ from their expectations by $o(N^2)$ simultaneously by bounded differences and a union bound. The factor in (2) is $(4/3)(15/32)/9$. The argument imposes no independence between the selected rules and the eventual random tables. It does use the global size bound, so it does not extend to an arbitrary output permutation chosen separately on each line after seeing the table. Taking $D=K\setminus\{0\}$ gives separation at least $5/1152-o(1)$ in the stated units despite attaining the same minimum.

