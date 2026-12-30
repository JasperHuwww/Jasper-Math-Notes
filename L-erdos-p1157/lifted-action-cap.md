# A relative bound for partial Latin tables above a group

[PROOF mod the finite action and adaptive arguments, provisional] The local matchings can be different at every occupied base cell. No completion or simultaneous identification of their internal multiplication rules is used.

## 1. Statement

Let $G$ have order $m$. Let $T$ be a partial Latin table with maps $\alpha,\beta,\gamma$ from its rows, columns and labels to $G$. Choose an integer $b\ge1$ and fixed $C_0\ge1$ such that
$$
     |\alpha^{-1}(x)|,\ |\beta^{-1}(y)|\le b,\qquad
     |\gamma^{-1}(z)|\le C_0 b .
$$
Set $n=mb$ and pad the two input parts with empty vertices to size $n$, using exactly $b$ above each base input. Write $F$ for the indicator of the cells of $T$ satisfying
$$
                    \alpha(i)\beta(j)^{-1}=\gamma(T(i,j)).
                                                                    \tag{1}
$$
In particular one can keep just these cells as a partial table. Let $Q$ count ordered pairs of cells of the same label whose two crosses are present, including repetitions, in $T$. It suffices to count this in the retained table alone.

Suppose $Q=o(n^3)$. For any row and column restrictions $R,S$ on the padded vertices and any $[0,1]$-valued test $Y$ of [adaptive words §1](adaptive-words.md) on the base pair, one has
$$
   \mathbb E_{i,j}
      (F(i,j)-1/2)1_R(i)1_S(j)Y(\alpha(i),\beta(j))\le o(1).
                                                                    \tag{2}
$$
The error is uniform for fixed protocol bounds and $C_0$. Either $m$ or $b$ may stay bounded. In particular at retained density at least $1/2-o(1)$ there is absolute balance in (2), and the signed integrals on each transcript have vanishing total absolute mass. This last assertion follows by taking the sign events and using the other three rectangles as in [adaptive cap §5](adaptive-cap.md).

No lower bound is assumed on the used fibre sizes. One may take $R,S$ to exclude all padding. The assertion then compares with half the **actual** size of those rectangles weighted by the same test, with error measured in units $n^2$. If all but $o(n^2)$ occupied cells satisfy (1), the full occupancy can be used in (2). The ordered count with distinct ends gives actual four-sets on at most seven points with bounded multiplicity. There are at most $n^2$ repeated ends, so a fixed violation of (2) forces $\Omega(n^3)$ such four-sets for large $n$.

## 2. A version of the action estimate with arbitrary internal matchings

Use the outer space $\Omega$ and the two actions from [finite action cap §§1–4](finite-action-cap.md). Give every point $\omega$ a partial Latin table on two copies of $[b]$ with a common list of $c$ possible colours, $b\le c\le Cb$ for fixed $C$. Here colours denote **local label indices**, not a Ramsey colouring. Write $f(\omega,r,s)$ for the occupancy, and use independent uniform internal indices $r,s$ at every sampled point. All labels in such a table give partial matchings. At any cell at most one label occurs.

For a step $t$ and a point $(\omega,r,s)$ define a square score by the following independent experiment:
* Sample $l$ uniform in $[c]$. At $\omega U_{t^{-1}}$ look for the match $r'$ of column $s$ by colour $l$. At $\omega V_t$ look for the match $s'$ of row $r$ by the same colour. Undefined matches give zero.
* If both are defined, the score is
$$
                  f(\omega,r,s)
                  f(\omega U_{t^{-1}}V_t,r',s').
                                                                    \tag{3}
$$

With this score in place of $q_{\mu_i}$ the conclusion of finite action cap still holds, with constants depending also on $C$. Rows on the full space depend on $\omega,r$, are $V$-invariant in $\omega$ and ignore $s$. Columns depend on $\omega,s$, are $U$-invariant in $\omega$ and ignore $r$. Use these definitions throughout §2 of the finite proof, including at the first restriction. After adjoining the step, adjoin also the independent uniform colour $l$, with trivial actions. The original tables depend only on the original outer space. The former coordinates of the point, including any earlier extra steps and colours, are transformed by the specified actions. Thus (3) still has the same integral after every enlargement. Below are all the changes needed in the estimates.

Take $\tau=\eta^3/(10000 C^2)$ and keep the other parameter choices. When testing (3) of the finite proof allow the new independent colour on each proposed extension. For the chosen row $X$ replace the row average there by
$$
      b_i(\omega)=\mathbb E_{t\sim\mu_i,\ r'}X(\omega U_t,r').
$$
The row average argument applies to the single outer function $\mathbb E_{r'}X(\omega,r')\in[0,1]$ verbatim. It gives (5) there and the same weight $w=(b_i+\lambda)^{-1}$.

