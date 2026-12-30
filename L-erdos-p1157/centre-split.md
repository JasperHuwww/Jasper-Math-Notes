# Reversals at occupied and missing centres

[PROOF, provisional hand proof for audit] Split a three-step reversal by the status of the starting row and the middle letter. At an occupied centre a cyclic triangle supplies a second source of sign agreements. This gives a quantitative result under **subcubic** configuration count. The two possible centre restrictions also give a common necessary test on four vertices of a tournament.

**Continuation.** [Occupied diagonal](occupied-diagonal.md) removes the extra product hypothesis in §9, via [arm symmetry](arm-symmetry.md) and [moving rectangles](moving-rectangles.md). At $N=O(n^2)$ and $D_4=O(1/n)$, the occupied-centre part has positive lower limit. At general spectra, vanishing of this part would force the intermediate correlations of §8 onto sublinear multiplicities.

**Further tests.** [Centre descent](centre-descent.md) uses the disjoint baseline tests together at sublinear multiplicity. [Missing paths](missing-paths.md) derives an input product norm bound from §6 using only subcubic count. [Column masks](column-masks.md) proves both centre signs positive for $M=O(1)$ under the same count assumption.

## 1. Normalizations and the quantitative bound

Use the single-colour half regime of [half cap §7](half-cap.md). The partial Latin square $E$ has parts $X,Y,Z$ of size $n$, $|E|=(1/2+o(1))n^2$, and $N=o(n^3)$ four-edge sets on at most seven points. Use the shadows $F,G,H$ and their signs $f,g,h$ on $XY,XZ,YZ$. At $b\in Y$ the matching is $P_b:A_b\to B_b$ with inverse $T_b$. At $t\in Z$ put $M_t(T_b t)=b$. Write
$$
 K_\sigma=n^{-4}\sum_{p,t:g(p,t)=\sigma}
       \sum_{b,s:\ p\in A_b\cap A_s,\ t\in B_b\cap B_s}
                 G(T_b t,P_s p)G(T_s t,P_b p)
                         \qquad(\sigma=\pm1).
$$
Thus $K_++K_-=K_3^Y$. Each term separately is unchanged by interchanging $X,Z$. The centre $(p,t)$ is unchanged as an unordered choice of one vertex from each part. By cut discrepancy each $K_\sigma\le 1/64+o(1)$, testing a single cross at each centre and using concentration of the number of eligible labels there about $n/4$.

Sum over triangles with missing outer pairs as in [reverse words §4](reverse-words.md),
$$
       \tau=((a,s,t),(r,b,t),(r,s,c)),\qquad
             F(a,b)=G(a,c)=H(b,c)=0.
$$
Write $m=m(a,b,c)$ for the number of their representations, and put
$$
    Q(\tau)=\frac2n\sum_{p\in A_b}g(p,c)g(a,P_b p),\quad
    M=n^{-3}\sum_{a,b,c}m^2,\qquad
    D_4=\sum_i\lambda_i^4,\qquad \lambda_i=\sigma_i(g/n).
$$
The main bound is
$$
 \boxed{\quad 8K_++n^{-3}\sum_\tau Q(\tau)\ge 1/24-o(1),
             \qquad 192K_+ +48\sqrt{D_4 M}\ge1-o(1).\quad}       \tag{1}
$$
In particular at $D_4 M=o(1)$ the **occupied-centre part alone** is at least $1/192-o(1)$. A bounded count $O(n^3)$ of two-copy prisms suffices by [the parallel count §4](ramsey/wp-map.md) and $D_4=o(1)$ by cut discrepancy. There is no bound on $N/n^2$ here.

More generally, for any family $\mathcal L$ of these triangles let $C_Z(\mathcal L)$ count ordered directed three-cycles at a matching $t$ all three of whose arcs give triangles in $\mathcal L$. The precise arc convention is given below. Let $C_X$ be the count after exchanging $X,Z$, with the transported family. Then
$$
      8K_+ + n^{-3}\sum_{\tau\in\mathcal L}Q(\tau)
          \ge \frac{4}{3n^4}\big(C_Z(\mathcal L)+C_X(\mathcal L)\big)-o(1).
                                                                    \tag{2}
