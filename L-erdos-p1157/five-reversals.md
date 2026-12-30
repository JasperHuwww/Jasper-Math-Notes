# Five moves and the two possible sources of disagreement

**Update.** [Fresh flip](fresh-flip.md) now gives positive lower limit at length three in all orientations under half density and $N=O(n^2)$. It uses the bounded-multiplicity argument of [three reversals §§2–3](three-reversals.md) and the [active gap](active-gap.md).

[PROOF, joint local hand argument, unrefereed] Take a partial Latin square $E\subset X\times Y\times Z$ with all parts of size $n$, $|E|=(1/2+o(1))n^2$ and $o(n^3)$ four-edge sets on at most seven points. Write $F,G,H$ for its projections to $XY,XZ,YZ$, and $f,g,h$ for their signs, twice the indicator minus one. The facts about this regime used below are the cut estimates from density one half and the flip of the opposite two marks on almost every angle in each orientation. See [half cap](half-cap.md), including the attribution there to Wu and Peng.

## 1. Statement

At $t\in Z$ let $M_t$ be the matching from $X$ to $Y$. Apply a word of $j$ independent uniform letters to a uniform $x\in X$, alternating $M_t$ and its partial inverse starting with the forward map. Let $K_j(X,Z;Y)$ be the probability that this and the reversed word are both defined. Then
$$
     \liminf_n K_j(X,Z;Y)>0 \qquad(j\ge5\text{ fixed odd}).         \tag{1}
$$
This holds in each of the six orientations. There is no separation, operator norm or multiplicity hypothesis. The final covering step is due to the parallel Ramsey research thread in [defect cover](ramsey/defect-cover.md). This note records an audit, the precise inputs to the longer argument, and a reduction for length three.

## 2. Checking the covering step

For a real edge $e=(r,s,c)$ and a row $p$, count the $b$ with
$$
   (p,b,z)\in E,\quad H(s,z)=1,\quad F(r,b)=1,\quad H(b,c)=0.       \tag{2}
$$
Write this count as $W(e,p)$. By [defect cover §1](ramsey/defect-cover.md), independently of any reversal assumption, every collection $\mathcal D$ of pairs $e,p$ satisfies
$$
         \sum_{\mathcal D} W(e,p)=o(n^4)
          \quad\Longrightarrow\quad |\mathcal D|=o(n^3).          \tag{3}
$$
Here are details of the error accounting. Let $A_p$ denote the support of $F(p,\cdot)$, $N_{ps}$ the possible $b$ from the first two conditions, and $U_e$ the agreement set of $F(r,\cdot),H(\cdot,c)$. At fixed $p,s$ the selected edges match a set of $r$ bijectively to a set of $c$. The imbalance of the two kinds of disagreement on $N_{ps}$ summed over those edges is $o(n^2)$ by two cut estimates. Thus the hypothesis of (3) implies $\sum_{\mathcal D}|N_{ps}\setminus U_e|=o(n^4)$. In the unrestricted experiment
$$
    |N_{ps}|=\sum_zG(p,z)H(s,z)=n/4+o_{L^1}(n),\qquad
    |A_p\cap U_e|=n/4+o_{L^1}(n).
$$
The second estimate first uses the injective projection $e\mapsto(r,c)$ to give $|U_e|=n/2+o_{L^1}(n)$, then the cut test at fixed $e$. Since $N_{ps}\subset A_p$, the total symmetric difference from $A_p\cap U_e$ is $o(n^4)$ on $\mathcal D$.

For an ordered pair $e,e'$ at $s$ write $P_{ee'}$ for the rows selected at both. Summing the symmetric difference estimate with at most $2n$ uses per term, then applying cut discrepancy on $P_{ee'}\times(U_e\triangle U_{e'})$ for each of at most $n^3$ pairs, gives
$$
        \sum_{e,e':\,s=s'} |P_{ee'}|\, |U_e\triangle U_{e'}|=o(n^5).
