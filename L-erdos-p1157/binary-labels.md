# Approximate abelian labels on dense partial Latin squares

**Later argument.** [Paired directions §§6–8](paired-directions.md) gives the cubic count in all three orientations with $8\epsilon<\sigma$ and just one separated part, via tetrahedron removal. For the relation alternative of §9 one may take $L=8$.

**Binary update.** [Binary six §§6, 9–13](binary-six.md) gives $6\epsilon<\sigma$ in exponent two with just one separated part, and stronger bounds under Hamming hypotheses. The mod-two argument does not give (17) at length six over the integers.

**Main result.** For arbitrary abelian groups with a translation-invariant metric see §8, using §§2 and 7. Approximate additive labels with separation on just one part force cubic box counts. For exponent two, §§1–4 give the stronger intercalate conclusion. The application to missing triangles is in §§5–7.

[PROOF mod DHJ, local draft, unrefereed] This is a metric version of a positive-density counting criterion. It applies even when the error is too large to round all labels to exact elements of a common finite quotient of order $O(n)$. We give the covering argument directly. The external input is [D. H. J. Polymath, Theorem 1.4](https://arxiv.org/pdf/0910.3926#page=2) for alphabet size four.

## 1. Statement

Let $E\subset X\times Y\times Z$ be a partial Latin square with all parts of size at most $n$ and $|E|\ge\alpha n^2$. Give the vertices labels $u_x,v_y,w_z$ in any abelian group of exponent two with a translation-invariant metric, possibly depending on $n$. Suppose
$$
 \|u_x+v_y+w_z\|\le\epsilon_n=o(1)
 \quad ((x,y,z)\in E),
 \tag{1}
$$
where $\|g\|$ denotes distance from zero. Suppose the labels in each part are separated by a fixed $\sigma>0$ within that part. Then there are $\Omega_\alpha(n^3)$ ordered choices of distinct rows $x,x'$ and distinct columns $y,y'$ with all four positions occupied, satisfying
$$
 z(x,y)=z(x',y'),\qquad z(x,y')=z(x',y).
 \tag{2}
$$
In particular there are cubically many intercalates. One can first pass to any positive-density subfamily on which the hypotheses hold. Bounded cluster sizes in place of separation suffice, with constants depending on the bound. Indeed if each vertex has at most $L$ other vertices within distance $\sigma$, greedily colour each part in $L+1$ colours to obtain separation within colours. Keep a densest triple of colour classes.

The proof is finite at fixed density. By scaling the metric one may set $\sigma=1$. Below all estimates are eventually in $n$ and we write $\epsilon=\epsilon_n$. For a fixed integer $k$ a covering by $O(n)$ balls of radius $O_k(\epsilon)$ will have its **number** of balls bounded independently of $k$ whenever explicitly indicated. The radii need only tend to zero at each fixed $k$.

## 2. A set of rows with few pair sums

Discard rows of degree less than $\alpha n/2$, retaining at least $\alpha n^2/2$ edges. Use the graph of occupied positions. Call a pair of rows poor if they have fewer than $\delta n$ common columns, with $\delta>0$ sufficiently small in terms of $\alpha$. The sum over columns of the number of ordered poor pairs in their neighbourhoods is at most $\delta n^3$. At least $\alpha n/4$ columns have degree at least $\alpha n/4$. Thus some such column sees at most $4\delta n^2/\alpha$ poor pairs. In its neighbourhood of size $m$ retain the rows incident there with at most $m/4$ poor partners. At least $m/2$ rows remain by the choice of $\delta$.

Write $A$ for the labels of the remaining rows. For any two of their rows there are $\gg_\alpha n^3$ walks of length four between them, by choosing a middle row in the original neighbourhood good with both and then two common columns. Their four output labels sum to within $4\epsilon$ of the two end labels' sum, since the internal labels cancel. At fixed first row, the four outputs recover the walk by linearity. Therefore a set of pair sums more than $8\epsilon$ apart has size $O_\alpha(n)$, by disjointness of the lists of output quadruples witnessing the chosen representatives. Consequently $A+A$ can be covered by at most $C n$ balls of radius $8\epsilon$, for a constant $C=C(\alpha)$.

## 3. Covering all fixed sums with a common constant

Assign every ordered pair from $A$ to a covering centre in §2. For some constant $c>0$, at least half the pairs are in classes of size at least $cn$, by counting the smaller classes. Choose $a_*\in A$ with a set $D\subset A$ of $\gg_\alpha n$ partners in large classes. For every $a\in D$, $a+a_*$ has at least $cn$ representations to accuracy $16\epsilon$ as $x+y$ with $x,y\in A$.

We first cover $4D$ by $O_\alpha(n)$ balls of radius $192\epsilon$. For $a_1,\ldots,a_4\in D$, independently select such representations $x_i+y_i$ of $a_i+a_*$. Record instead the four centres $p_i$ covering
$$
 y_i+x_{i+1},\qquad x_5=x_1.
$$
The sum of the $p_i$ differs from $\sum a_i$ by at most $96\epsilon$. For fixed $a_i$ and centres the representations have at most $n$ possibilities. Given $x_1$, its partner $y_1$ is unique by separation, then $x_2$ is unique, and so on. Thus every chosen representative sum has at least $c^4 n^3$ centre tuples. Sums at distance greater than $192\epsilon$ have disjoint lists. Since there are at most $(Cn)^4$ tuples the covering follows. This cyclic change of pairing avoids invoking an exact sumset inequality at a nonzero error scale.

Take a maximal list $P\subset 3D$ such that distinct translates $p+D$ have mutual distance greater than $384\epsilon$. Their union lies in $4D$, and points in the same translate are already separated. Thus $|P|=O_\alpha(1)$ by the preceding covering. Maximality gives
$$
 3D\subset P+2D+\mathrm{Ball}(384\epsilon).
$$
Here $kD$ denotes sums of $k$ elements and all balls in set inclusions are centred at zero. Induction and the exponent-two property give, for every $k\ge2$,
$$
 kD\subset \langle P\rangle+2D+\mathrm{Ball}(384(k-2)\epsilon),
 \qquad |\langle P\rangle|\le 2^{|P|}.
 \tag{3}
$$
Since $2D\subset A+A$, this covers $kD$ by at most $C_1 n$ balls of radius $O_k(\epsilon)$ with $C_1$ independent of $k$. The cases $k=0,1$ are immediate.

Keep the rows labelled by $D$ and columns with at least $\alpha |D|/4$ neighbours in those rows. This retains $\gg_\alpha n^2$ edges by the minimum degree in §2. Write $B$ for these columns' labels. A maximal set of columns having pairwise disjoint output sets on $D$ has size $O_\alpha(1)$, since each has $\gg_\alpha n$ outputs. Every remaining column shares an output with one of them. By (1),
$$
 B\subset P'+2D+\mathrm{Ball}(2\epsilon)
$$
where $P'$ comprises the selected column labels. Thus $B+kD$ and $D+kD$ can both be covered by $C_2 n$ balls of radius $O_k(\epsilon)$, with $C_2$ independent of $k$.

## 4. A dense array by a collision of two independent samples

Write $E_0\subset D\times B$ for the retained labelled positions. Take a uniform $(a,b)\in E_0$ and independent uniform $g_i,g_i'\in D$ for $1\le i\le m$, where $m$ is a fixed integer to be chosen. Put $h_i=g_i+g_i'$ and index an array by $u,v\subset[m]$. Mark $(u,v)$ when
$$
 \left(a+\sum_{i\in u}h_i,\ b+\sum_{i\in v}h_i\right)
 \tag{4}
$$
is within $R_m\epsilon$ in each coordinate of a point of $E_0$, for a sufficiently large $R_m$ depending only on $m$ and the fixed density. The point is unique by separation.

For any fixed $u,v$, instead use just $g_i$ in (4). The result belongs to a product of the covers in §3. Assign it to one of at most $C_2^2n^2$ bins, each of coordinate diameter at most $R_m\epsilon$. An independent copy using $(a',b')$ and $g_i'$ lands in the same bin with probability at least $1/(C_2^2n^2)$ by Cauchy–Schwarz. This collision requires that the original (4), with $h_i$, lie within tolerance of $(a',b')$. Conditional on $(a,b),g_i,g_i'$, the latter event has probability at most $1/|E_0|$ times the mark indicator. Thus each position has marking probability at least $|E_0|/(C_2^2n^2)\gg_\alpha1$, uniformly in $m$. No independence between the two shifts in (4) has been used.

Choose $m$ by density Hales–Jewett at half this uniform lower density. With probability bounded below the array has at least that density. Reading a position as the word of pairs of membership bits gives a marked line
$$
 (u,v),\quad (u\cup I,v),\quad (u,v\cup I),\quad (u\cup I,v\cup I)
$$
for a nonempty $I$ disjoint from $u\cup v$. On a marked line the near rows and columns actually form a rectangle by separation. The sum of the two row labels and the sum of the two column labels are both within $2R_m\epsilon$ of $\sum_{i\in I}h_i$. Therefore each pair of opposite output labels has distance at most $(4R_m+2)\epsilon$. They coincide by separation.

For a fixed line the probability of a repeated row or column is $O_\alpha(1/n)$ on the marked event. Condition on all directions except one $g_i$ for $i\in I$. A repeat forces that generator into a prescribed ball of radius $2R_m\epsilon$. For any prescribed ordered rectangle the same argument determines at most one $g_i$ by the row sum. Given all generators its first position determines at most one initial element of $E_0$. Thus the atom bound is $1/(|D|\,|E_0|)=O_\alpha(n^{-3})$. There are only boundedly many candidate lines. This proves (2).


## 5. An auxiliary table on missing pairs

Use the half-density assumptions and the notation of [reverse words](reverse-words.md). Here the parts are $X,Y,Z$ and the three shadows $F,G,H$ are on $XY,XZ,YZ$. We claim that if
$$
 K_3^Y=o(1),\qquad \|\widehat G\|_{\rm op}=O(n^{-1/2})
 \tag{5}
$$
for the normalized kernel, and if **one** of the following additional conditions holds, then
$$
 \lim_{\delta\downarrow0}\limsup_n
 \Pr_\tau(m(a,b,c)\le\delta n)=0 .
 \tag{6}
$$
The probability is over the actual triangles (5) in the reverse-words note.

* At least one of $\widehat F,\widehat H$ has normalized operator norm $O(n^{-1/2})$.
* Distinct columns of $\widehat F$, or distinct rows of $\widehat H$, have normalized inner product at most $o(1)$ uniformly.

Thus in this regime small reversal probability requires concentration on multiplicities of linear order, in the precise sense (6). In particular, single preimages cannot have positive mass.

Suppose (6) fails. Along a subsequence take $u_n\to0$ with a fixed positive mass of triangles having $m\le u_n n$. By the argument for (23) in [reverse words §10](reverse-words.md), which through (23) uses only (5), there are $\Omega(n^3)$ triangles
$$
 (a,s,t),\quad(r,b,t),\quad(r,s,c),\qquad F(a,b)=G(a,c)=H(b,c)=0
 \tag{7}
$$
such that for all but $o(n)$ edges $(x,b,z)$ of the $b$-matching,
$$
 \widehat G(x,c)\widehat G(a,z)=\widehat F(x,s)=\widehat H(s,z).
 \tag{8}
$$
Use uniform tolerances going to zero and keep only $b$ of degree $(1/2+o(1))n$.

At any such fixed $b$, record the list of triples $(a,s,c)$ from (7). The pair $a,s$ determines $t$, then $r$, then $c$. Likewise $s,c$ determines $r,t,a$. Different $s$ might still give the same $a,c$.

**An angle property of the list.** Over all choices of $b$, except for $o(n^4)$ ordered pairs of records $(a,s,c),(a',s,c')$ with common $b,s$, exactly one of $G(a,c'),G(a',c)$ is one. Indeed writing $r',t'$ for the second record's internal vertices, the two crosses have opposite signs to $G(r',t)$ and $G(r,t')$, respectively, by two flips at $s$. These last signs are opposite by the flip at $b$. Each bad angle at $b$ determines everything up to $s$. Each bad angle at $s$, for example on $(a,s,t),(r',s,c')$, determines everything up to $b$. Thus every exceptional angle of the original system costs at most $n$ choices per test. This also handles repetitions. We can choose a $b$ with $\Omega(n^2)$ records and $o(n^3)$ exceptional pairs.

**Separation.** Give the records at this $b$ binary labels, viewed as sign vectors with coordinatewise multiplication and normalized Hamming distance, indexed by the edges $(x,b,z)$,
$$
 U_a(x,z)=\widehat G(a,z),\qquad V_c(x,z)=\widehat G(x,c),
 \qquad W_s(x,z)=\widehat F(x,s).
$$
For the condition on $\widehat H$ use $W_s(x,z)=\widehat H(s,z)$ instead. Equation (8) gives the approximate binary law (1). For $U,V$, each ball of a sufficiently small fixed radius contains only boundedly many labels, counting vertices. In fact restricting rows or columns of a sign kernel $J$ with normalized operator norm $O(n^{-1/2})$ to a fixed set of $(1/2+o(1))n$ coordinates gives this property. Extend the centre by zeros and take its normalized inner product with all the full rows or columns. Each close label contributes a squared inner product bounded below by a constant, and the sum of squares is $O(1)$ by the norm bound.

For $W$ the same argument works under the operator condition. Under the alternative inner-product condition, three close vectors on the restricted coordinates would give three full sign vectors whose sum has mean square at least $9(1/2-o(1)-3\sigma)$ for ball radius $\sigma$ small, by agreement with the centre there. Its mean square is at most $3+o(1)$ by the pairwise upper bounds, a contradiction.

Colour the vertices in each part to separate the labels as in §1. On a densest choice of three colours the remaining records form a genuine partial Latin square. Indeed $a,c$ now determine $s$ by (8) and separation. Apply §§1–4 to this square. Every intercalate gives two records at a common $s$ with both crossed pairs in the list of outer holes, hence both $G$ entries zero. The same ordered pair of records belongs to at most one intercalate, by linearity. This contradicts the exceptional count for our chosen $b$, proving (6).

## 6. A conditional positive reversal bound

Combining (6) with (20) of [reverse words §9](reverse-words.md) gives
$$
 \liminf_n (K_3^Y+K_3^X)>0
 \tag{9}
$$
under the following assumptions at the single-colour half threshold.

* $\|\widehat G\|_{\rm op}=O(n^{-1/2})$ and either of the two additional conditions in §5 holds.
* Distinct columns of $\widehat G$ and of $\widehat H$ have normalized inner product at most $o(1)$ uniformly, and distinct rows of $\widehat F$ have normalized Hamming distance bounded away from zero.

Indeed on a subsequence with the sum tending to zero, (20) gives a positive lower bound independent of the linear cutoff, contradicting (6). There is no assumption about the overlay counts $N_{11}$ here. The weaker universal cut estimates alone do not supply these spectral and separation hypotheses. Even (9) gives many different outputs in the two orders, without producing a true box in the original square.


## 7. One separated part suffices

The separation assumption can be made in just one part. Suppose this is $Z$, with the case of bounded cluster sizes reduced by colouring that part first. Delete edges at vertices of $X,Y$ whose original degree is below $\alpha n/4$, retaining at least $\alpha n^2/2$ edges. If several active $X$-labels are within distance $\sigma/8$ of a common point, their **original** neighbourhoods in $Y$ are disjoint. A common neighbour would give two $Z$-labels at distance at most $\sigma/4+2\epsilon$ by (1), forcing the same vertex in $Z$ and then the same vertex in $X$. Thus at most $4/\alpha$ vertices are in such a ball. Similarly for $Y$. Colour to separate as in §1. The proof is symmetric in the three parts, using negated labels as needed in the extension below.

For example, (6) in §5 has the following stronger form. Keep $K_3^Y=o(1)$ and either additional condition of §5, dropping the scale condition on $\widehat G$. Then
$$
 \lim_{u\downarrow0}\limsup_n \Pr_\tau(m\le u/\gamma^2)=0,\qquad
 \gamma=\|\widehat G\|_{\rm op}.
 \tag{10}
$$
Indeed in a contradicting subsequence with $u_n\downarrow0$, (16) of [reverse words](reverse-words.md) bounds the restricted mean square of $Q_Y$ on this event by $(32+o(1))u_n$. This gives (8) just as before. Only the separation of $W_s$ is needed for thinning the records to a partial Latin square. Then §7 gives separation on the other parts. This proves (10).

## 8. Arbitrary abelian groups

There is a version for any abelian group with a translation-invariant metric. Assume positive density as before and
$$
 \|u_x+v_y-w_z\|\le\epsilon_n=o(1)
 \quad ((x,y,z)\in E)
 \tag{11}
$$
with fixed separation in **one** part. Then there are $\Omega_\alpha(n^3)$ ordered rectangles of occupied positions with
$$
 x\ne x',\quad y\ne y',\quad z(x,y')=z(x',y).
 \tag{12}
$$
This suffices for BES supersaturation. For general groups we do not assert the second equality of (2). The proof below adapts the sampling method of [Croot and Sisask](https://arxiv.org/abs/1003.2978) to approximate labels. We include the argument because applying an exact finite-set estimate to metric neighbourhoods would require control of their growth. As before the only external theorem needed is density Hales–Jewett.

### 8.1. Covers whose constants may depend on the length

First separate all three parts by §7. Repeat §2 taking the alternating sum of the four outputs of each walk, which is within $4\epsilon$ of the difference of the two ends. We obtain $A$ of size $\gg_\alpha n$ and a cover of $A-A$ by $Cn$ balls of radius $8\epsilon$. Repeat the popular-pair selection of §3 with differences. For a fixed $a_*$ each member $a$ of a set $D\subset A$ of size $\gg_\alpha n$ has at least $cn$ representations of $a-a_*$ by $x-y$ to accuracy $16\epsilon$, with $x,y\in A$.

For every fixed $k\ge1$,
$$
 kD-kD\text{ is covered by at most }C_k n
 \text{ balls of radius }96k\epsilon .
 \tag{13}
$$
For each of the $2k$ signed terms represent the signed difference from $a_*$ as above, swapping $x,y$ for the negative terms. Record centres for $x_{i+1}-y_i$ cyclically. The sum of the centres differs from the target by at most $48k\epsilon$. Given the target list and $x_1$ the centre tuple determines all choices by separation. The same disjoint-list count as in §3 proves (13). As in §3 we can retain $\gg_\alpha n^2$ positions $E_0\subset D\times B$ with
$$
 B\subset P'+D-D+\mathrm{Ball}(2\epsilon),\qquad |P'|=O_\alpha(1).
 \tag{14}
$$

### 8.2. A large set of directions with a uniform covering bound

Fix $m\ge1$ arbitrarily. We will find $T\subset D$ of size $\gg_{\alpha,m}n$ such that
$$
 m(T-T)\subset 2D-2D+\mathrm{Ball}(\lambda),
 \qquad \lambda=\sqrt{\epsilon}+n^{-1}.
 \tag{15}
$$
The crucial feature is the constant 2 on the right, independent of $m$.

Put $f(q)=\max(0,1-\mathrm{dist}(q,D-D)/\lambda)$ and $h(q)=\mathbb E_{d\in D}f(q-d)$. Then $h=1$ on $D$. For a list $\mathbf d=(d_1,\dots,d_l)\in D^l$ let $h_{\mathbf d}$ be the empirical mean. Both functions are $1/\lambda$-Lipschitz. Choose a net of at most $C_{m+1}n$ points within $96(m+1)\epsilon$ of every point of
$$
 D+m(D-D).
$$
This is possible by (13) after translating by one fixed element of $D$. For a uniform independent list, the mean square estimation error at each net point is at most $1/l$. Therefore for at least half the lists the sum of squared errors over the net is at most $2 C_{m+1}n/l$. For each of these lists we have **simultaneously** for every $q\in m(D-D)$
$$
 \mathbb E_{a\in D}|h(a+q)-h_{\mathbf d}(a+q)|
 \le \sqrt{2C_{m+1}n/(l|D|)}+192(m+1)\epsilon/\lambda .
 \tag{16}
$$
Indeed the distinct points of $D+q$ choose distinct net points by separation. Apply Cauchy–Schwarz and then the Lipschitz bound. Take $l=l(\alpha,m)$ sufficiently large that the right side is at most $1/(10m)$ for large $n$.

For each such list and each $t\in D$ record the $l$ centres of the $8\epsilon$-cover of $A-A$ for the differences $d_i-t$. There are at most $(Cn)^l$ records and at least $|D|^{l+1}/2$ choices. For fixed $t$ a record determines the list, by separation. Thus one record gives a set $T$ of $\gg_{\alpha,m}n$ different $t$'s, each with a good list $\mathbf d(t)$. For $t,t'\in T$ we have pointwise
$$
 |h_{\mathbf d(t')}(z+t'-t)-h_{\mathbf d(t)}(z)|\le 16\epsilon/\lambda
$$
by comparing the paired entries. Apply (16) at each end of a step $t'-t$. Along any $m$ such steps from zero, all partial sums belong to $m(D-D)$. Telescoping gives
$$
 \mathbb E_{a\in D}|h(a+q)-1|\le 1/5+16m\epsilon/\lambda<1
 \quad(q\in m(T-T)).
$$
Thus for some $a,d\in D$, $a+q-d$ is within $\lambda$ of $D-D$. This proves (15).

For $0\le j\le m$, $jT$ lies in $j t_0+m(T-T)$ for fixed $t_0\in T$. By (13) at $k=3$, (14) and (15), both $D+jT$ and $B+jT$ admit covers by at most $C_* n$ balls of radius $O(\lambda+\epsilon)$. Indeed up to a translate, including a fixed element of $D$ if needed, the main set is contained in $3D-3D$. The constant $C_*$ is independent of $m$. Only the lower bound on $|T|/n$ need deteriorate with $m$.

### 8.3. Counting

In §4 use independent $g_i,g_i'$ uniform on $T$ and put $h_i=g_i-g_i'$. The two independent samples using the unprimed and primed generators now give a near collision whenever their bins coincide, with tolerance a constant times $\lambda+\epsilon$. This forces (4) near the second initial position by subtraction. Hence the lower bound for mark density is independent of $m$ as before. Choose $m$ by density Hales–Jewett at this uniform bound, and then choose $T$ for that $m$.

On a marked line the change in the row label and the change in the column label are within vanishing error of the same shift. Thus the two off-diagonal output labels agree up to vanishing error and their separated vertices coincide. The fixed-line atom bound is now $1/(|T||E_0|)$, still $O_\alpha(n^{-3})$ since $m$ was fixed from $\alpha$ alone. The repeat estimate is $O_\alpha(1/n)$. This proves (12).


## 9. A necessary condition on the original edges with no given labels

In the free abelian group on the disjoint union of the three parts, write $e_v$ for a basis vector and $r_E=e_x+e_y+e_z$ for an edge $E=(x,y,z)$. Fix any one part, say $Y$. Call
$$
 e_y-e_{y'}=\sum_E n_E r_E,\qquad
 y\ne y',\quad n_E\in\mathbb Z,\qquad \sum_E |n_E|\le L
 \tag{17}
$$
a relation of length at most $L$.

**Consequence.** For any $\alpha>0$ there are $L=L(\alpha)$ and $c=c(\alpha)>0$ with the following property. For an order-$n$ partial Latin square with at least $\alpha n^2$ edges, either there are at least $cn^3$ ordered boxes or there are at least $cn^2$ relations (17) with pairwise disjoint edge supports. The latter conclusion holds separately for each choice of part. In a sequence with few boxes it applies also to **every** subfamily with at least $\alpha n^2$ edges, with the same constants.

Indeed there must be a fixed $L$ and a fixed positive box density for all systems of density at least $\alpha/2$ with no such relation. Otherwise take a sequence of counterexamples with $L\to\infty$ and box density tending to zero. Give the group the translation-invariant word metric with each $r_E$ and its negative of cost $1/L$, and each signed basis vector of cost one, using minimum total cost among all representations. This is a genuine metric on each finite-rank free abelian group. Distinct basis vectors in $Y$ have distance at least one by absence of (17). Use basis vectors as labels in $X,Y$ and negated basis vectors in $Z$. Condition (11) then holds and §§7–8 give a contradiction. Take the same $L$ and the minimum box constant across all three choices of part. Greedily delete the support of a relation while at least $\alpha n^2/2$ edges remain. Unless the initial system already has the stated box count, every stage permits another relation. Each step deletes at most $L$ edges. Decrease $c$ if necessary to get the claimed packing.

**The first possible length.** In (17) for $Y$, project to $XZ$ and orient positive copies from $X$ to $Z$ and negative copies in the reverse direction, repeating according to $|n_E|$. Each vertex has equal in- and out-degree. The directed cycles in a decomposition have even length at least four, since the partial Latin property forbids opposite signs on the same pair. A length-four cycle cannot give (17). Any two positions of opposite sign on it share an endpoint and cannot have the same $Y$-label, so there is no cancellation.

At length six there is one simple directed six-cycle. Cancellation requires two pairs of opposite signs with equal labels. Each such pair must be diametrically opposite on the cycle by linearity. The remaining two positions have distinct labels. Conversely exactly this pattern gives (17). This is the six-edge pattern for simultaneous definition at length three in [reverse words §3](reverse-words.md) with distinct outputs. In cyclic order starting just after one of the unmatched positions the labels can be written $b,s,y,b,s,y'$. The first two share one vertex and the fourth and fifth the opposite vertex. Start with whichever of those two adjacent pairs shares a vertex in $X$, interchanging the two unmatched labels if needed. Equivalently, writing the cycle as
$$
 (x,b,z_b),\quad (x,s,z_s),\quad (x_b,y,z_s),\quad
 (x_b,b,t),\quad (x_s,s,t),\quad (x_s,y',z_b)
$$
gives exactly the two orders of the word $(z_b,t,z_s)$ at $x$. Interchanging $X,Z$ preserves the simultaneous count.

The packing conclusion allows longer relations and gives no cubic or higher count of the length-six pattern alone. In particular it does not assert a positive lower bound for $K_3^Y$.

