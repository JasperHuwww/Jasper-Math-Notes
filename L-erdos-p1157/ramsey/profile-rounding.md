# Rounding common binary profiles on smaller rectangles

**Update.** [Active six-cycles](active-six-cycles.md) supersedes the rectangular application. The last section below records the comparison and scope.

[JOINT PROOF, provisional hand proof] This extends [sampled predictions (1)](sampled-predictions.md) to two arbitrary label sets of prescribed positive densities. The same constant as there works down to one quarter on **both** sides. The qualitative exclusion, even on arbitrary dense directed selectors, already follows from [moving glue §2](moving-glue.md). Here the result for rectangles has a finite formula via the four-letter density Hales–Jewett number. The new input is the following estimate with a bounded number of binary profiles. It does not require the projection of the marked cells to be uniform.

## 1. Common bits in a marked projection

In the half regime and notation of [two-class loss §1](two-class-loss.md), fix a power of two $K\ge4$ and $B\subset Y$ of density $\beta\ge 1/K$. On cells with label in $B$ give each cell mass $2/(n|B|)$, denoting this measure by $\mu$. It has mass $1+o(1)$ and marginals on $X,Z$ uniform to $o(1)$ in total variation by the cuts of $F,H$. For all $S\subset X,T\subset Z$,
$$
            \mu(S\times T)\le |S||T|/(\beta n^2)+o(1).          \tag{1}
$$
This follows by domination by the full projection $G$, Latin uniqueness and the cut of $G$. No lower bound is used.

Consider an arbitrary list of pairs of bits $(A_j(x),B_j(z))$ with $\mu(A_j\ne B_j)\le\xi$ for every $j$, with $\xi>0$ fixed. Use the maximum of the two uniform Hamming distances on pairs. Then the list has a cover by at most $2^K$ balls with centres in the list and radius
$$
                       (2K+2)(2^K+1)\xi.                        \tag{2}
$$
For a finite-error version let each marginal discrepancy on any subset be at most $a$, and the additive error in (1) at most $b$. On replacing (2) by
$$
 (2K+1)m\xi+(4K+1)a+2K\,2^m b,\qquad m=2^K+1,                  \tag{3}
$$
the claim holds exactly. The number of tests on the original list is unrestricted.

**Proof.** Select $m$ pairs supposedly separated by more than (3), and collect the $m$ bits at each vertex into a word. The total off-diagonal mass $D$ between different words is at most $m\xi$. For a word $w$ write $x_w,z_w$ for its frequencies. Call a word heavy if $x_w>(1-1/(2K))\beta$. There are at most $K$ heavy words since the threshold is at least $1/(K+1)$. Write $X_0,Z_0$ for the sets of light words on the respective sides, with frequencies $x_0,z_0$ in total. By (1),
$$
       z_0-a-D\le\sum_{w\ {\rm light}}\mu(X_w\times Z_w)
                     \le(1-1/(2K))z_0+2^m b .
$$
Thus $z_0\le 2K(D+a+2^m b)$ and $x_0\le z_0+D+2a$. Among the $m$ coordinates two agree on every heavy word. Those two bits therefore differ on at most $x_0,z_0$ of the two respective sets, proving the contradiction. A maximal separated list supplies the cover. For (2) take large orders with $K,\xi$ fixed. This proof only applies (1) to the words of a bounded sublist. It does not exchange an unbounded sum of cut errors with a limit.

One cannot expect just one pair of opposite profiles in general. For example take $K$ equal blocks on each side with the uniform product inside each corresponding pair and mass $1/K$ per block pair. Then (1) holds at $\beta=1/K$ with no error. All $2^K$ assignments of one bit per block have zero discrepancy and pairwise distances at least $1/K$. This witnesses sharpness for the marginal and domination hypotheses alone. No host construction is asserted.

## 2. Rectangular loss with explicit parameters

Let $u\ge0$ be a fixed integer and put
$$
 K=4\cdot2^u,\quad P=7u+K-4,\quad
      \alpha=2^{-600-3P}.
$$
Use $\eta_*,c_*$ from [sampled predictions §7](sampled-predictions.md) at this $\alpha$ and set
$$
 \theta=\min(2^{-400},\eta_*/8,\alpha c_*/16),\qquad
 \epsilon=2^{-160-P}\theta,\qquad \delta_K=2^{-160}\epsilon.
$$
Assume $N=o(n^3)$ at half density. For **any** two sets $B,L\subset Y$ with $|B|,|L|\ge n/K$, use the clipped skew bias $d$ and let $\delta=\mathbb E_{B\times L}(1-d_{bs}^2)$. Then
$$
                  \boxed{\quad\liminf_n\delta\ge\delta_K.\quad}  \tag{4}
$$
Overlap and varying sets are allowed. The reversal of $B\times L$ uses the negative transpose for the prediction matrix, also on ties where either sign is admissible. It need not agree with an independently fixed choice at zero. This argument uses no assumption on either centre count.

## 3. Spectral estimates and grouping

Suppose along a subsequence $\limsup\delta\le\delta_K$. In [two-class loss (4)](two-class-loss.md) replace the coefficient 8 by $8\cdot 2^{u/2}$ using $2/\sqrt\beta\le4\cdot2^{u/2}$ and likewise in reverse. The coefficient 32 in its (1) becomes $32\cdot 2^{u/2}$. All cut errors remain $o(1)$ for fixed $K$. With $r$ the median rank of $h_L$, set
$$
 k=\lfloor(r-1)/2^{80+2u}\rfloor,\quad
 l=\lfloor k/2^{40+u}\rfloor,\quad
 h_0=121+3u,\qquad \kappa=2^{-72-2u}.
