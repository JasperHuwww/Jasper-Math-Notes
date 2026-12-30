# Eight matched labels in a product cube

[PROOF, provisional hand proof] This is a label-local version of [odd group words §§2–3](odd-group-words.md). It works also for families of bijections without any group table on the underlying points. It will be used with the labels restricted and **all** the cross positions available up to small errors.

## 1. The group statement

On a group $K$ of order $m$ put arbitrary signs on the positions $(x,y)$ of the table with label $xy^{-1}$. Let $D\subset K$ have density $\delta$. For independent uniform $x,y,g$,
$$
  \Pr\big[xy^{-1}\in D,\ 
   H(x,y)H(xg,y)H(x,yg)H(xg,yg)=+1\big]\ \ge\ \delta^8/31.        \tag{1}
$$
This includes trivial steps. Their unconditional cost inside this event is $\delta/m$. Only the matched label is restricted to $D$, with no test of membership at the two crossed labels. Positive product allows a split into two signs of each kind.

## 2. A loop on pairs of inputs

Let a letter $s$ stand for a bijection from columns to rows on two sets of the same size, with compositions from the right. Put
$$
          T_s(x,y)=(s y,s^{-1}x).
$$
For an array of four pairs on two rows and two columns let $R$ be the product of its four signs. Under $T_s$ the two coordinates trade roles. The product $R_{\rm before}R_{\rm after}$ equals the product of the four matched square signs at $s$ indexed by those pairs. Indeed the sign for a pair $(x,y)$ is
$$
        H(x,y) H(s y,s^{-1}x) H(x,s^{-1}x) H(s y,y).
$$
The last two factors disappear on multiplying over the array. This also holds with coincidences, in particular with one specified pair on the matching (its square has sign $+1$).

Take six arbitrary bijections $p,x_1,q,y_1,r,z_1$ from columns to rows. For the word table below use short names $p,x,q,y,r,z$ for them respectively and upper case for inverse. Use the eight products obtained by choosing the first, second and third letter respectively from $\{p,x\},\{Q,Y\},\{r,z\}$. Start at the pair $(s_0 v,v)$ with $s_0=pQr$. Complete it to an array using an additional row and column. Compare $T_{s_0}$ with the seven successive $T_{s_i}$ given below. Just before step $i$ the distinguished pair is $(l_i v_i,v_i)$, so $l_1=s_0$ and
$$
                  l_{i+1}=s_i l_i^{-1}s_i,\qquad
                  v_{i+1}=s_i^{-1} l_i v_i .
$$

| $i$ | $s_i$ | $l_i$ | $s_i^{-1}l_i$ | free letter |
|---|---|---|---|---|
| 1 | pYr | pQr | RyQr | q |
| 2 | xYr | pYqYr | RyXpYqYr | p |
| 3 | xQr | xQyPxYr | RyPxYr | p |
| 4 | xQz | xQyXpYr | ZyXpYr | r |
| 5 | xYz | xQzRyPxYz | ZyQzRyPxYz | q |
| 6 | pYz | pYrZqYz | ZrZqYz | r |
| 7 | pQz | pQzRz | Rz | r |

The two alternating products $s_7s_6^{-1}s_5s_4^{-1}s_3s_2^{-1}s_1$ and $s_1s_2^{-1}s_3s_4^{-1}s_5s_6^{-1}s_7$ both freely reduce to $s_0$. Thus the two array endpoints agree for every starting array. Multiplication along the two paths gives an identity of product $+1$ among **31** square signs, seven times four and the three remaining at the direct step. The distinguished direct square was identically positive. On every long step there is a letter appearing just once in $s_i^{-1} l_i$ and absent from $s_i$ itself. This property controls the exceptional input on the long path.

## 3. Probability and label load

Take the six letters to be left translations by independent uniform elements of $K$. With probability at least $\delta^8$, all eight products belong to $D$. In fact the indicator $1_D(pq^{-1}r)$ has mean $\delta$ and duplicating its three inputs in succession by Cauchy gives exactly the eight tests.

Independently choose $v$ and the extra row and column uniformly. Before imposing the eight tests, each of the 31 readings has a uniform matched label and two independent uniform matching endpoints (using columns to index them). For the three ordinary pairs at each step this follows because the extra inputs are independent and every prefix acts by bijections and a possible swap of axes. For the distinguished pair on a long step, $v_i$ is uniform even conditional on the letters. Its partner column is $s_i^{-1}l_i v_i$. Given all letters except the indicated free letter and given $v_i$, this partner is uniform, and $s_i$ is already determined. In all cases a uniform label and two independent uniform columns give the square law in (1). On the eight-test event some reading is positive with its label in $D$, so a union bound gives (1). There is no independence requirement among the 31 readings.

## 4. A criterion for a dense family of matchings

Let $\mathcal A$ contain $k=\Omega(m)$ bijections between parts of size $m\to\infty$, with $m-o(m)$ distinguished genuine edges per matching, uniformly, disjoint among matchings. Thus $k\le(1+o(1))m$. Use normalized Hamming distance $d$ between bijections. Suppose that a positive fraction of the $k^3$ triples $p,q,r$ admit a matching $a\in\mathcal A$ with
$$
                          d(pq^{-1}r,a)=o(1) .                   \tag{2}
$$
The tolerance is uniform. Then for arbitrary signs on the board, $\Omega(m^3)$ nontrivial matched squares with both matching edges genuine have positive sign product. This persists if $o(m^2)$ cross positions are unavailable, by deleting the affected tests at cost $O(k)$ per position.