$$
The error is uniform over the family. For arbitrary marks $D\subset E$ take $\mathcal L$ to require both edges at $t$ in $D$. Writing $d_t$ for the number of marks at $t$, one has $C_Z(\mathcal L)\ge\sum_t d_t^3/8-o(n^4)$. If $K_+=o(1)$, every such dense $D$ therefore has $\Omega(n^3)$ marked triangles with $Q$ bounded below by a positive constant. Their **marked** multiplicities reach order $D_4^{-1}$ on a positive proportion, by the argument below.

## 2. Two disjoint tests

Attach an actual edge $(p,b,z)$ and put
$$
       I=F(p,s),\quad L=H(s,z),\quad X_0=g(p,t),\quad X_1=g(r,z),
                  \qquad W=g(p,c)g(a,z).
$$
Apart from $o(n^4)$ choices we have $X_1=-X_0$ by the angle at $b$, with at most $n$ choices of $s$ left over. For each $\sigma$ one has
$$
 n^{-4}\sum_{\tau,p\in A_b} I\,1_{X_0=\sigma}1_{W=-1}
  =K_\sigma+o(1)
  =n^{-4}\sum_{\tau,p\in A_b} L\,1_{X_1=\sigma}1_{W=-1}.           \tag{3}
$$
Indeed at each eligible $p,t$ complement both crossed indicators in the definition of $K_\sigma$. The difference costs $o(n^2)$ uniformly by the cut estimate on the rectangle of relabelled arms. For each unordered pair of arms orient the actual cross $(r,s,c)$, with the three outer pairs missing, and take both orders in the sum. At $s$ the other cross $G(r,P_s p)$ equals $1-G(p,c)$ up to $o(n^4)$ exceptions. Average the two counts, original and complemented, as in [marked reversals (3)](marked-reversals.md). This gives the first equality. Exchanging $X,Z$ sends $(a,s,t),(r,b,t),(r,s,c)$ to $(c,s,r),(t,b,r),(t,s,a)$ and $(p,b,z)$ to $(z,b,p)$. Its centre is $(z,r)$, giving the last equality with $X_1$, not $X_0$.

For each fixed sign, on all but $o(n^3)$ triangles, the two test sets
$$
                 I=1,\ X_0=\sigma,\qquad L=1,\ X_1=\sigma
$$
each have size $n/8+o(n)$ and overlap in $o(n)$ tests. For the first size, use $|A_b\cap A_s|=n/4+o(n)$ in mean over the pair, then cut discrepancy of $G$ at this fixed set as $t$ varies. Each $b,s,t$ determines the triangle. Exchange $X,Z$ for the other size. The overlap estimate follows from the flip. Thus they supply a baseline of $n/4$ positive signs per triangle, up to their negative tests and an error of total size $o(n^4)$. Subtracting this baseline from the positive count and multiplying by $4/n$ gives $Q$ up to $o(1)$ in triangle mean, since $|A_b|=n/2+o(n)$ in that mean.

## 3. Extra agreements from cycles

Take $\sigma=+1$. Index the matching at $t$ by its actual rows $i$, writing $b_i=M_t i$. Orient $i\to j$ if $F(i,b_j)=1$, with $z_{ij}=P_{b_j}i$ on an arc. Ignore pairs where the tournament property or a missing outer pair fails. This deletes $o(n^3)$ pairs over all matchings, each costing at most $O(n)$ cycles. A directed arc $r\to a$ corresponds to the triangle with $b=b_r,s=b_a,c=z_{ra}$. This is the convention in (2).

On an ordered cycle $p\to r\to a\to p$ use the triangle of $r\to a$ with extra test edge $(p,b_r,z_{pr})$. We have
$$
            X_0=+1,\qquad I=0,\qquad X_1=-1.
$$
The last condition is the missing cross at $b_r$ of the arc $p\to r$. Thus this test lies outside **both** baseline sets. Its sign is
$$
                      W=g(p,z_{ra})g(a,z_{pr}).
$$
The product of these signs over the three cyclic rotations equals one, so at least one sign is positive. Ordered cycles with prescribed first vertex inject into the test records, since $t,p,r,a$ are recovered. This gives at least $C_Z(\mathcal L)/3$ additional positives. The dual cycles supply at least $C_X(\mathcal L)/3$ and have $X_1=+1$, hence are disjoint from the first supply up to the negligible exceptional set. Neither count requires a reversal hypothesis.