With $H=f X Y$ define the two tests
$$
     P=H(\omega U_{t^{-1}},r',s),\qquad R'=H(\omega V_t,r,s')
$$
with value zero at a missing partner for that test. Use **only its own** matching for each test. These are a column and a row on the extension. For the first, the point $\omega U_{t^{-1}}$ and the internal column $s$ do not change under simultaneous $U_h$ on the old variables and $t\mapsto th$ on the new step. Thus the matching lookup is unchanged. The other test uses $V_h$ and $t\mapsto h^{-1}t$. We have $P R'\le XY$ pointwise.

For each label define an outer function
$$
       h_l(\omega)=\frac1b\sum_{(u,v)\text{ of colour }l\text{ at }\omega}
                                      H(\omega,u,v).
$$
Since $r,s$ are independent,
$$
  \mathbb E_{r,s} P R'= h_l(\omega U_{t^{-1}}) h_l(\omega V_t),
              \qquad
  \mathbb E_{\omega,l} h_l(\omega)=\frac b c\,\mathbb E H.
$$
This gives the first change of base and the independent difference calculation in §4 of the finite proof with $h_l$ and the **same** $l$ at both ends. Cauchy over $\omega,l$ with the same weight gives
$$
        T=\mathbb E wP R'\ge
          \frac{(\eta x/(4C)-2\kappa)^2}{\mathbb E b_i+\lambda}
                         -5\kappa/\lambda^2
                      \ge\eta^2 x/(100 C^2),                     \tag{4}
$$
where $x=\mathbb E X$ as there. This computation needs only lower bounds on the retained $H$ mass.

To exchange crosses change
$$
     (\omega,r,s,t,l)\longmapsto
          (\omega U_{t^{-1}}V_t,r',s',t^{-1},l).
$$
On the valid domain this is an involution exchanging the two matchings and their $H$ readings. The old row and column are recovered by uniqueness. More explicitly for fixed $\omega,t,l$ the internal change is a bijection from the valid pairs to the valid pairs at the transformed point. Thus the only cost in exchanging the weighted integrals is the same base variation and change of weight as before. The integral of $w P R'$ times both crosses is at most $\xi/\lambda$ directly by (3) under the small count hypothesis. This proves the second inequality of (6) in the finite proof.

For the approximation error, at fixed $\omega,r,s,t$ the possible $r'$ as $l$ varies are distinct when defined. Hence
$$
      \mathbb E_{t,l} P R'\le
          X(\omega,r)\frac b c\,b_j(\omega)
                 \le X(\omega,r)b_j(\omega).
$$
This is exactly the estimate needed for $w P R'|p-p'|$. The weak test uses $P$ and $\lambda wR'$. Thus the final contradiction is $\eta^3 x/(400C^2)\le4\tau x$. This proves the extension.

## 3. Application

Index the actual label fibre over each group element by a subset of $[c]$ with $c=\lceil C_0 b\rceil$, so $C=C_0+1$ suffices. The colour of a retained cell is its index in that fibre. Use $\Omega=G^2$ with the separate right translations. For a base point $(x,y)$ the two matching lookups lie above
$$
                         (xt^{-1},y),\qquad(x,yt).
$$
Their base labels coincide since $xt^{-1}y^{-1}=x(yt)^{-1}$. The actual label is therefore the same. With independent uniform $x,y,t$ the probability of (3) is exactly
$$
                              \frac{Q_F}{m^3 b^2 c},             \tag{5}
$$
where $Q_F$ is the ordered count on the retained table. Indeed the ordered pair recovers $x,y,t$ from its two outer locations, the internal row and column of the initial cross and the common label index. This holds also for a repeated end.

Apply [adaptive cap §§2–5](adaptive-cap.md) with the score (3), restricting or translating the list of internal tables along with the mark. On the subgroup generated by each restricted list the outer translations on both axes carry the two score lookups and both crosses to the corresponding original lookups and crosses. Internal coordinates and colour names are kept. Uniform internal averaging is included in each test of excess, and the row and column restrictions use their actual internal arguments. The terminal independent difference bound is now §2 above. Every step comparison in the compression is a domination of the **starting outer point law**, with the step and internal sampling rule held fixed. No use was made there of the fourfold product except nonnegativity. Finally the private index and the two independent left translations give the uniform outer law in (5). This proves (2).

## 4. Unequal fibres and no label bound

Let the three original part sizes be $O(N)$, with $N\to\infty$ and $Q=o(N^3)$. Measure the error in the unnormalized version of (2) in units $N^2$. No bound on label multiplicities is necessary, and the two input hypotheses can be replaced by uniform absolute continuity of the input measures on $G$. For the row map, this means
$$
     \lim_{L\to\infty}\limsup_{N\to\infty}
       \frac1N\sum_{x:\,|\alpha^{-1}x|>L N/m}|\alpha^{-1}x|=0 ,
$$
and similarly for columns. This is equivalent to negligible input mass over all sequences of sets of $o(m)$ group elements.

Indeed if $N/m$ tends to zero then the input supports have $o(m)$ elements so both part sizes are $o(N)$. Otherwise pass to a subsequence where $N/m$ is bounded below. Fix a large $L$, omit the heavy inputs and take $b=\lceil L N/m\rceil$. For the retained inputs, discard the base labels with more than $D b$ actual labels each. There are $O(N/(Db))$ such base labels, and each occurs at only $m$ base positions. The cost is $O(m b^2 N/(Db))=O_L(N^2/D)$. Apply (2) with the remaining labels, excluding padding in both restrictions. The two successive losses vanish by sending $D$ and then $L$ to infinity after the sequence limit. This proves the claim.

## 5. Checks

[Finite checker](code/check_codex_lifted_action_cap.py) tests (3) and (5) with base $S_3$, internal sizes one through six, unequal label capacities, independent isotopes and deletions. On 72 instances the direct and sampled totals agreed at 524420 successes. There were 701500 valid exchanges, 795380 missing pairs and 77760 factorizations of the two end counts. In the first test draft the two inverse lookups used the original endpoints in the wrong order. The corrected test uses the column lookup in $(x,yt)$ and row lookup in $(xt^{-1},y)$ from the opposite cross, as required by the involution in §2.
