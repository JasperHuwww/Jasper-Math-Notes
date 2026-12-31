# A three-slice border rank test for marked Latin squares

[PROOF, provisional hand proof] The finite reduction uses a three-slice alternating flattening, a commutator calculation and [mixed four-table tests §1](mixed-four-tables.md). It puts no bound on coefficients in decompositions. Apply [ordinary scarcity §1](ordinary-scarcity.md), including its metric and inverse inputs, to pass from positive ordinary octahedron density to superquadratic four-set count. We give both a full host test and a version internal to arbitrary partial Latin tables.

## 1. Local data and a finite inequality

Let $A$ be a mark inside a partial Latin table $B$ of order $n$. Use $X$ for input, $Y$ for output and $s$ for labels. Write $\nu_A=\mathcal N_A/n^5$ with the ordinary ordered octahedron convention, and $\delta=|A|/n^2$. Fix a symbol $o$ of host degree $d_o$. Identify its image in $Y$ with its domain $I_o\subset X$ by its matching. Restrict every host matching to those two sets, obtaining partial injections
$$
                  L_s:I_o\dashrightarrow I_o,\qquad L_o=1 .
$$
Let $L_s^A$ be the further restriction keeping only edges marked in $A$. For each ordered $s,t$ let $w_{ost}$ count inputs $u$ on which $L_s L_t u$ exists and at least one of its two edges is marked. No condition is put on the mark of $o$.

Fill the three partial injections $1,L_s,L_t$ with **arbitrary nonzero complex entries** on their supports, and zeros elsewhere, using columns for inputs. Let $R_{ost}$ be the least possible border rank of the resulting $3$ by $d_o$ by $d_o$ tensor, allowing the three fillings to vary separately, even across different ordered triples. Border rank at most $R$ means membership in the closure of sums of $R$ simple tensors. The minor argument below works for Euclidean and Zariski closure. Put $R_{ost}=0$ at $d_o=0$. Define
$$
       k_{ost}=R_{ost}-d_o\ge0 .
$$
For each $o$,
$$
       \boxed{\quad
       \sum_{s,t}(w_{ost}-4k_{ost})_+
                      \le 2\nu_A^{1/8} n^3 .
                 \quad}                                           \tag{1}
$$
In the test counting only those paths with a specified one of the two edges marked, the factor two on the right can be dropped. When both edges are required marked the right side can be replaced by $\nu_A^{1/4}n^3$.

### Proof of the commutator bound

Make the first slice the identity by diagonal rescaling. Call the other slices $S,T$. Then
$$
             \operatorname{rank}
        \begin{pmatrix}0&I&S\\-I&0&T\\-S&-T&0\end{pmatrix}
              =2d_o+\operatorname{rank}(TS-ST)\le 2R_{ost}         \tag{2}
$$
for a minimizing filling. Block elimination gives the equality. On each simple tensor the displayed linear flattening is the tensor product of a three-dimensional alternating matrix with a rank-one matrix, of rank at most two. Subadditivity and closedness of the rank bound by minors give the inequality. The minimum over fillings exists because the ranks form a nonempty finite set of integers.

In the $w_{ost}$ tested columns the product $ST$ has a nonzero entry. Unless $L_tL_s$ also exists there with the same destination, that column of $TS-ST$ is nonzero. A matrix with at most two nonzeros per row has at most twice its rank in nonzero columns, by choosing a row basis. Thus at least $(w_{ost}-4k_{ost})_+$ of the tested paths meet the reversed path. This argument uses nonzero entries only and allows arbitrary phases and magnitudes. One can equivalently use half the minimum rank of this commutator in place of $k_{ost}$.

### Proof of the counting bound

A meeting has the four incidences
$$
               L_t u=a,\quad L_s a=b,\quad
               L_s u=c,\quad L_t c=b.                             \tag{3}
$$
The six variables $s,t,u,a,b,c$ are the six edges of a $K_4$ of constraints. At each vertex the table is a relabelled subtable of $B$. Designating one of the first two incidences as marked gives a relabelled subtable of $A$ there. Its ordinary octahedron count is at most $\mathcal N_A$. The mixed four-table bound therefore gives at most $\nu_A^{1/8}n^3$ such meetings, including all coincidences of variables. Sum over the two choices for (1). When both are marked, use those two marked tables as the first two factors in the mixed proof, leaving a third vertex as the external table. The calculation gives $Q^4\le n^7\sqrt{\mathcal N_A\mathcal N_A}$ for the number $Q$ of meetings, as required.

## 2. A full host

For full $B$ write $\bar k=\mathbb E_{o,s,t} k_{ost}$. Then
$$
    \boxed{\quad 2\delta-\delta^2\le
                        4\bar k/n+2\nu_A^{1/8} .\quad}             \tag{4}
$$
Indeed, sample $o,s,t$ and $u$ uniformly independently. Given the first matched edge of the path (the $t$-edge at $u$), its image in $Y$ has uniform inverse under a fresh $o$. Hence the next input $L_t u$ is uniform independent of that edge. The next symbol $s$ is fresh too. The two tested host cells are independent uniform, giving $\mathbb E w_{ost}=n(2\delta-\delta^2)$. Apply (1). This independence need not hold at a fixed $o$.