Applying (3) to bound the number of negative baseline tests by $2n^4 K_++o(n^4)$ proves (2). For any subset of $d_t$ rows of a matching the directed cycle count is $d_t^3/8+o(n^3)$ before the discarded pairs, uniformly in the subset and $t$. Replace each $F$ by $1/2$ in succession, fixing the third index and using the cut bound on the other two, whose row and column parametrizations are injective. For the full family each orientation thus gives $n^4/64+o(n^4)$. This proves the first inequality of (1). For the second, let $J_b$ be the zero-one matching matrix on $X\times Z$ at $b$. With ordinary matrix multiplication the **entire** array $Q_b=(Q(a,b,c))_{a,c}$ equals $(2/n)gJ_b^\top g$. For the unnormalized Frobenius norm,
$$
  \|gJ_b^\top g\|_F^2
       =\operatorname{tr}\big((g^\top g)J_b^\top(gg^\top)J_b\big)
       \le \|g^\top g\|_F\|gg^\top\|_F=n^4D_4
$$
by Cauchy–Schwarz and $\|J_b\|_{\rm op}\le1$. Thus
$$
                n^{-3}\sum_{a,b,c}Q(a,b,c)^2\le4D_4.             \tag{3a}
$$
Cauchy–Schwarz against $m$ now gives the coefficient in (1). This improvement over a one-sided operator bound also applies to the unmarked tests [reverse words (9)–(17)](reverse-words.md) wherever the second moment is averaged over all outer triples.

For marked triangles with a positive lower bound $\zeta$ on $n^{-3}\sum_{\mathcal L}Q$, there are at least $\zeta n^3/4$ such triangles with $Q\ge\zeta/2$, using $Q\le2$. At multiplicity $m_{\mathcal L}\le u/D_4$ this count is at most $16u n^3/\zeta^2$ by the same second moment, even when the marks are arbitrary. Choose $u$ small depending only on $\zeta$. This proves the last assertion of §1.


## 4. At least half of the marked triangles have large multiplicity

Suppose $K_+=o(1)$. For any $\delta>0$ and marks $D\subset E$ with $|D|\ge\delta n^2$, put $\mathcal T_D=\{\tau:(a,s,t),(r,b,t)\in D\}$ and count $m_D$ within this family. Then for any $\eta_n\downarrow0$,
$$
 \frac{\#\{\tau\in\mathcal T_D: Q(\tau)\le\eta_n
                   \text{ or }D_4m_D(\tau)\le\eta_n\}}
            {|\mathcal T_D|}\ \le\ \frac12+o(1).                  \tag{4}
$$
This formulation includes the iterated limit where the fixed tolerance goes to zero after the upper limit in $n$. The same result holds using marks on the two edges meeting at $r$ by the dual formulation.

For the proof take $\mathcal L$ to be the family in the numerator. The total positive part of $Q$ there is $o(n^3)$. For $Q\le\eta_n$ this is immediate. At $m_D\le\eta_n/D_4$ the squared sum costs at most $4\eta_n n^3$ by (3a), so Cauchy–Schwarz suffices.

It follows from (2) that $C_Z(\mathcal L)=o(n^4)$. On the $d_t$ marked indices at $t$, let $L$ be the directed adjacency matrix of arcs giving triangles in $\mathcal L$. Summed over the matchings these arcs number $|\mathcal L|$. We use the elementary estimate
$$
 \sum_{i,j} L_{ij}\le d_t^2/4+o(n^2)                              \tag{5}
$$
on all but $o(n)$ letters. On these letters the directed triangle counts are $o(n^3)$ uniformly by Markov. On any rectangle in the index set, the sum of $L$ is at most half the area plus $o(n^2)$ uniformly, by the cut bound on $F$.

To check (5), suppose a subsequence of such letters violates it by a fixed multiple of $n^2$. Then $d_t=\Omega(n)$. Let $B$ be the block means of $L$ for a partition with vanishing normalized cut error, truncated above at $1/2$. Such partitions exist by successive refinement at cut witnesses, with bounded size at each fixed tolerance, since each refinement increases the squared mean by at least the squared tolerance. At each fixed tolerance the total truncation costs $o(n^2)$ by the preceding rectangle bound. Send the tolerance down slowly. Thus $W=2B$ takes values in $[0,1]$ and has directed triangle density $o(1)$ by telescoping the three factors. It has mean at least $1/2$ plus a fixed positive quantity.

