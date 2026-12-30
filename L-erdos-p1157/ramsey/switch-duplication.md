# Seven switches with graph removal and a larger metric tolerance

[Local hand audit and two refinements of §§12.736–739. Provisional. No claim of priority.]

## 1. Two faces need only graph removal

In [seven switches §§2–3](../seven-switches.md) and [metric switches §§3–4](../metric-switches.md) fix the environment. The reference law is uniform product on four finite domains $p,r,u,v$. A subprobability $\sigma$ of mass at least $m>0$ is supported on two tests
$$
                  A(p,r,u)=1,\qquad B(p,r,v)=1 .
$$
Each three-coordinate projection is dominated by $C$ times uniform product. Both actual applications satisfy these hypotheses. There may be further restrictions on the original root in $\sigma$.

Take a fresh $p'$ uniformly. Set $q(r,u,v)=\mathbb E_{p'} A(p',r,u)B(p',r,v)$. For **each fixed** $r$, on the three vertices $p,u,v$ use edges $A,B$ and the third edge $q<\theta$ on $u,v$. Their triangle density is at most $\theta$. By [Tao, Theorem 1.1](https://arxiv.org/pdf/math/0503572v2#page=1), for sufficiently small $\theta=\theta(m,C)>0$ there is an edge cover of the triangles of total product mass below $m/(2C)$. Select one in each slice. The three resulting deletion sets, after restoring $r$, are on the triples $rpu,rpv,ruv$. Summing their uniform masses incurs no factor for the number of slices. Thus $\sigma(q<\theta)<m/2$ by the original three projections. Retaining both the original and the fresh tests gives mass at least $m\theta/2$.

Now group $p,p'$ as one larger vertex. Every triple projection of the retained subprobability is dominated by $C$ times the corresponding product law, since one can drop the extra tests and the added variable was independent uniform. With the new tests equal to the conjunctions for $p,p'$, hold the grouped vertex fixed, and repeat the same graph argument on $r,u,v$ to add $r'$. Therefore a positive mass of the original roots and two independent fresh choices satisfies all four combinations at once. There is no renormalization on retained roots or individual slices.

More explicitly let $\Theta(a)$ be a positive tripartite triangle-density threshold guaranteeing a triangle cover of total normalized edge mass below $a$. Set $g(x)=x\Theta(x/(2C))/2$. Then the surviving mass is at least $g(g(m))$. The argument uses the missing third and fourth face tests. With four arbitrary tests the sliced problem could still have a three-variable predicate. This refinement does not replace the general tetrahedron statement of [diagonal removal](diagonal-removal.md).

## 2. A larger tolerance for separated metric charts

The metric conclusion of [metric switches §1](../metric-switches.md) holds with
$$
                    e=1/1280
$$
in place of $10^{-15}$. We give the changes, keeping the partial Latin table, the two-label tests, bi-invariant distance and one-separation of distinct vertices within each part. An error quoted as an integer in the rest of this argument is in units of $e$. All constants implicit in the counts may depend on the fixed density. No change to the matching orientation or to the colour test is needed.

### 2.1. Product packing from common walk records

Take the set $U$ of rows in metric switches §2 after the poor-pair pruning. To check the sizes, deleting rows of degree below $\delta n/2$ leaves at least $\delta n^2/2$ entries. Column neighbourhoods of size at least $\delta n/4$ have total size at least $\delta n^2/4$, hence sum of squares at least $\delta^2n^3/16$. The total poor-pair incidence is at most $\delta^3n^3/1024$. In some such neighbourhood of size $l$ at most $l^2/8$ ordered pairs are poor. At least $l/2$ of its rows have at most $l/4$ poor partners. Thus each ordered pair in $U$ has $\Omega(n^3)$ length-four walks, allowing the middle row in the original neighbourhood. Every row of $U$ still has original degree at least $\delta n/2$.

For $a,b\in U$ let $\mathcal L(a,b)$ be the set of ordered label quadruples along these walks. Each has size between $c n^3$ and $n^3$. For fixed start row, the labels determine the whole walk by Latin uniqueness. The alternating product of a record is within $4e$ of $ab^{-1}$. Counting common records instead of rounding differences first gives
$$
       \sum_{a,b,a',b'\in U}|\mathcal L(a,b)\cap\mathcal L(a',b')|
                        \gg n^{10}/n^4=n^6
$$
by Cauchy. Since each summand is at most $n^3$, there are $\Omega(n^3)$ distinct quadruples satisfying
$$
                   d((a')^{-1}a,(b')^{-1}b)\le 8e .
$$
At fixed $a',a,b'$ there is at most one $b$ by separation. Hence some $a_*$ has $\Omega(n)$ partners $a$ with $\Omega(n)$ representations of $a_*^{-1}a$ to error $8e$ as $x^{-1}y$ with $x,y\in U$. Let $D$ be these translated rows and $B=D\cup D^{-1}\cup\{1\}$. Every element of $B$ has this representation count using the **old** coordinates of $U$, by swapping $x,y$ or taking $x=y$.

For $1\le j\le5$, every subset of $B^j$ with mutual distances strictly greater than $(24j-8)e$ has size $O(n)$. To prove it fix a factorization for each of its products. For each factor choose a representation $x_i^{-1}y_i$ as above. At every joint choose an actual label quadruple in $\mathcal L(y_i,x_{i+1})$. Record $x_1,y_j$ and the $j-1$ quadruples. The factors and this record recover the representations. Given $x_i$ the factor determines $y_i$ by separation, then the next walk labels determine $x_{i+1}$. Thus there are $\Omega(n^{j+3(j-1)})$ distinct records per product and at most $n^{2+4(j-1)}$ overall. A record determines the product to error $(8j+4(j-1))e$ by multiplying $x_1^{-1}$, the alternating products in order and $y_j$. Two distinct products cannot share a record, proving the packing assertion.

Translate rows and labels on the left by $a_*^{-1}$ and keep the selected rows. Normalize columns as in metric switches §2. Explicitly, columns of degree at least $\delta |D|/4$ still account for $\Omega(n^2)$ edges. A maximal family with disjoint incident label sets has bounded size, and one representative $z_0$ shares a label with each column in a positive-density subtable. For such a column of coordinate $z$, two rows $d,d_0$ give $d z^{-1}\approx d_0 z_0^{-1}$ within $2e$. Multiply inverse columns and labels on the right by $z_0$. Thus the normalized columns are within $2e$ of $B^2$ and labels within $3e$ of $B^3$. Separation is preserved.

### 2.2. One net for both indices

Take a maximal $>112e$ separated subset $K$ of $B^4$. Its size is $O(n)$ by the preceding packing. Every ball of radius $578e$ contains only $O(1)$ of its elements. Indeed right multiply all elements in such a ball by all $d\in D$. At a common right factor distances are unchanged. With different right factors the distance is at least $1-1156e=124e>112e$. These products lie in $B^5$, where the packing threshold is $112e$. Divide the bound by $|D|$.

As in metric switches §4, triangle removal on the three shadows gives $\Omega(n^3)$ actual corners
$$
                  (u,v;t),\qquad (x,v;s),\qquad (x,w;t).
$$
For each choose any $p\in D$. The point $p^{-1}t$ lies within $3e$ of $B^4$. The common column gives $d(st^{-1},xu^{-1})\le2e$, so $p^{-1}st^{-1}p$ lies within $2e$ of $B^4$ as well. Choose $r,h\in K$ within $115e,114e$ of these two targets, respectively. Consequently $pr,phr$ predict $t,s$ within $115e,229e$.

At any mixed pair $P,R$ read labels within these respective tolerances of $PR,PhR$, failing if absent. They are unique since $2\cdot229<1280$. Use exactly the two actual face tests (4) of metric switches. The four physical vertices of passing faces satisfy
$$
 \begin{array}{ll}
 d(c_{PR},R^{-1}P^{-1}u)\le116e,& d(a_{PR},PhP^{-1}u)\le346e,\\
 d(b_{PR},PhRv)\le230e,& d(w_{PR},R^{-1}hR v)\le346e .
 \end{array}
$$
In particular all passing faces agree on $a_P$ at fixed $P$ and on $w_R$ at fixed $R$, since $2\cdot346<1280$. At an original root $c_{pr}=v$, $a_p=b_{pr}=x$ exactly and $d(u,prv)\le116e$. The record determines the original corner using the unique labels and Latin uniqueness.

At fixed $h$ any three of $p,r,u,v$ leave $O(1)$ possibilities for the fourth by this last metric estimate, using the local bound for $r$. The $\Omega(n^4)$ root records therefore give $\Omega(n)$ environments with $\Omega(n^3)$ roots each. Each such environment has four domains of linear size with all triple projections of the uniform root law dominated by a constant times uniform product. Applying §1 produces $\Omega(n^6)$ records retaining the root and all four face pairs.

### 2.3. Physical switches and load

At every corner the $t$ move exchanges $(u,w_R)$ with $(b_{PR},c_{PR})$, and the $s$ move exchanges the latter with $(a_P,v)$. These statements follow by crossing the two marked matching edges of the indicated label, with no predicted positions substituted. Start at $(a_p,v)=(b_{pr},c_{pr})$. Take the $t$ move there, then $t,s$ at $(p',r)$, $s,t$ at $(p',r')$ and $t,s$ at $(p,r')$. This returns to $(a_p,v)$ after seven moves. One step preserves the binary colour.

At that step write $c=c_{PR}$ and let $w$ be $w_R$ for a $t$ move and $v$ for an $s$ move. The displacement $wc^{-1}$ is within $(346+116+116)e=578e$ of the respective word
$$
              R^{-1}hR\,r^{-1}p^{-1}PR,\qquad r^{-1}p^{-1}PR .
$$
For the seven choices in order, $h,p,p,r,h,r,r$ occur once in their respective reduced words and are absent from the respective predicted labels. Given the actual label and ordered matched columns, freeze three parameters among $h,p,p',r,r'$ leaving $P$ and this private variable. The label determines $P$ by one-separation. The displacement then leaves only $O(1)$ choices for the private variable, by the local net bound or separation. The column $c$ recovers $u$ within $116e$, then the root condition recovers $v$ to that tolerance. Thus each step has load $O(n^3)$ per prescribed label and ordered matched columns. Equal columns account for $O(n^5)$ records across the seven steps. The conclusion follows on discarding them.

## 3. Other audit points and scope

I found no gap in the tested group walk or in the metric argument under its stated inputs.

* In the exact group case, fixing $r$ before varying $p,h,v$ makes $pr,v,r^{-1}hrv$ independent uniform. Fixing $h$ instead for the graph argument gives uniform three-coordinate projections of $p,r,u,v$ before restricting the corner. These are different steps. For a graph triangle on row $x$, column $v$ and label $t$, the other row and column in the corner are forced by Latin uniqueness. The root identities make the starting edge of the walk exact.
* In the half-density deduction, conditional on [half cap §1](../half-cap.md), each label contributes the cut over its own sets of marked rows and columns. The error is uniform and summed over at most $n$ labels. The equal-cross count includes the both-unmarked outcome, controlled by the two crossed first moments and the both-marked count. An arbitrary lower-density result for all four marked cells does not follow.
* For [Gowers–Long](https://arxiv.org/pdf/1904.08732#page=9), I checked the definition of a metric group, Definition 1.7 and the statement of Theorem 1.9. The rectangle labels correspond in the same positions and the metric is bi-invariant. Apply the theorem at fixed integer $b=1280$ with one-separated coordinates on distinct vertices of each axis, taking the inverse column coordinate. The proof of the inverse theorem itself is an input. The separate sets need no mutual separation.
* For the folding observation in metric switches §6, reflection along one cube coordinate fixes the four edge variables in that direction. Conditional on them, sum the two halves independently. Cauchy gives one term with the mark doubled and one unrestricted term. The three reflections yield the exponent eight and unrestricted exponent seven with repeated vertices allowed. The mixed four-table estimate uses the trace bound on the opposite triangle and the normalized cube count of the constrained role. These transfer upper bounds to octahedra and intercalates touching a mark. They provide no positive lower bound for the ambient ordinary octahedron density of a general Latin table.

[Independent checker](check_switch_duplication.py) reduces the seven words freely, checks the metric error budget with slack $12e$ in the packing comparison and tests all 65,536 pairs of binary face predicates at $u=p+r+v\bmod 2$. The common-root count after duplication agrees in both orders of enumeration on 198,656 total surviving records, and the grouped three-coordinate bounds hold. No finite computation here proves the removal or inverse theorem.
