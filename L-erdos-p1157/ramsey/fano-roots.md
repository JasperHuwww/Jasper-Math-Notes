# Ramsey supersaturation from six lines of the Fano plane

[PROOF modulo partite removal, provisional hand proof] This uses the four-face argument from [three moves §4](../three-moves.md) directly on unordered blocks. No intercalate graph, product structure or approximation by binary geometry is needed. A copy always means a set of distinct blocks, with no induced restriction. The strongest STS criteria are (19) and (20) in §10. See [Pasch holes](pasch-holes.md) for arbitrary partial systems and [Fano links](fano-links.md) for larger blocks.

## 1. Statements

Let $\mathcal B$ be any linear triple system on $n$ points, $\mathcal M\subseteq\mathcal B$ any marked subfamily, and give the marked blocks $q$ colours for fixed $q$.

* If at least $\delta n^3$ copies of the Fano plane minus one line in $\mathcal B$ contain **at least one** marked block, there are $\Omega_{\delta,q}(n^3)$ monochromatic sets of four distinct marked blocks spanning at most seven points.
* If at least $\delta n^3$ copies of the complete Fano plane contain at least one marked block, there are $\Omega_{\delta,q}(n^3)$ monochromatic **Pasches** in the marks, spanning six points.

Here $\delta>0$ is fixed. The output need not be contained in any one of the input copies. Taking the whole system as marks gives statements for arbitrary block colourings. The six-line configuration is often called Fano-line, see the [configuration tables of Heinlein and Östergård](https://arxiv.org/pdf/2110.00320#page=18). We count a copy even if its missing line is also present in the ambient system.

In particular, for a Steiner triple system let $P$ be its number of Pasches. If for some fixed $\epsilon>0$
$$
                    24P\ \ge\ (1/4+\epsilon)n(n-1)(n-3),         \tag{1}
$$
then **every fixed finite palette** on the blocks gives $\Omega_{\epsilon,q}(n^3)$ monochromatic four-block sets on at most seven points. The sufficient constant $1/4$ refers to the Pasch count relative to its upper bound, not to the density of a colour class.

## 2. A root and its four faces

Write $v*w$ for the third point on a covered pair, undefined on equal or uncovered inputs. The partial translations $P_v(w)=v*w$ are involutions on their domains. The six required blocks of a root are
$$
      \{a,c,s\},\quad \{a,t,p\},\quad \{c,t,d\},\quad
      \{c,p,u\},\quad \{a,d,u\},\quad \{t,u,s\}.                  \tag{2}
$$
The seven points are distinct, and the missing line is $\{p,d,s\}$. In (2) the four degree-three points are $a,c,t,u$. Each pair among them has its own block, and disjoint pairs have the same third point. Conversely this description constructs the Fano plane minus one line, as can be seen by taking $a,c,t$ as a binary basis, $u=a+c+t$ and the other points as pair sums. Every permutation of the four degree-three points gives a description (2), and these are all 24 possibilities. Each of the six blocks occurs four times as $\{t,u,s\}$. For a full Fano plane we can first designate any of its seven lines to omit.

Keep roots whose block $\{t,u,s\}$ is marked, with one common colour by pigeonholing. The assumptions in either statement of §1 supply $\Omega_{\delta,q}(n^3)$ such roots. Each root is determined by $a,c,t$ since the other points are recovered by (2).

Now take **four independent** point variables $a,c,p,d$. On their four faces require the following blocks to exist, be marked and have that common colour. All products used in each test are required to be defined.
$$
\begin{array}{c|c|c}
\text{face}&\text{pair of points}&\text{required third point}\\\hline
 a,c,p & a*p,\ c*p & a*c\\
 a,c,d & c*d,\ a*d & a*c\\
 a,p,d & a*p,\ a*d & \text{any}\\
 c,p,d & c*d,\ c*p & \text{any}
\end{array}                                                       \tag{3}
$$
In the complete Fano case replace both free third points by $p*d$. At every retained root, $a*p=c*d=t$, $c*p=a*d=u$ and $a*c=s$. Moreover $p*d=s$ when the seventh line is present. Thus each retained root passes **all four tests on the same marked block**.

These accepted tuples are face-disjoint across distinct roots. Either of the first two faces recovers $t$ immediately and already specifies $a,c$. The third recovers $t=a*p$ and $c=t*d$. The fourth recovers $t=c*d$ and $a=t*p$. In particular no multiplicity from the descriptions of a copy survives after fixing a face. Apply [Tao, Corollary 1.14, v2](https://arxiv.org/pdf/math/0503572v2#page=6) with four copies of the point set and the four triples of parts. Were the number of accepted tuples $o(n^4)$, one could delete $o(n^3)$ faces in total to destroy all of them, contradicting the disjoint roots. This gives $\Omega_{\delta,q}(n^4)$ accepted tuples by the same argument on any subsequence.

## 3. Distinct blocks in one point set

Put
$$
              t_1=a*p,\quad t_2=c*d,\qquad
              u_1=c*p,\quad u_2=a*d .
$$
At most $n^3$ tuples have $t_1=t_2$, by determining $d$ from $a,c,p$. For the others $u_1\ne u_2$ by the common third point $s=a*c$ on the first two faces. All four pairs $(t_i,u_j)$ are covered by (3), so none is diagonal. Thus $t_1,t_2,u_1,u_2$ are four different points. The two diagonal blocks have common point $s$ outside these four. No cross pair can have a third point in these four or equal to $s$. Indeed it would then share a pair with a diagonal block and have to coincide with it, which the four distinct inputs and $s$ exclude. The cross blocks are distinct from each other as well, since they contain disjoint pairs. Thus the four marked blocks are distinct and use six or seven points. If the cross third points agree, as required in the complete Fano version, this is a Pasch.

Given an ordered output with the indicated roles and $a$, recover $p=a*t_1$, $c=p*u_1$ and $d=c*t_2$. Hence at most $n$ tuples give the same ordered output. There are only boundedly many orders and point roles per unordered output. This proves both conclusions of §1.

## 4. Counting the three bracketings

In a Steiner triple system there are $N=n(n-1)(n-3)$ ordered triples $(a,c,t)$ of distinct points not forming a block. For them define
$$
                    X=c*(a*t),\qquad Y=a*(c*t),\qquad
                    Z=t*(a*c).
$$
All three expressions are defined. The points $p=a*t,d=c*t,s=a*c$ are mutually distinct and outside the input triple by linearity and noncollinearity.

Each equality between two of $X,Y,Z$ holds on precisely $24P$ triples. By symmetry consider $X=Y=u$. The blocks $\{a,t,p\},\{c,t,d\},\{c,p,u\},\{a,d,u\}$ are a Pasch on six distinct points. For instance $u=t$ would make $c=a$ by the pair $t,p$, and $u$ is distinct from $a,c,p,d$ by its two expressions. Conversely in a Pasch the six points lie in three opposite pairs, meaning the pairs not covered by its four blocks. Choose the ordered opposite pair $a,c$ in six ways and any of the four other points $t$. Then the two blocks at $t$ recover $p,d$, and the other two give $u$ as above. The triple $a,c,t$ cannot be a block in the ambient system by uniqueness on $a,t$.

If all three expressions agree we obtain exactly (2) including the last two blocks using $s$, and $u$ is also distinct from $s$ since $u=t*s$. Thus there are $24F_-$ all-equal triples, where $F_-$ counts six-line copies. Let $D_0$ be the number of triples with all three values different. Counting the three equality indicators gives the exact identity
$$
           72P=N+48 F_- -D_0,\qquad F_-\ge (72P-N)/48.             \tag{4}
$$
Indeed the number of equalities is zero, one or three. This alone would give a sufficient threshold of $1/3$. For a partial system the same lower bound holds with $N$ replaced by the number of noncollinear ordered triples on which at least one pair equality can be evaluated, counting an undefined equality as false. Two actual equalities still force all three, and every Pasch description uses only its four actual blocks.

## 5. Packing the other four triples of each Pasch

Here $\mathcal B$ may again be partial. For this section take $N$ to count **all** ordered noncollinear triples of distinct points, $N=n(n-1)(n-2)-6|\mathcal B|$. An equality counts only if both sides are defined. Use this same domain for $D_0$, the number with zero true equalities, so the first identity in (4) holds unchanged. Write $F_+$ for the number of complete Fano planes and $L$ for the number of ordered triples in this domain whose point set is not contained in the six points of **any** Pasch. Then
$$
                  96P+336F_++L=N+120F_-.                         \tag{5}
$$
In particular $F_-\ge (96P-N)/120$, proving the consequence of (1). For a partial system one can subtract from $N$ at least all triples with fewer than two covered pairs, since each such triple contributes to $L$.

**Transversals.** Each Pasch has 16 non-block triples of points. Twelve contain an opposite pair and realize a true equality as in §4. The other four are transversals of the opposite pairs, complementary within the six points to the four blocks. Call them mates. They cannot be blocks in the ambient system as their pairs are already covered. Each mate recovers its Pasch uniquely **as a mate**. Its three pairs give three blocks of the Pasch and the three resulting third points form the remaining block. For example in the notation of §4 the mate $a,p,u$ has pair products $t,d,c$. Its three bracketings give precisely the third points of the opposite pairs $t,u$ and $p,d$ and $a,c$, allowing undefined products. The same description holds for every mate by permuting the four blocks, whose six pairwise intersections give the six points. A mate can also occur in another Pasch in a different role, which is why we use $D_0$.

**Coincident completions.** Call a Pasch bad when two of its three opposite pairs have the same defined third point. Each defined third point lies outside the six points, since every other point is already joined to the two endpoints by different blocks. An agreeing pair of completions adds two blocks through a common new point and gives a six-line copy containing the Pasch. This follows also by taking the agreeing pairs as $a,c$ and $t,u$ in (2). Conversely within a six-line copy each Pasch is obtained this way. In the description by the six edges of a $K_4$ on the degree-three points the four chosen edges must have maximum degree two, hence are a four-cycle. All three four-cycles work, since the four edges use two pairs of repeated third points. The two unused edges are then the two agreeing completions. Thus the number of incidences is $3F_-$.

A bad Pasch belongs to one or three such copies according as exactly two or all three completions agree. The latter case extends uniquely to a full Fano plane by adding all three blocks. A full plane contains seven Pasches, one for each point avoided, since the other four blocks are forced. Consequently there are $3F_- -14F_+$ bad Pasches.

**Exact accounting.** A triple with no true equality that is covered by a Pasch must be a mate, and all four mates of a given Pasch have no true equality exactly when that Pasch is not bad. The recovery above and the six orders of each mate give
$$
             D_0=L+24(P-3F_-+14F_+).
$$
Substituting in (4) proves (5). In particular when $F_-=0$ the 16 non-block triples from each Pasch form disjoint sets as the Pasch varies. In general the same disjointness holds among good Pasches, since two different opposite-pair descriptions on a fixed triple would require two true equalities and hence (2).

**Marks.** An unmarked block $B$ occurs in at most $6(n-3)/4$ six-line copies. Set $\{t,u,s\}=B$ in (2), order it and select $a$ outside it. Then $c=a*s$, $p=a*t$ and $d=c*t$ are forced. Each copy with that block gives four such orders and choices. Summing over the unmarked blocks, at most $(n-3)|\mathcal B\setminus\mathcal M|/4$ copies avoid every mark. Thus in an STS with marked fraction $\delta$ and $p_0=24P/N$ a sufficient condition for §1 is
$$
                 4p_0-1-5(1-\delta)\ge\epsilon>0.                \tag{6}
$$
This is only a sufficient counting test. For a full binary projective system, the stronger direct marked criterion of §1 applies at every fixed positive marked density by the uniform incidence of blocks with complete Fano planes.


## 6. A local identity on a marked block

For a block $B$ form the graph on points outside $B$ whose edges of colour $a\in B$ are the pairs completing $a$ to a block. This graph has three partial matchings by linearity. Write $D_B$ for the number of Pasches containing $B$ and $R_{ac}$ for the number of Pasches with $a,c$ opposite, for each unordered pair in $B$. They count respectively all triangles of this graph and all squares alternating $a,c$. The first correspondence uses the three intersections of the other blocks outside $B$. In the second, no other point of $B$ can be in the Pasch since the two covered pairs with that point would force $B$.

Write $J_B$ for the number of six-line copies containing $B$ and $H_B$ for the full planes containing $B$. They count respectively the diamonds (five edges on four vertices, not necessarily induced) and the copies of $K_4$ in the graph. Every other line of such a configuration meets $B$ once. Conversely a properly three-edge-coloured diamond has its two degree-three vertices incident to all colours, forcing equal colours on disjoint edges. It extends in a unique way to an abstract three-edge-coloured $K_4$, giving the missing line of a six-line copy whether or not that line is present. Write $J_{ac}$ for the diamonds whose unique square alternates $a,c$ in this graph. Let $L_{B,ac}$ count vertices on neither a triangle nor an $a,c$ square. Then
$$
          3D_B+4R_{ac}= n-3-L_{B,ac}+2J_B+4J_{ac}-8H_B.          \tag{7}
$$
Indeed at a vertex in $d$ triangles we have $0\le d\le3$, and $d-1_{d>0}=\binom d2-1_{d=3}$. Pairs of triangles through that vertex share an edge there and give two incidences per diamond, and the last indicator sums to $4H_B$. A triangle meeting an $a,c$ square must use a square edge at the meeting vertex. Its third vertex already lies on the square, since the incident edge of the triangle at the other end of the shared edge or the other triangle edge at the meeting vertex must have the remaining square colour. Thus it uses a diagonal. Conversely a square with a diagonal has all four vertices on a triangle. The count of vertices on both is $4J_{ac}-4H_B$, correcting the double count on full $K_4$ components. This proves (7).

In particular, for arbitrary marks the condition
$$
      \sum_{B\in\mathcal M}\max_{\{a,c\}\subset B}
              (3D_B+4R_{ac}-(n-3))_+\ \ge\epsilon n^3             \tag{8}
$$
forces cubic monochromatic supersaturation **inside the marks**, since the left side is at most $6\sum_{B\in\mathcal M}J_B$ and each six-line copy is used at most six times. The opposite-pair Pasches need not contain any marks. Summing (7) over all blocks and their pairs in a full STS gives the coefficients of (5) after multiplication by two, using $\sum_B D_B=4P$, $\sum_B\sum_{ac\subset B}R_{ac}=3P$, $\sum_B J_B=6F_-$ and $\sum_B H_B=7F_+$.

## 7. A stronger global threshold using local triangles

[PROOF conditional on the separate partite-removal input] In a Steiner triple system, (1) can be replaced by
$$
                   24P\ge(2/9+\epsilon)N.                         \tag{9}
$$
We now use the [local triangles theorem of the BES session, §§1–5](../local-triangles.md), with an independent check below. Colour all blocks. The marked conclusion of (8) continues to use its own hypothesis.

For a block $B$ and outside vertex $t$ let $h_B(t)$ count how many of the three types of bicoloured squares pass through $t$ in §6, and let $d_B(t)$ count its triangles. Write $C$ for the number of incidences $(B,t)$ with $h_B(t)=3$. We have
$$
     3D_B+2\sum_{ac\subset B}R_{ac}
        \le n-3+\tfrac12\#\{t:h_B(t)=3\}+4J_B.                  \tag{10}
$$
In fact the left side is the sum of $d_B(t)+h_B(t)/2$. Outside the triangles this is at most one with just the indicated half-unit error. On triangle vertices the excess from $d_B$ sums to at most $2J_B$ and the half-weighted square incidence there is at most $2\sum J_{ac}=2J_B$ by the diagonal argument. In an STS this gives
$$
                   18P\le N/6+C/2+24F_-.                          \tag{11}
$$
For a partial system the left side is $18P-2\sum_{ac\ {\rm uncovered}}R_{ac}$ and $N/6$ on the right becomes $|\mathcal B|(n-3)$.

If $F_-$ is cubic use §1. Otherwise the new case to check is $C=\Omega(n^3)$. Make the symmetric partial Latin table with entry $a$ at $(x,t)$ when $\{x,t,a\}$ is a block, including all six orientations with their block colour. For fixed $t$ its local intercalate graph $G_t$ on labels contains the edge $ac$ exactly when the two matchings form an alternating square at $t$. Thus each incidence counted by $C$ supplies the triangle $B$ of $G_t$, and these triangles are **edge-disjoint for fixed $t$** by linearity of the blocks. A positive fraction of the $t$ have $\Omega(n^2)$ such triangles. By triangle removal they have $\Omega(n^3)$ ordered triangles apiece (equivalently apply [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) to three copies of the vertex set). Thus the local triangles theorem applies.

An actual nontrivial matched rectangle there has distinct rows $x,y$ and distinct columns $v,w$, with the two diagonal labels equal. Its four axis points are distinct, since all four positions exist in a table with holes on the diagonal. The shared label lies outside those four. Neither other label can be an axis point since that would share a pair with a diagonal block and force it to contain three axis points. Neither can be the diagonal label. The cross blocks are distinct since they contain disjoint pairs. Hence the four represented unordered blocks are distinct on six or seven points. The number of orders and role choices per output is bounded by an absolute constant. This proves (9) by (11), with the usual subsequence argument for a uniform positive lower constant.

**Mark scope.** The same implication from $C$ holds if one restricts to incidences where some $\{t,a,t*a\}$ for $a\in B$ is marked. For fixed $t$ make three copies of the label set and restrict the first to marked incidences. Order each triangle with a marked first label. Edge disjointness and triangle removal now give positive marked local triangle density, as required in [local triangles §6](../local-triangles.md). A mark on $B$ alone is not this condition.


## 8. A marked interpolation for the new threshold

In an STS, write $P_k$ for the number of ambient Pasches with exactly $k$ of their four blocks marked. A sufficient condition for the monochromatic conclusion entirely in the marks is
$$
      17P_1+\tfrac{53}3 P_2+18P_3+18P_4\ \ge\
                              N/6+\epsilon n^3 .                  \tag{12}
$$
In particular one can count Pasches with just one mark at $17/18$ of the full weight in (11).

Call a triangle or a bicoloured square in the graph of §6 active when its corresponding Pasch has at least one mark. At a given $B,t$ count each active triangle at weight one. Count each active square through $t$ at weight $1/2$ if either of its incident edges there gives a marked block and at weight $1/3$ otherwise. If there are no active triangles through $t$, this costs at most one except possibly if all three square types occur and at least one has an incident mark there. The total additional cost from those exceptions is at most $C_{\mathcal M}/2$, where $C_{\mathcal M}$ counts the marked incidences in the last paragraph of §7. If there is an active triangle then the triangle excess and overlaps with squares are bounded as in (10), using only diamonds containing an active triangle. All these diamonds give a six-line copy containing a mark, since its six blocks include the whole Pasch of the triangle. Thus the sum of the costs over all blocks and outside points is at most
$$
                 N/6+C_{\mathcal M}/2+24F_{-,\mathcal M},
$$
where $F_{-,\mathcal M}$ counts six-line copies containing a mark.

Each Pasch with $k\ge1$ has four appearances as a triangle with three vertices each and three as a square with four vertices each. Every pair of its blocks meets at a point $t$. Of the three opposite pairs, one uses $t$, and in the two other square descriptions the two blocks give precisely the square edges incident to $t$. Thus there are $2\binom{4-k}2$ square incidences with neither incident edge marked. The cost is $18-\binom{4-k}2/3$ as claimed. This proves (12) by §§1,7. No random placement assumption on the marks is used.


## 9. Comparing different blocks gives one fifth

[PROOF, provisional hand proof using §7] The following supersedes (9) and (12) in an STS. It is enough for some fixed $\epsilon>0$ to have
$$
          18P_1+\tfrac{58}3 P_2+20P_3+20P_4
                          \ \ge\ N/6+\epsilon n^3.                \tag{13}
$$
In particular for the whole family a sufficient condition for arbitrary fixed finite palettes is
$$
                      24P\ge(1/5+\epsilon)N.                      \tag{14}
$$
The output is cubic in unordered monochromatic sets of four distinct blocks on at most seven points. The constant $1/5$ concerns the **input Pasch count**, and is not asserted optimal.

We give the finite comparison first, in an arbitrary linear triple system. Select any family of **good** Pasches in the sense of §5, and write $p$ for its cardinality. The selection applies to whole Pasches, including all their descriptions. Put $M=|\mathcal B|(n-3)$. Let $r$ count the opposite pairs of selected Pasches which are uncovered in the ambient system, with one count for each such pair in each selected Pasch. In the graph at $B$ of §6 use only triangles and bicoloured squares of selected Pasches. A selected triangle cannot meet a second triangle, or a bicoloured square, even unselected, since the resulting diamond would put its Pasch in a six-line copy.

For $i=0,1,2,3$ let $n_i$ count $(B,t)$ off the selected triangles with exactly $i$ selected bicoloured squares at $t$. We have
$$
            M=12p+n_0+n_1+n_2+n_3,\qquad
            12p-4r=n_1+2n_2+3n_3.                               \tag{15}
$$
The first sum counts four triangles per Pasch and the second counts a square on four vertices per covered opposite pair.

**Leaf comparison.** On the three letters of $B$ draw an edge for each selected square at $t$, joining the colours of the square. For either one or two edges this graph has two leaves. We claim
$$
                     2(n_1+n_2)\le2(3n_0+n_1).                   \tag{16}
$$
Take one such leaf $c$. Denote its unique neighbour by $a$, and put $B=\{a,c,s\}$. In the notation of (2) the selected square consists of the Pasch
$$
               \{a,t,p'\},\quad \{c,t,d\},\quad
               \{c,p',u\},\quad \{a,d,u\}.
$$
Move to the graph of $C=\{c,t,d\}$, with the outside vertex $s$ and distinguished colour $c$. In this graph $a,p',u$ form a selected triangle, with $c$ unused at $a$. The $c$-neighbour of $a$ is $s$.

* No bicoloured square at $s$ can use colour $c$, since it would go through $a$ and meet the selected triangle.
* A selected triangle at $s$ using the $c$ edge is likewise impossible. If it avoids the $c$ edge, then its Pasch contains $C$ and has $s,c$ opposite. Indeed the two graph edges at $s$ use $t,d$ and the remaining edge uses $c$. As $B$ covers $s,c$, this very Pasch gives a selected $s,c$ square at $t$ in the graph of $B$, contradicting the leaf condition.

Thus the possible targets $(C,s)$ have no selected triangle there and the distinguished letter must be isolated in their graph of selected pairs. This gives three choices for $n_0$, one for $n_1$ and none otherwise. For fixed $C,s,c$, recover $a=c*s$ and hence $B$. Only the two choices $t\in C\setminus\{c\}$ remain. This proves (16). No transfer to a conditional distribution is involved.

Consequently $n_2\le3n_0$. Multiplying the second identity of (15) by $2/3$ and combining with the first gives
$$
        20p-\tfrac83r=M-n_0-\tfrac13n_1+\tfrac13n_2+n_3
                           \ \le\ M-\tfrac13n_1+n_3 .             \tag{17}
$$

**Application to marks.** In an STS take all good Pasches with at least one mark. Now $r=0$, $M=N/6$. Write $p_k$ for their counts by number of marks. Among the $n_3$ incidences, those with an incident mark are counted by $C_{\mathcal M}$ of §7. Every other incidence uses three square corners with neither incident block marked. By the last count of §8,
$$
                n_3\le C_{\mathcal M}+
                              \tfrac23\sum_{k=1}^4\binom{4-k}2p_k.
$$
Every removed hit Pasch belongs to at least one hit six-line copy, and each such copy contains only three Pasches. Thus $\sum_{k\ge1}(P_k-p_k)\le 3F_{-,\mathcal M}$. Substituting into (17) proves the finite estimate
$$
   18P_1+\tfrac{58}3P_2+20P_3+20P_4
       \le N/6-\tfrac13 n_1+C_{\mathcal M}+60F_{-,\mathcal M}.    \tag{18}
$$
Sections 1 and 7 prove (13), hence also (14). The use of **good** Pasches gives exact comparisons before passing to small exceptional sets. In a partial system keep the $8r/3$ correction and replace $N/6$ by $M$. In particular this is not a proof of (14) with the same denominator for incomplete systems having a positive density of holes.


## 10. Opposite arcs cannot both occur

[PROOF, provisional hand proof using §7] The strongest sufficient threshold here for an STS is
$$
              24P\ge(5/26+\epsilon)N.                              \tag{19}
$$
With arbitrary marks it suffices to have
$$
        23P_1+25P_2+26(P_3+P_4)\ \ge\ 5N/24+\epsilon n^3.          \tag{20}
$$

Keep the selected good Pasches and the targets of §9. Only for a source with **two** selected squares at its specified outside vertex, record the leaf map to $(C,s)$ by an arc $x\to y$ on $C$, where $x$ is the leaf colour and $y$ the source outside vertex. The source block is $\{x,X,s\}$ with $X=x*s$. The squares there on colours $x,X$ and $X,s$ both pass through $y$. The arc specifies its source uniquely. The choice of $y$ matters since the second square need not persist at the other point of $C\setminus\{x\}$.

Suppose that also $y\to x$ occurs and put $Y=y*s$. The two **second** squares give respectively
$$
               X*Y = s*(X*y),\qquad Y*X=s*(Y*x).
$$
All displayed products are actual. By injectivity $r'=X*y=Y*x$. Write $u=X*Y$. The first second square has blocks
$$
          \{X,y,r'\},\ \{s,y,Y\},\ \{X,Y,u\},\ \{s,r',u\}.
$$
Its opposite pairs include $X,s$ and $Y,r'$. Both have third point $x$, the latter by $Y*x=r'$. This makes a selected Pasch bad, a contradiction. This argument uses no goodness assumption on any unselected Pasch.

Each $n_0$ target can therefore receive at most three such arcs. At each $n_1$ target the tail must be the unique isolated letter, giving at most two arcs. Other targets are excluded by §9. Thus
$$
                         2n_2\le3n_0+2n_1.                         \tag{21}
$$
The weighted sum of (16) and (21) gives the exact nonnegative slack
$$
 \begin{split}
 15M+18n_3-312p+44r
    &=15n_0+4n_1-7n_2\\
    &=3(3n_0-n_2)+2(3n_0+2n_1-2n_2)\ge0.                         \tag{22}
 \end{split}
$$
As in §9, substitute the upper bound for $n_3$ and allow the removed hit Pasches at weight at most $26$ each. This yields
$$
       23P_1+25P_2+26(P_3+P_4)
         \le \tfrac54M+\tfrac32 C_{\mathcal M}
                    +78F_{-,\mathcal M}+\tfrac{11}3 r.             \tag{23}
$$
This holds also in a partial system with $r$ counting the uncovered opposite pairs in good hit Pasches. In an STS use $r=0$ and $M=N/6$ to prove (19) and (20) by §§1,7.

**Near equality.** In an STS with subcubic monochromatic count for a fixed palette on the whole system and $24P/N\to5/26$, take all good Pasches. Then $F_-+C=o(n^3)$, $p=P-o(n^3)$ and $n_3=o(n^3)$. Both nonnegative slacks of (22) are $o(n^3)$. In units of $M$ the limiting masses of triangle vertices and the $n_0,n_1,n_2$ classes are $15/26,2/26,3/26,6/26$, respectively. Almost every $n_0$ target must receive a tournament on three letters from two-square sources and all six leaf preimages in total. Almost every $n_1$ target must receive both arcs from its isolated letter. These are necessary local conditions only.


## 11. A restriction on the tournaments and a small obstruction

In the near-equality setting at the end of §10, at most $1/4+o(1)$ of the tournaments on the $n_0$ targets can be cyclic.

Group source leaves at a target by their distinguished letter, writing $(C,s,x)$ for a group which occurs. Each group has exactly two leaves. Indeed the $x,X$ square in the source graph also passes through the $x$-neighbour of the original source vertex, and the absence of an $x,s$ square is the same at both ends of that edge. Thus $x$ is again a leaf. Let $b_j$ count these groups with exactly $j$ arcs from two-square sources, $j=0,1,2$.

We have $b_1\le 2b_0+O(n_3)$. To see this, group again by the source square. At most $3n_3$ squares have any vertex on three selected squares. In every remaining square with colours $a,c$, a vertex with two selected squares shares both with its neighbour along the common colour, which is either $a$ or $c$. The vertices of this type are tiled by disjoint edges on the square, necessarily parallel if there are two such edges. With none, all four edges give groups of type zero. With two parallel edges there are no mixed groups. With just one such edge the two transverse edges give groups of type one, and the opposite parallel edge gives type zero. This proves the bound, allowing four groups per exceptional square.

Let $k$ count the cyclic tournaments on $n_0$ targets. A transitive tournament contributes one group each of the three types by its outdegrees. A cyclic one gives three mixed groups. A saturated $n_1$ target gives only one group of type two. The exceptions from §10 cost $o(n^3)$. Thus $b_1=n_0+2k+o(n^3)$ and $b_0=n_0-k+o(n^3)$, proving $4k\le n_0+o(n^3)$.

[DATA] Both tournaments really can occur at a single fully occupied target with all six leaf preimages in a **partial** system. For $C=\{0,1,2\}$, $s=3$, write $X=4+x$ for each $x\in C$ and include $C$ and the three blocks $x,s,X$. For $\{y,z\}=C\setminus\{x\}$ add a fresh pair $i,j$ and blocks $x,i,j$ and $y,X,i$ and $z,X,j$. For each desired arc $x\to y$ use another fresh point $u$ and blocks $s,i,u$ and $X,Y,u$, using $j$ instead of $i$ for an arc to $z$. This uses 16 points. The checks below enumerate the resulting Pasches, exclude bad ones from the selection and recover the indicated tournaments. These examples test only local realizability. Global compatibility at near equality remains open.

## 12. Independent check of the local triangle input

[HAND CHECK] We spell out the dependence on [local triangles §§2–6](../local-triangles.md), in particular the asymmetric mark. Write $P_i$ for the partial involution of label $i$ between rows and columns. Use the local graph at **columns** with marked triangle fraction $\tau$ on the full denominator, including the mark at the incident $i$ position. For a triangle on $b,i,a$ at $t$, put $x=P_b t$, $z=P_i t$ and $w=P_a x$. At $z$, $i$ still interchanges with $b$ and $a$. Conditional on $z,b,a$ every initial choice of $i$ is therefore also a valid choice of a second letter $k$ required only to interchange there with $b,a$. The marked condition need not hold for $k$. The change between $z$ and $t$ at fixed $i$, and the recovery of $a$ from $x,w$, are injective on the retained records. Cauchy gives mass at least $\tau^2$ of the resulting indicator $L(b,i,k,x,w)$ on the full denominator.

Set $U=P_kP_i$. At the common column $P_i x$, rows $x,Ux$ have labels $i,k$ interchanging with $b$ there. For any column $v$ let $J_v(x)$ require these two interchanges at the entries in rows $x,Ux$ with their actual labels there, and the mark at $(P_b v,P_b x)$. For $v=P_i x$ this last cell is exactly $(P_i t,t)$. With $b$ fixed push the $L$-weighted paths from $x$ to $u=Ux$, averaging over $w$. The density $K(x,u)$ on two uniform rows is bounded by the fraction $T(x,u)$ of columns passing the same two-row test with $u$ in place of $Ux$. Indeed a common column determines both labels $i,k$ and contributes weight at most one before the normalization by the number of columns. Neither symmetry of $T$ nor independence of marks is used. Averaging over all variables gives $\mathbb E LJ_v=\mathbb E KT\ge\mathbb E K^2\ge\tau^4$. Duplicate $x$ to $y$ with everything else fixed, giving mass at least $\tau^8$.

Let $a_1,a_2$ be the letters at $x,y$ on $w$, let $h,s$ be the letters at $Ux,y$ on $v$, and write $V=P_{a_1}P_{a_2}$ and now $t'=P_b y$. On rows $Vy=x$ and $UVy=P_h P_s y$. This last equation recovers $s$ independently of $b$. On columns we have
$$
          UVt'=U P_b x=P_b Ux=P_hP_s t'=VU t'.
$$
For the last equality the two images of $P_b x,P_b y$ under their respective $w$ letters agree at $P_b w$. Each of these letters passes through $U$ on that input by the two tests with $i,k$. This proves $VU t'=U P_b x$. The first two equalities use the $b$ tests and the third uses the two $v$ interchanges. The marked cell for the duplicate is $(P_b v,t')=(P_s t',t')$. All paths were checked on actual inputs. Freeze $y,h,a_1,i$, retaining positive density in $a_2,k,t'$ since these seven variables recover the record by $b$ at $(y,t')$, then $w,x,v$. The variable maps $V,U$ on columns and this cell are exactly the transposed chart of [triangle threshold §4](triangle-threshold.md). Thus the marked removal step of [triangle marks §4](triangle-marks.md) applies. In particular only the **column** commutation of $U,V$ is needed.

## 13. Reproducible checks and scope

[DATA] [Finite checker](check_fano_roots.py) passed 286 system/mark tests including all subfamilies of a seven-point plane, all markings of the full plane, switched examples, partial deletions and both tournaments of §11. It enumerates Pasches by four-block subsets and six-line copies by seven-point supports independently of the bracket identities. It checked 2,065 block graphs, 31,896 ordered roots, 115,076 proper face tuples, 858 selections of good Pasches, 4,324 leaf maps and 596 arcs from two-square sources. Counts include repeated systems with different marks. The tests verify (23) on the marked selections, including the partial correction. [Lean 4.36](FanoRoots.lean) checks five arithmetic reductions with only the permitted axioms. The graph maps, interpretations of counts, partite removal, and asymptotic statements are hand arguments. No best-possible threshold or novelty assertion is made.