For any fixed $h$ sample $h$ indices independently with replacement and place each directed nonloop arc independently with the corresponding probability $W$. Opposite arcs are allowed. The probability of a directed triangle is $o(1)$. A loopless directed graph on $h$ vertices without a directed three-cycle has at most $h^2/2$ arcs. If no pair has both directions this is immediate. Otherwise remove a pair with both directions. Each other vertex contributes at most two arcs incident to the removed pair, since each of the two ways to complete a directed triangle forbids one pair of arcs. Adding $2(h-2)+2$ to $(h-2)^2/2$ gives the bound by induction. Taking expectations gives $h(h-1)\mathbb E W\le h^2/2+o(1)$, a contradiction at sufficiently large fixed $h$. This proves (5).

Finally $|\mathcal T_D|=\frac12\sum_t d_t^2+o(n^3)=\Omega_\delta(n^3)$ by the angle flip. Sum (5) to obtain (4).

## 5. A four-vertex test common to both centre bits

Fix $s$ and view its matching as a tournament on $i\in A_s$ with
$$
         S(i,j)=g(i,P_s j),\qquad i\to j\text{ if }S(i,j)=+1.
$$
Ignore pairs failing the skew rule, at $o(n^3)$ cost over $s$. Give an arc $i\to j$ the unique colour $b$ with $P_b i=P_s j$. For fixed $s,b$ these arcs are a matching, because the two endpoint maps are injective and a shared head and tail would violate the angle rule at the common endpoint. More precisely discard the $o(n^3)$ arcs involved in such coincidences. Indeed if $i\to j$ and $j\to l$ have the same colour $b$, the angle between $(j,s,P_s j)$ and $(j,b,P_s l)$ has the two occupied crosses $(s,P_s l)$ and $(b,P_s j)$, the latter by the edge at $i$. Each exceptional angle determines the arcs. Each discarded arc costs at most $O(n)$ pairs.

For two surviving arcs $i\to j,k\to l$ of the same colour,
$$
       S(i,l)=S(j,k)                                               \tag{6}
$$
except for $o(n^4)$ choices in all, by the flip at $b$ and skew at $s$. If either $K_+=o(1)$ **or** $K_-=o(1)$ then also
$$
                       S(i,k)=-S(j,l)                             \tag{7}
$$
outside $o(n^4)$ choices. Indeed use the triangle with $a=l,r=k,t=P_s l,c=P_s k$ and labels $b,s$, and test by $p=i,z=P_s j$. Its three outer holes are furnished by the angle rules. We have $I=L=1$ and $W=S(i,k)S(l,j)$. At least one of the two tests in (3) applies for the prescribed sign, by the flip at $b$. Each omitted angle has at most $O(n)$ extensions, by fixing a triangle and its extra edge or a pair at $b$ and then $s$. Each record determines the ordered pair of arcs. Consequently, even without a smallness hypothesis, the number of ordered pairs violating (7) is at most
$$
                 2\min(K_+,K_-)\,n^4+o(n^4).                     \tag{8}
$$

With (6) and (7), the signs from $(i,j)$ to $(k,l)$ have matrix
$$
                  \begin{pmatrix}u&v\\v&-u\end{pmatrix},
                  \qquad u,v\in\{-1,+1\}.
$$
The four vertices induce a directed triangle with one additional vertex dominating all three or losing to all three. This is often called a diamond tournament. For $u=v=+1$ vertex $i$ dominates, for $u=+1,v=-1$ vertex $j$ loses, for $u=-1,v=+1$ vertex $l$ loses and for $u=v=-1$ vertex $k$ dominates. The other three form a cycle in each case.

This is a nonvacuous concentration requirement. At each $s$ there are $\binom{|A_s|}{2}$ arcs before exceptions. By Cauchy–Schwarz over $s,b$ there are at least $(1/64-o(1))n^4$ ordered pairs of disjoint arcs of a common colour in total. The usual count of uncoloured four-vertex tournaments does not control this smaller family. Neither (4) nor (7) yet rules out a vanishing single centre bit without an additional hypothesis.


## 6. The missing-centre alternative

The marked comparison also yields a quantitative restriction in the opposite direction. Put
$$
     d_{bs}=\frac2n\sum_{(p,b,z)\in E} f(p,s)h(s,z),
         \qquad e_Y=n^{-2}\sum_{b,s}d_{bs}^2,\qquad
                  Q_* = n^{-3}\sum_\tau Q(\tau).
$$
Then
$$
 \left|K_+-\frac{1-e_Y}{128}\right|
                \le Q_*/4+4K_-+o(1).                            \tag{9}