For a proof by contradiction suppose positive tests of the indicated kind are $o(m^3)$. Declare a test bad if it is positive, trivial or lacks a genuine matching edge. The total is still $o(m^3)$ over the actual letters and ordered pairs of columns. Also $a$ in (2) is unique when it exists by disjointness on genuine edges. Each particular $a$ gets only $O(m^2)$ triples. Indeed count agreements with $a$ where the $r$ edge is genuine. Each contributing triple has at least $m/2$ of these. Given $p,q$ and the input to $r$, the required image under $r$ is forced and determines $r$ by disjointness.

Choose six independent uniform matchings and the three independent starting inputs as in §3. Duplicating the three arguments of (2) by Cauchy, with positive probability each $s_i$ including $s_0$ has a representing actual matching $a_i$. Continue to use the **exact products** $s_i$ in the walks. In the 31 readings their uses in place of $a_i$ on random inputs cost $o(1)$ in total probability on the selected event. Indeed conditional on the six matchings every individual row and column of every tested pair is uniform. Use Hamming distance on the forward and inverse maps. It suffices to bound the probability of bad tests at $a_i$.

For ordinary pairs at a step the endpoints are independent uniform conditionally on the six letters. Keeping just the current triple test (2) gives $O(1/m)$ mass per represented letter before conditioning, so bad tests cost $o(1)$. For the distinguished pair on a long step, keep just that same triple test. Compare the columns $v_i$ and $s_i^{-1}l_i v_i$, which suffice off the preceding replacement error. The first is independent uniform conditionally on all six letters. At the single occurrence of the free letter the input is uniform conditional on all letters as well, hence its matching edge is genuine except with probability $o(1)$. With the other five letters and $v_i$ fixed, the second column has mass at most $1/k$ per value on this genuine event, since the free letter acts by its map or inverse with disjoint genuine edges. This gives mass $O(m^{-3})$ per represented letter and endpoint pair, plus the $o(1)$ loss. No earlier prefix needs to omit the free letter. Uniformity of $v_i$ is sufficient.

Consequently with positive probability all 31 signs are negative. This contradicts §2, proving the criterion. In applications $\mathcal A$ may be a family in one subrectangle of a much larger table, provided the subrectangle has linear side lengths and the genuine matchings retain the indicated sizes.

## 5. A fixed tolerance and a finite inequality

Take $k$ bijections between parts of size $m$, each with at least $(1-\gamma)m$ genuine edges, disjoint among letters. Set
$$
 t=\Pr_{p,q,r}\big[\exists a\in\mathcal A:
                         d(pq^{-1}r,a)\le\epsilon\big],\qquad
 C=\frac1{1-\epsilon-\gamma}
$$
where $0\le\epsilon<1/15$, $\epsilon+\gamma<1$. Choose any one representative when available. Put $e$ equal to the fraction of bad tests as in §4 with denominator $km^2$. Then
$$
  t^8 \big(1-15\epsilon-7\gamma\big)_+^3
                   \ \le\ C(24+7m/k)e .                          \tag{3}
$$
In particular for a full Latin table with all $m$ labels and an arbitrarily signed board, if $E$ counts nontrivial positive products with one specified matched label and an ordered pair of its column endpoints, summed over these labels and endpoints, then
$$
             \frac{E}{m^3}+\frac1m\ \ge\
                \frac{(1-\epsilon)(1-15\epsilon)^3}{31}\, t^8 . \tag{4}
$$
The matching convention here has no normalization ambiguity at an intercalate. Each choice of which equal diagonal to use is counted. Taking $\epsilon=0$ gives $1/31$ on group tables. The stronger whole-group estimate in [group crossing](ramsey/group-crossing.md) uses additional spectral information.

To prove (3), a represented label has probability at most $C/k$ before imposing the other seven triple tests, by the genuine $r$ count in §4 with $(1-\epsilon-\gamma)m$ agreements. For a fixed successful six-letter tuple call $v$ usable if it passes the following requirements.

* The starting matching agrees with its representative at $v$.
* Along the seven steps from $(s_0v,v)$ the product map and the inverse map coincide with the corresponding representative and its inverse at their two inputs.
* For each long reading the indicated single occurrence in the reduced relative word acts by a genuine edge at its input starting from $v_i$.

Every input here is uniform over $v$ since the products are bijections. Thus at least a fraction $(1-15\epsilon-7\gamma)_+$ of columns are usable. Choose three independent columns $v,v',v''$, using $(s_0v,v)$ as distinguished pair, $s_0v'$ as extra row and $v''$ as extra column. With probability at least the left side of (3) the tuple succeeds and all three are usable. In each path, each extra coordinate is a coordinate of the path from one of the two extra distinguished pairs. Thus all representative comparisons hold on the entire four-position array. This duplication avoids charging both off-diagonal inputs again for every square.

On this event one of the 31 readings is positive. For each of the 24 ordinary pair readings ignore usability after making the comparison. The unconditional mass of a particular actual label and ordered endpoints is at most $C/(km^2)$, from the representative count and independence of the two endpoints. For each of the seven other readings keep the free-letter genuine-edge requirement but drop the other restrictions except the current triple test. The mass is at most $C/(k^2m)$ by §4, using the relative word as the second endpoint. Multiplying by $km^2 e$ and summing proves (3). One can include unavailable crossed cells in the definition of bad at no change in this proof.

[Finite checker](code/check_codex_label_cube.py) verifies the two free products, all seven relative words with private occurrences, and the 31-sign identity on 6,000 arbitrary bijection arrays. It also checks the joint marginal of matched label and relative group element on 71,266 six-letter samples over six groups, including $S_3$, and the cube bound on all 140 label subsets there. It does not certify the limiting component proof in [helper components](helper-components.md).