$$
If $|\mathcal D|\gg n^3$, Cauchy–Schwarz at $p,s$ gives $\sum |P_{ee'}|\gg n^4$. Dropping $p$ at cost $n$ gives $\gg n^3$ pairs with symmetric difference $o(n)$ at a single vanishing tolerance. A largest ball at each $s$ contains in total $\gg n^2$ edges, contradicting [product columns §1](product-columns.md) by the fifteen comparisons on a six-cycle. The proof also gives (3) for the other disagreement type by the initial cut estimate.

Assume $K_3^Y=o(1)$. Write $L(x,b)$ for the label of an occupied cell. On (2) put $t=L(r,b)$. At $r$ the opposite cross to $H(b,c)=0$ gives $(a,s,t)\in E$. Flips at $t,s$ give $F(a,b)=G(a,c)=0$. These three exceptional counts are $o(n^4)$, since each bad angle fixes its third edge by a pair and leaves at most $n$ choices of $p$. Now [reverse words (6)](reverse-words.md) gives
$$
                              g(a,z)=g(p,c)                        \tag{4}
$$
with $o(n^4)$ exceptions, using $H(s,z)=1$ alone. Equivalently, if $(q,s,z)$ is the actual edge, the arms at $(r,z)$ with indices $b,s$ have crosses $G(p,c),G(q,t)$. Two positives count $K_3^Y$, and two negatives cost the same up to $o(n^4)$ by the cut test over arm endpoints. Then the angle at $s$ makes $G(q,t)$ opposite to $G(a,z)$. The arms determine the record, and the last angle leaves at most $n$ choices of $r$ followed by unique $b,p$. In particular (4) does not assume $F(p,s)=1$.

## 3. Closing the argument

Suppose on a subsequence one of the probabilities in (1) tends to zero. By [odd extension §§1–2](odd-extension.md), $K_3^Y,K_5(X,Z;Y)$ both tend to zero. There are signs $Z_p(x,y)$ agreeing with $g(x,L(p,y))$ on $F(p,y)=1$ except for $o(n^3)$ triples, changing sign across the simultaneous move $(x,y)\mapsto(M_t^{-1}y,M_t x)$ except for $o(n^4)$ tests with an extra row $p$. On (2) this gives
$$
              -Z_p(r,s)=Z_p(a,b)=g(a,z)=g(p,c).
$$
The move with its extra row recovers the record and a failed agreement at $(a,b,p)$ allows at most $n$ choices of $t$. Taking $\mathcal D=\{(e,p):-Z_p(r,s)\ne g(p,c)\}$ gives the premise of (3). Thus
$$
                \mathcal R=\mathbb E_{e,p}[-Z_p(r,s)g(p,c)]\to1.
$$
This is exactly what [signed transfer (17)](signed-transfer.md) excludes. To locate the dependencies, saturation at a real cell passes by the move to the missing triple. Use [twin quotient §§2–3](twin-quotient.md) from its equation (2) on, with the extra rounding cost in [metric completion §3](metric-completion.md). The latter note forces a linear matching of near negatives on the row or column side of $g$. [Signed transfer §§1–5](signed-transfer.md) and [paired collision §§2–3](ramsey/paired-collision.md) exclude either choice using signed isometries, actual angles and the triangle weights. Inverting the permutations interchanges the two signed rules. No second vanishing length-five probability is required. The spectral branches in §§12.149–152 of the log are unnecessary. This proves (1).

By [odd extension §5](odd-extension.md) there are $\Omega(n^{j+1})$ distinct supports of signed relations of length $2j$ with coefficients of magnitude one, zero boundary on $X,Z$ and boundary the difference of two distinct $Y$ vertices. Their projection on $XZ$ is a simple cycle and $\Omega(n^2)$ supports can be packed edge-disjointly. The endpoint marks at the initial row are opposite. Also [even relations §6](even-relations.md) excludes an almost everywhere second Latin labelling satisfying its (12). In fact the counting proof there requires only row injectivity to contradict (1) for the indicated orientation. These conclusions do not give a four-edge configuration.

## 4. A shorter target

Suppose only $K_3^Y=o(1)$. Choose a uniform hole $a,b$ of $F$ and a uniform triangle
$$
             (a,s,t),\quad(r,b,t),\quad(r,s,c)
$$
at it with all outer pairs absent. Ignore holes with fewer than $n/8$ choices. They have vanishing proportion, and this sampling differs from a uniform triangle by $o(1)$ in total variation, since the number of choices is $n/4+o_{L^1}(n)$. Resample independently at the same hole, with new outer symbol $c'$. With $d$ the normalized Hamming distance on sign columns, we have
$$
                         \liminf_n \mathbb E d(g_c,g_{c'})>0.      \tag{5}
$$
Indeed, if the expectation tends to zero, take $w_{ab}$ to be a coordinatewise majority of $g_c$. Its mean distance from $g_c$ tends to zero. On active rows $p\in A_b$ (here $A_b=\{p:F(p,b)=1\}$), $w_{ab}(p)=g(a,L(p,b))$ up to vanishing mass. This follows from [product columns (2)](product-columns.md), or directly since a fraction $1/2+o_{L^1}(1)$ of choices have $F(p,s)=1$ by cut discrepancy at the fixed hole, and on those choices [reverse words (6)](reverse-words.md) forces that value.

Put $Z_p(a,b)=w_{ab}(p)$ on holes and $Z_p(r,s)=-g(p,c)$ at real edges. On real cells the prescribed agreement on active tests follows from the angle at $s$. Almost every move is a triangle of the displayed kind in one of the two directions, so the move flip holds as well. These signs force $K_5=o(1)$ by [odd extension §2](odd-extension.md), contradicting (1). This proves (5). In particular $K_3^Y=o(1)$ requires genuine dispersion of columns, even allowing arbitrarily many near duplicates. The dual assertion holds on the row side by swapping $X,Z$.