$$
In particular
$$
                e_Y \ \le\ \frac13+96\sqrt{D_4 M}+512 K_-+o(1). \tag{10}
$$
Hence $D_4 M=o(1)$ and $\liminf e_Y>1/3$ would force **both** centre bits to supply positive three-step probability. The condition on $e_Y$ is additional.

Indeed on test records let $\mathcal B$ be the union of the two baseline sets for $\sigma=-1$. Write masses using weight $n^{-4}$ per record. The positive $W$ mass is $1/32+Q_*/4+o(1)$ and the baseline mass is $1/32+o(1)$. Their symmetric difference therefore has mass
$$
           Q_*/4+2\operatorname{mass}(\mathcal B\cap\{W=-1\})+o(1)
                  =Q_*/4+4K_-+o(1)
$$
by (3). Replacing $1_{W=-1}$ by $1_{\mathcal B^c}$ in the first test of (3) for $K_+$ gives the mass of $I=1,L=0,X_0=+1$ up to this error.

For fixed $b,s$, the eligible middle edges $(r,b,t)$ are precisely those central in the $b$-matching relative to $s$, up to $o(n^3)$ total deletions by the triangle conditions. Their number before deletion is
$$
  N_{11}(b,s)=\#\{(r,b,t)\in E:F(r,s)=H(s,t)=1\}.
$$
The choices of $p$ with $I=1,L=0$ at these labels are indexed by the central edges of the $s$-matching relative to $b$, up to $o(n^3)$ total errors. This follows by the angle flip at $p$ or [reverse words §5](reverse-words.md). Since the two choices are independent before imposing $G(p,t)=1$, cut discrepancy gives mass
$$
     \frac1{2n^4}\sum_{b,s}N_{11}(b,s)N_{11}(s,b)+o(1)
                   =\frac{1-e_Y}{128}+o(1).
$$
For the equality use $N_{11}(b,s)=(1+d_{bs})n/8+o_{L^1}(n)$ and $d_{sb}=-d_{bs}+o_{L^1}(1)$ there. This proves (9). Combine $K_+\ge1/192-Q_*/8-o(1)$ from (1) with (9), then use $Q_*\le2\sqrt{D_4 M}$ to obtain (10).

If $D_4M=o(1)$ and $K_-=o(1)$, the same symmetric difference estimate gives an additional parity constraint. With $p\to r\to a$ in the matching at $t$, and notation as in §3,
$$
            g(p,z_{ra})g(a,z_{pr})=h(b_a,z_{pr})                 \tag{11}
$$
up to $o(n^4)$ choices. The first baseline test is impossible since $G(p,t)=1$, and the second applies exactly when $H(b_a,z_{pr})=1$. In particular on almost every directed triangle $p\to r\to a\to p$,
$$
                 h(b_a,z_{pr})h(b_p,z_{ra})h(b_r,z_{ap})=1
$$
by multiplying (11) cyclically. The analogous identity holds with $X,Z$ interchanged. No contradiction with this last constraint alone has been shown.


## 7. Three marked arm edges and an occupied centre

Take any $D\subset E$ with $|D|\ge\delta n^2$, $\delta>0$ fixed. For an ordered reversal write its four arm edges as
$$
          (p,b,z),\quad(r,b,t),\quad(p,s,w),\quad(a,s,t).
$$
Define $K_+^{[3]}(D)$ by restricting $K_+$ to cases with **at least three of these four edges in $D$**. The two edges realizing the tested crosses need only belong to $E$. Let $m_{DDD}$ be the multiplicity using triangles whose three edges are all in $D$, and put $M_{DDD}=n^{-3}\sum m_{DDD}^2$. There is $c_\delta>0$ such that
$$
         16K_+^{[3]}(D)+2\sqrt{D_4 M_{DDD}}\ge c_\delta-o(1).      \tag{12}
$$
In particular if $D_4M=o(1)$ we can prescribe a positive-density family for three of the four arms, uniformly even when $N$ is only subcubic. The positions of the three marks are not prescribed. Any three marks ensure that $p$ and $t$ belong to the row and symbol supports of $D$. Taking $D$ to consist of edges on a prescribed positive-density rectangle of rows and symbols gives this conclusion on every such rectangle **with $G(p,t)=1$**. The actual edge of the centre need not be marked.