Two useful refinements are
$$
 \begin{split}
 \mathbb E_{o,s,t}(a_s+a_t-a_s a_t-4k_{ost}/n)
                  &\le2\nu_A^{1/8},\\
 \mathbb E_{o,s,t}(\max(a_s,a_t)-4k_{ost}/n)_+
                  &\le2\nu_A^{1/8},
 \end{split}
$$
where $a_s=|A_s|/n$. In the first line we can in fact place a positive part **after** the average in $o$ and **before** the average in $s,t$, by the same reasoning conditional on both labels and Jensen. For the second, even for fixed $o,s,t$ the two path positions separately use all edges of their respective matchings as $u$ varies.

If some nonzero filling of the full incidence tensor has border rank $R$, then $k_{ost}\le R-n$ for every triple, since the local arrays are obtained by linear maps including possible repeated slices. Consequently at any fixed $0<\delta_0\le1$ the condition
$$
   \limsup_n (R-n)/n < (2\delta_0-\delta_0^2)/4                    \tag{5}
$$
suffices for the superquadratic conclusion for **every** mark of density at least $\delta_0$. An average of local excesses satisfying the same bound suffices as well. In particular $R=n+o(n)$ gives every fixed positive density. The proof does not convert an arbitrary border-rank approximation into a controlled nuclear-norm decomposition.

In the other direction, the presence of even one mark of density at least $\delta_0$ with only quadratically many witnesses in a single orientation forces the lower bound $(R-n)/n\ge(2\delta_0-\delta_0^2)/4-o(1)$ for **every** nonzero filling of the full host. At the level of local triples, whenever $a_s\ge\gamma$ or $a_t\ge\gamma$, all but $o(n^3)$ triples among them have $k_{ost}\ge(\gamma/4-o(1))n$ by the second refinement.

## 3. Partial tables and a degree gap

For a fixed $o$, write the host matching as edges $(u,y,o)$, where $y=B_o u$. Define
$$
 p_o(u)=\#\{v\in B_o(I_o):(u,v)\text{ is occupied in }A\},
 \qquad
 q_o(y)=\#\{v\in I_o:(v,y)\text{ is occupied in }A\}.
$$
The paths with both edges marked number exactly $\sum_{(u,y,o)\in B}p_o(u)q_o(y)$, by choosing the two edges at the intermediate vertex. Hence for any nonzero filling of $B$ of border rank $R$,
$$
 \boxed{\quad
    {1\over n^3}\sum_{(u,y,o)\in B}p_o(u)q_o(y)
                     \le {4(R-d_o)\over n}+\nu_A^{1/4} .
       \quad}                                                     \tag{6}
$$
One can replace $R-d_o$ by the local mean over $s,t$ of $k_{ost}$.

Here is a consequence independent of the full-host hypothesis. For every fixed $\gamma,\epsilon>0$ there is $c>0$ such that if $\nu_A=o(1)$ then for all sufficiently large $n$, among the symbols of marked degree at least $\gamma n$ at most $\epsilon n$ can have $R<d_o+cn$. The same statement holds with local mean excess in place of $R-d_o$. In particular taking $B=A$ gives a gap above the large slice degrees for a hypothetical dense free table. The claim tolerates a small exceptional set of symbols.

To prove this, in the three pair shadows of $A$ call an edge weak if it belongs to fewer than $\beta n$ shadow triangles. For any fixed $\eta>0$ one may choose $\beta>0$ so that at most $\eta n^2$ true triples contain any weak edge for all large $n$. Indeed for one specified pair of parts keep only weak edges there and both other shadows. There are at most $\beta n^3$ triangles. Ordinary triangle removal deletes at most $\eta n^2/3$ edges for small enough $\beta$. All true triples involving the designated weak pair were edge-disjoint triangles, so sum the bound over the three choices. This is the same triangle removal input as in [opposite lifts §1](opposite-lifts.md).

Every remaining marked triple $(u,y,o)$ has $p_o(u),q_o(y)\ge\beta n$ by the shadow triangles on the two pairs containing $o$, since $B$ contains $A$. With $\eta<\epsilon\gamma/2$, all but $\epsilon n$ of the indicated symbols have at least $\gamma n/2$ such triples. Use (6) to get the assertion with $c=\gamma\beta^2/16$. This does not imply a gap above $n$ in a partial table whose degrees are all below $n$ by a substantial fraction.

## 4. Finite checks

[Integer tests](code/check_codex_latin_border.py) compared both sides of the block elimination, actual meetings, the marked-path lower counts and the independent full averaging identity on 575 full and 571 partial input boards. The 42,784 ordered triples of symbols include 28,720 with a repeated label. There were 15 nonzero cases of equality in the column support estimate. The tests use attained commutator ranks for sampled signs. They do not compute any algebraic border rank.