$$
We still have $r\to\infty$ and the estimates of sampled predictions §2,
$$
       p_{f_B}(k),p_{h_B}(k)<2^{-13},\qquad p_R(l)<2^{-12}.
$$
Indeed the two factors $2^{u/2}$ cancel against the respective ratios. The residuals at these ranks have squared operator norms at most $2^{h_0}/r$ for large orders. Use the same good columns and the same weight $W$ as there, with the new $\kappa$. The lower mean bound $2^{-13}/r$ still holds since $\kappa^2 2^{h_0}\le2^{-23}$. The row bound is $2^{h_0}/r$, also for the unrestricted squared residual correlations.

Take candidates at row mean at least $2^{-14}/r$. They have relative density at least $2^{-14-h_0}$ in $L$, and each projective $1/5$-ball of good $R$ columns about one of them has relative size at most $2^{h_0+2}/r$. Thus there are at least $2^{-16-2h_0}r$ mutually separated candidates. At each centre $s$ consider all $j$ in its $W$ support. Write $c_j=R(:,j)$ and use $u_j=f_L(:,j),v_j=h_L(:,j)$ as in sampled predictions. By [two-class rank (5)](two-class-rank.md),
$$
            \operatorname{dist}(c_j,\sigma_j c_s)
                          \le5\epsilon/\kappa,\qquad \sigma_j\in\{\pm1\}.
$$
Only the two cut estimates preceding the half-size restriction in that note are used. In either fixed $\sigma_j$ class consider the paired signs
$$
        A_j(x)=u_s(x)u_j(x),\qquad B_j(z)=\sigma_j v_s(z)v_j(z).
$$
Their mismatch on the marked cells has mass at most $2\epsilon+5\epsilon/\kappa+o(1)\le8\epsilon/\kappa$ by the two good predictions and the nearly constant product of $c$ columns. The use of the uniform label distance here is justified by the $B$ marginal of $\mu$, uniform to $o(1)$ by the degree estimates.

Apply (2) with $\xi=8\epsilon/\kappa$. It gives radius below $\theta/4$ since $2K+2\le 2^{4+u}$ and $2^K+1\le 2^{K+1}$. On one fixed sign class, distances of these pairs are exactly the maximum of the two distances between the original $u_j,v_j$. Assign each label to one covering ball. We get at most $2^{K+1}$ bins in total. In each bin the ordinary $u,v,c$ diameters are all at most $\theta$, using $10\epsilon/\kappa$ for $c$. The $c$ vectors of bins from distinct centres have projective distance greater than $1/5-10\epsilon/\kappa>1/8$, so there is no overlap between their supports.

## 4. Counting the retained positions

Each candidate has at least $2^{-14}|L|/r$ neighbours, so in a largest bin keep exactly $\lceil 2^{-q}n/r\rceil$ labels, where $q=17+u+K$. The number of bins used is at most $2^q r$. By the candidate packing in §3 the proportion in their union $L_0$ among **all** labels is at least
$$
          2^{-A},\qquad A=16+2h_0+q=279+P.
$$
Now use [sampled predictions §§4–6](sampled-predictions.md) with these classes and one representative from each. The density of the position set $D$ of its (7) satisfies
$$
 |D|/n^2\ge 2^{-A}(1/2-2/256-\theta)-2^{-322-P}-o(1)>2^{-A-3}.
$$
The second loss uses the prediction in reverse, paid on the full table. It follows from $\delta_K/(4\theta)=2^{-322-P}$ even when $B,L$ have nonempty intersection.

Sample $\lfloor 2^{-h_0-9}r\rfloor$ rows and that many symbols, independently with replacement. Each retained endpoint has at most $2^{h_0+2}n/r$ neighbours within $1/5$ among retained endpoints on the same side. The two sides together cost conditional survival probability at most $2\cdot 2^{-7}$. Compress and pad to $M=2^q r$ as before. Expected occupied density is at least
$$
            2^{-A-4-2(h_0+10+q)}=2^{-587-15u-3(K-4)}>2\alpha.
$$
With probability at least $\alpha$ the intercalate lemma applies. Its expected count is at least $\alpha c_* M^3$. By the first-symbol charge in sampled predictions §6 it is at most $(2\theta+o(1))M^3$. This is a contradiction, proving (4).

**Scope.** For $u=0$ the same $\delta_*$ as in sampled predictions works. Every such rectangle therefore has relative mass at least $\delta_K/2-o(1)$ where $1-d_{bs}^2\ge\delta_K/2$, by boundedness. This is a conclusion about pairs with imperfect predictions, without identifying their centre signs. It does not give a bound for an arbitrary graph of pairs of the same density. All parameters are fixed before the limit in $n$.


## 5. Checks and scope correction

[DATA] [Binary profile checks](check_profile_rounding.py) passed on 1,358 cases including 62 where the finite bound was below one with a positive gap, 76,841 pairs of coincident coordinates on the heavy words, three extremal block examples, and fifteen dyadic parameter comparisons. The rectangular application of §§2–4 is superseded by [active six-cycles](active-six-cycles.md), which also records the earlier consequence of weighted glue. The binary covering lemma of §1 is a separate finite result.