Here are the changes in the proof. Restrict $\tau$ to the all-marked triangles and the extra edge $(p,b,z)$ to $D$. Replace $A_b$ in $Q$ by $A_b^D=\{p:(p,b,P_b p)\in D\}$, giving $Q_D$. Its full squared mean is at most $4D_4$ by (3a) with the restricted matching matrix. The expected baseline count at each triangle is now $|A_b^D|/2$ up to $o(n)$ in triangle mean. Indeed the first test has size $|A_b^D|/4+o(n)$ by cut estimates at $A_b^D$ for $F$, and then at $A_b^D\cap A_s$ for $G$. For the second use the image of $A_b^D$ at $b$ and exchange $X,Z$. The overlap is negligible as before. No degree assumption on $D$ is used.

Each of the two negative baseline counts, in $n^{-4}$ units, is at most $2K_+^{[3]}(D)+o(1)$. For the first, the three marked arm edges are $(a,s,t),(r,b,t),(p,b,z)$. A negative comparison is either two occupied crosses or two missing crosses on these arms, up to $o(n^4)$ exceptions by the flip at $s$. Drop the orientation and the requirement that the completing edge $(r,s,c)$ be marked, retaining precisely the three arm marks. At fixed $p,t$ eligible $b$ must have marks at both ends, while eligible $s$ must have a mark at its $t$ end and an actual edge at $p$. These are two independent sets of labels. On their product the counts of double occupancy and double absence agree up to $o(n^2)$ uniformly by the cut bound on $G$, even though the two sets differ. This gives the asserted upper bound. In the dual test the centre is $(r,z)$ and the three marked arms are $(r,s,c),(r,b,t),(p,b,z)$. There the extra mark is at the other end, covered by the same definition of $K_+^{[3]}(D)$.

The cyclic supply still works if all three matching edges and all three completing edges of the oriented cycle are in $D$. At least $\Omega_\delta(n^4)$ such choices exist by [oriented stars §§1–4](oriented-stars.md), also proved directly in [triangle correlation §5](triangle-correlation.md). Failures of the required angle and outer-hole conditions in $E$ cost only $o(n^4)$ choices. All three rotated triangular records and all three extra tests on each remaining cycle meet the restrictions. We may use just the $Z$-matching cycles. Thus
$$
      16K_+^{[3]}(D)+n^{-3}\sum_{\tau\subset D}Q_D(\tau)
                                  \ge c_\delta-o(1).
$$
As before the coefficient comes from multiplying the two negative baseline costs by four. Cauchy–Schwarz proves (12).

Consequently if $K_+=o(1)$, **every** dense edge subfamily contains $\Omega_\delta(n^3)$ all-marked triangles with $m_{DDD}\ge c'_\delta/D_4$. This follows by the same threshold argument as in §3 with $Q_D$. In particular two distinct copies sharing their missing outer triple, with all six edges in the subfamily, occur on the scale $\Omega_\delta(n^3/D_4)$ by the factorial identity of [the parallel count](ramsey/wp-map.md). This is an alternative between different structures. A prism has nine vertices and a simple reversal has ten. Neither by itself forces four edges on seven vertices.


## 8. Parity on cyclic triangles forces an intermediate range

Here we assume $N=O(n^2)$ as in [marked reversals](marked-reversals.md). If $K_+=o(1)$ then for some $\epsilon>0$,
$$
        \#\{\tau:\epsilon\le Q(\tau)\le1-\epsilon\}
                                     \ge\epsilon n^3              \tag{13}
$$
eventually along the sequence. In fact one can insist that the two edges meeting at $t$ belong to any fixed positive-density mark family $D$, with $\epsilon$ allowed to depend on its density and on the sequence.

We first record a fact about almost tournaments. For each of $n$ indices $t$, use a vertex set $V_t$ of at most $n$ points, a tournament on it of cut discrepancy $o(n^2)$ from one half in mean over $t$, and symmetric signs $s_{ij}=s_{ji}$ on distinct vertices. Assume
$$
          s_{ij}s_{jk}s_{ki}=+1
$$
on all but $o(n^4)$ ordered directed cycles in total. Then there are vertex signs $v_i$ on each tournament with
$$
             s_{ij}=v_i v_j                                      \tag{14}
$$
except for $o(n^3)$ pairs in total.

It suffices to prove this on any sequence of individual tournaments of size $d\to\infty$ with cut error $o(d^2)$ and $o(d^3)$ cycle errors. Otherwise a positive fraction of the letters would require $\Omega(n^2)$ edits and have size $\Omega(n)$, allowing selection of such a sequence. Write $O_{ij},I_{ij}$ for the common out- and in-neighbours of a pair. For typical pairs they have size $d/4+o(d)$, and for typical triples the common out-neighbourhood has size $d/8+o(d)$. These statements follow by the first two moments, telescoping the finitely many distinct directed edges of a star or two stars with shared leaves.

For $k\in O_{ij}$ and $l\in I_{ij}$ with $k\to l$, the two directed cycles through $k,l$ give
$$
                 s_{ik}s_{jk}=s_{il}s_{jl}
$$
except for $o(d^4)$ quadruples. For typical $i,j$, split $O_{ij}$ and $I_{ij}$ according to the two signs displayed. Between parts of different sign there are only $o(d^2)$ arcs from the former to the latter. The cut estimate makes the product of their sizes $o(d^2)$. Hence the two signs equal a common constant $r_{ij}=r_{ji}$ up to $o(d)$ exceptions. For typical triples $i,j,k$, use a common out-neighbour avoiding the three exception sets to get $r_{ij}r_{jk}r_{ki}=1$. Fixing one typical anchor in this last relation gives $r_{ij}=v_i v_j$ for all but $o(d^2)$ pairs.

Consequently $s_{ik}v_i=s_{jk}v_j$ for almost all pairs of arrows $i,j\to k$. By majority $s_{ik}=v_i w_k$ for almost all arrows $i\to k$. The common in-neighbour argument also gives $s_{ik}=u_i v_k$ on almost all arrows. Thus $u_i v_i=w_k v_k$ there. Using cut discrepancy on the opposite sign classes shows that both sides take one common value $\theta$ almost everywhere. Now $s_{ik}=\theta v_i v_k$ on almost every pair. A positive density of directed triangles forces $\theta=+1$, proving (14).

Suppose (13) fails along a subsequence for the marked version. For the tournament at $t$ use only rows of its marked edges. Discard $o(n^3)$ exceptional pairs and repair their orientation arbitrarily. This preserves cut discrepancy in mean by injectivity at $t$. Assign to the unordered pair of every remaining arc the sign $+1$ when the corresponding triangle has $Q>1/2$, and $-1$ otherwise. On the first class $W$ is positive on all but $o(n^4)$ tests in total, since $Q=1+o(1)$ in mean there. For the second class $Q=o(1)$ in mean absolute value. Indeed $Q$ has negligible negative part in triangle mean by §2 with $\sigma=+1$ and $K_+=o(1)$. On this class the two baseline sets exhaust the positive tests up to $o(n^4)$ total exceptions, by the same count in §2. Hence on cyclic tests of §3 the sign $W$ equals the assigned sign apart from $o(n^4)$ choices. The product over cyclic rotations is one. This proves the hypothesis of (14).

At each $t$ keep a larger vertex sign class. This selects at least $|D|/2$ marked edges. All but $o(n^3)$ triangles whose two $t$-edges are selected have assigned sign $+1$. Thus the total active disagreement on those triangles, with all test rows allowed, is $o(n^4)$. But [marked reversals §§3–5](marked-reversals.md) contradict this directly, taking $P=X$ and the selected edges as the marks. Those sections start from (5) there and need no comparison hypothesis on the other triangles. This proves (13).

## 9. A new sufficient test at the occupied centre

Still assume $N=O(n^2)$. For each $a\in X$ define the matrix, with zero columns at undefined positions,
$$
      U_a(p,s)=f(p,s)g(p,P_s a)\,1_{\{a\in A_s\}}.
$$
If $D_4=O(1/n)$ and $K_+=o(1)$, there is a constant $\xi>0$ such that at least $\xi n$ indices $a$ have sets $B_a\subset X,S_a\subset Y$ each of size at least $\xi n$ on whose product $U_a=-1$ except for $o(n^2)$ entries uniformly. The dual result holds for the other input part.

Indeed choose the positive mass in (13). By (3a), triangles there with $m\le c n$ have mass at most $4cnD_4/\epsilon^2$ in $n^{-3}$ units, which is small at sufficiently small fixed $c>0$. At an outer triple with the remaining multiplicity let
$$
 B=\{p\in A_b:g(p,c')\ne g(a,P_b p)\},\qquad S=\{s\text{ in its representations}\},
$$
where $c'$ denotes the outer symbol. Then $|S|=m\ge cn$, and $|B|\ge\epsilon n/5$ for typical retained triples by the degree at $b$ and $Q\le1-\epsilon$. By the first equality of (3) the number of $p\in B,s\in S$ with $F(p,s)G(p,P_s a)=1$ is $o(n^2)$ on all but negligible triangle mass. This follows by Markov on the total $o(n^4)$ such errors and the upper bound $m\le n$. On $B\times S$ the two indicators individually have mean $1/2+o(1)$ by cut discrepancy and injectivity of $s\mapsto P_s a$. They must therefore be complementary almost everywhere. At most $n^2$ triangles have any specified $a$, proving the claim.

Thus a vanishing mean normalized cut norm of $U_a$ suffices for $\liminf K_+>0$ under $D_4=O(1/n)$. Even an upper bound excluding near-complementarity on all positive-density rectangles at typical $a$ suffices. This last condition concerns products on a matching and does not follow here from the three individual cut estimates.


## 10. A test at the actual multiplicity scale

There is a version of §9 with no upper bound on $D_4$. Define
$$
     J_a(p,s)=1_{\{a\in A_s\}}\big(F(p,s)G(p,P_s a)-1/4\big),
     \qquad \beta_a=\|J_a/n\|_{\rm op}.
$$
If $K_+=o(1)$ and $N=O(n^2)$, some fixed $\xi>0$ has
$$
                  \#\{a:nD_4\beta_a^2\ge\xi\}\ge\xi n             \tag{15}
$$
eventually. In particular $nD_4\beta_a^2\to0$ in probability over $a$ suffices for $\liminf K_+>0$. The implication holds with the dual input as well.

Indeed apply (13), then (3a) to discard the triangles there with $m<c_0/D_4$ at a total cost of at most $4c_0 n^3/\epsilon^2$. Choose $c_0$ sufficiently small. In the notation $B,S$ of §9, the first identity in (3) and Markov on the triangle law give
$$
    \frac{1}{n m}\sum_{p\in B,s\in S}F(p,s)G(p,P_s a)=o(1)
$$
at uniform tolerance after losing $o(n^3)$ further triangles. The factor $m$ in the denominator is cancelled exactly by the weighting of each outer triple by $m$. Since $|B|\ge\epsilon n/5$, the rectangular sum of $J_a$ on $B\times S$ has magnitude at least $|B|m/8$. The operator bound on that sum is $n\beta_a\sqrt{|B|m}$. Hence
$$
             \beta_a^2\ge\frac{\epsilon m}{320n}
                      \ge\frac{\epsilon c_0}{320 nD_4}.
$$
The positive fraction of triangles gives a positive fraction of $a$ as claimed.

A more local form follows by applying (13) with marks on both $t$-edges and retaining the multiplicities within the marks. For every fixed $\delta>0$ and all $D$ of size at least $\delta n^2$, at least $\xi_\delta n^3$ marked triangles have
$$
   \xi_\delta/D_4\le m_D\le n\beta_a^2/\xi_\delta
$$
and intermediate $Q$. In particular the quantity $nD_4\beta_a^2$ actually stays away from zero in probability, since a positive-density set of contrary rows would give marks by taking all edges on these rows. Cut discrepancy of $F$ guarantees a positive density of such edges.

For comparison with the separate signs, $4\beta_a\le\|f/n\|_{\rm op}+\|g/n\|_{\rm op}+\|U_a/n\|_{\rm op}$ by expanding the two indicators, restricting to defined columns and using the injection $s\mapsto P_s a$. The mixed product term is the extra input. Nothing here bounds it at the required scale using only the two separate operators.


In fact for each fixed $\delta>0$ the lower-tail statement holds for
$$
     nD_4\min_{\substack{S\subset\{s:a\in A_s\}\\ |S|\ge\delta n}}
               \|J_a(:,S)/n\|_{\rm op}^2,                         \tag{16}
$$
where the minimum of the empty set is taken as infinity. Choose a contrary set of columns at each contrary row and mark exactly those edges. The internal indices of each marked triangle lie in the chosen set of its outer row, so the same rectangular test uses the restricted operator. For $D_4=O(1/n)$ the same argument gives the stronger geometric conclusion that for typical $a$ every positive-density set of its incident labels contains a positive-density subset on which the near-complementarity of §9 holds against a common positive-density set of tests, in the iterated lower-tail sense.

