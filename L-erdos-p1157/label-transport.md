# An explicit off-diagonal prediction loss by transporting a random evaluation

[PROOF, provisional hand proof] This quantifies two cases of [predicted labels](predicted-labels.md). See the related moving-label argument in [intercalate cube §4](intercalate-cube.md) and the separate strict upper bound and lower construction of [Ramsey, ambient injective §§2–6](ramsey/ambient-injective.md). The approach here compares two distributions of fitted labels via a reversed three-letter word. No permutation assumption on the predictor is needed.

## 1. Two finite bounds

Use $n$ rows $X$, columns $Y$, labels $Z$, with $n\ge2$. Let $H_s:X\to Y$ denote the matching for $s$ in a partial Latin table $D$, extended arbitrarily to a permutation between the two parts. When testing a prediction at row $z$ with matched label $a$ and start label $s$, require
$$
                      H_a H_s^{-1}H_a(z)=H_{\phi(s)}(z)             \tag{1}
$$
with all four calls **actual**. The predictor $\phi:Z\to Z$ has no fixed points. With $a,s,z$ independent uniform this has success probability at most $12/13$ in every **full** Latin table. In particular the row maximum in [predicted labels (2)](predicted-labels.md) is at most $12/13$ there, without any sparsity or limiting hypothesis.

For a second bound suppose $D=T\setminus E$ for a partial Latin table $T$ with mark of density tending to half and $o(n^3)$ wholly marked matched squares at $Z$. Here $E$ denotes the mark. Then uniformly in the predictor the probability in (1) is at most
$$
                               1/4-1/600+o(1).                    \tag{2}
$$
This strengthens §2 of predicted labels for a single sparse pivot equal to the axis of prediction. We will give the proof with explicit allowances for incomplete matchings.

## 2. Two words and their distance

Give labels any law $w$. Write $e$ for the failure probability in (1) at independent $a,s$ of law $w$ and uniform input in $X$, including any unavailable call. Write $d$ for normalized Hamming distance of permutations. In particular
$$
            \mathbb E_{a,s}d(H_a H_s^{-1}H_a,H_{\phi(s)})\le e.
$$
Distances are unchanged by inversion or common multipliers on either side. Use independent $b,o,c$ of law $w$ and set
$$
           R=H_b H_o^{-1}H_c,\qquad
           F=H_{\phi(c)}H_{\phi(o)}^{-1}H_{\phi(b)}.
$$
Then
$$
                            \mathbb E d(R,F)\le5e .                \tag{3}
$$
Normalize $P_j=H_j H_o^{-1}$, so $P_o=1$ and $R H_o^{-1}=P_b P_c$. The successive replacements for $F H_o^{-1}$ cost at most $3e$ in total mean:
$$
 P_{\phi(c)} P_{\phi(o)}^{-1}P_{\phi(b)}
   \ \simeq\ (P_bP_c^{-1}P_b)(P_b^2)^{-1}(P_cP_b^{-1}P_c)
   =P_b(P_c^{-1}P_b^{-1}P_c)P_b^{-1}P_c .
$$
The pairs of labels used are $(b,c),(b,o),(c,b)$. Replace the bracket by $P_b$ at cost at most $2e$, since
$$
   d(P_c^{-1}P_b^{-1}P_c,P_b)
     =d(P_bP_c^{-1}P_b,P_c^{-1})
     \le d(P_bP_c^{-1}P_b,P_{\phi(c)})+
                        d(P_{\phi(c)},P_oP_c^{-1}P_o) .
$$
For the equality multiply on the left by $P_c$, on the right by $P_b^{-1}$, and invert. This uses $(b,c),(o,c)$. These are marginal cost statements, allowing repeated use of a pair. This proves (3).

## 3. Fitting the labels

Draw $x\in Y$ uniformly and independently of $b,o,c$. When the cell $(R^{-1}x,x)$ belongs to $D$, write $d_x$ for its actual label. Let $\alpha$ be the fraction of $x$ with this label defined at the given $b,o,c$. Draw $a$ independently of law $w$ and set $y=H_a^{-1}x\in X$. Consider the event
$$
       d_x\text{ exists},\qquad (y,Fy)\in D
             \text{ with actual label }\phi(d_x).                 \tag{4}
$$
First suppose $x,y$ were independently uniform at fixed $b,o,c$. Then (4) has probability at most
$$
                         \alpha/2+d(R,F)/2.                       \tag{5}
$$
For $\alpha>0$ let $q$ be the conditional law of $d_x$ given existence, and $p$ the largest atom of the pushforward $\phi_*q$, say at $r$. If $p\le1/2$ we are done. Otherwise $q(r)\le1-p$ by the absence of fixed points. For uniform $y$ the mass of label $r$ at $(y,Fy)$ is at most $\alpha q(r)+h\le 1-p+h$ where $h=d(R,F)$, since $x=Ry$ is a uniform reindexing. All other atoms of $\phi_*q$ are at most $1-p$. Hence the conditional success given existence is at most
$$
         1-p+(2p-1)(1-p+h)
               =1/2+2(p-1/2)(h-(p-1/2))\le1/2+h^2/2 .
$$
This proves (5).

For the actual coupling, the following calculation gives a lower bound. On a defined input,
$$
  H_a R^{-1}x
       =H_a H_{d_x}^{-1}x
          \ \simeq\ H_{\phi(d_x)}H_a^{-1}x .                      \tag{6}
$$
The test here is (1) for $(a,d_x)$ at $y$, requiring all calls actual. The other evaluation is
$$
 H_a H_c^{-1}H_o H_b^{-1}x
    \ \simeq\ H_{\phi(c)}H_a^{-1}H_o H_b^{-1}x
    \ \simeq\ H_{\phi(c)}H_{\phi(o)}^{-1}H_a H_b^{-1}x
    \ \simeq\ F H_a^{-1}x.                                       \tag{7}
$$
Each swap in (7) costs at most $e$. Drop the existence restriction and use that $x$ is uniform even after fixing all four labels. Each suffix is a permutation. If (6) and (7) pass, the right side of (6) is actual and (4) holds.

For a full table take $w$ uniform. Then $\alpha=1$, $x,y$ are independent uniform given $b,o,c$ by Latin uniqueness, and $d_x$ is uniform given $x$ before choosing $a$. Indeed $R^{-1}x$ is uniform even after fixing $x,b,o$. Thus (6) costs exactly $e$ since $x$ and $d_x$ are independent and $y=H_a^{-1}x$. Combining the bounds gives $1-4e\le1/2+5e/2$, or $e\ge1/13$.

## 4. Weights for a near-saturating complement

For (2) put $d_s=|\operatorname{dom}_D H_s|/n$, $\rho=\mathbb E_s d_s$, $z_2=\mathbb E_s d_s^2$ with uniform labels in these definitions. Let $R_0$ denote the uniform-label success probability in (1), and write $\delta=1/4-R_0$ and $\gamma=1/2-z_2$. The available shadow $U=1-1_{E_{XY}}$ has normalized cut discrepancy $o(1)$ from $1/2$ by [half cap §1](half-cap.md). For fixed matched label $a$ the start position is in a rectangle of side fractions $d_a,d_a$, and must lie in $U$. Thus
$$
     R_0\le z_2/2+o(1),\qquad
     1/2-2\delta-o(1)\le z_2\le\rho\le1/2+o(1).
$$
We can pass to limits of the scalar quantities and allow $o(1)$ throughout. Assume $\delta\le1/600$ in the limit. Use $w_s=d_s/(\rho n)$. The weighted error satisfies
$$
                         e\le (\delta+2\gamma)/\rho^2+o(1).        \tag{8}
$$
Indeed, inserting $d_a d_s$ into the uniform numerator costs at most $2\mathbb E_s d_s(1-d_s)=2(\rho-z_2)$, since success for either fixed label has fraction at most its domain size in probability units. For $s$ this uses the permutation $H_a$ at uniform input, and for $a$ it uses the first application of $H_a$. Now divide by $\rho^2$ and use $\rho^2\le1/4+o(1)$.

Use ordinary transition matrices $W=\sum_s w_s H_s$ with row input, so $W$ is doubly stochastic, and $V=2U/n$. For matrix differences write $\|J\|_*=\sum_{x,y}|J(x,y)|/n$. Then
$$
          \|W-V\|_*\le4\gamma+o(1),\qquad
          \|W^\top W-\mathbf U\|_*\le 8\gamma+o(1),                \tag{9}
$$
where $\mathbf U$ has entries $1/n$. For the first bound, the actual terms at cells of $D$ give a common submeasure up to $o(1)$ of mass at least $2z_2$. Indeed these entries of $W$ have contributions $d_s/(\rho n)$ and the corresponding entries of $V$ are $2/n$. The two total masses tend to one. For the second bound, $\|V^\top V-\mathbf U\|_*=o(1)$ by the cut hypothesis. To see it, replace the first factor by $\mathbf U$ at each fixed second column, testing by that bounded rescaled column and taking signs over the first column. Then use the column sums. Replacing the two factors by $W$ costs at most $2\|W-V\|_*+o(1)$ by stochasticity and row sums of $V$ tending to one in mean. In this last estimate the absolute row sums of $W-V$ are bounded by three. Interchanging the parts gives the same estimate for $WW^\top$.

## 5. Error accounting for partial tables

The joint law of $(x,R^{-1}x)$ differs from independent uniforms by at most $4\gamma+o(1)$ in total variation, since its conditional transition is $W^\top W W^\top$. Hence $\mathbb E\alpha\ge\rho-4\gamma-o(1)$. The failure of (6) on defined starts costs at most
$$
                    4\gamma+\rho e+\gamma+o(1).
$$
Indeed replace the pair by independent uniforms, still independent of $a$. Now the mass for a particular $d_x=s$ at fixed $x$ is at most $1/n$ and is zero unless $x$ is in the actual image of $H_s$. In the uniform sum over $s$ we may insert the weight $d_s$ at cost at most $\mathbb E_s d_s(1-d_s)\le\gamma+o(1)$. On dropping the image restriction we obtain $\rho e$, since $x$ is uniform and $y=H_a^{-1}x$. The three errors in (7) are unchanged.

For the upper bound on (4), given $b,o,c$ its test in $(x,y)$ is a sum of rectangles, disjoint in each part, indexed by the predicted and actual labels. The actual pair law is $W^\top/n$. Replacing by $V^\top/n$ costs at most $2\gamma+o(1)$ by the first part of (9) and the total masses. Replacing this by uniform costs $o(1)$ even for the full sum of rectangles. Assign independent fair signs to the names, give each side the sign of its name and use zero for an undefined name. The expected product is the test, so the signed cut bound applies. Thus (3) and (5) give
$$
 \mathbb E\alpha-(3+\rho)e-5\gamma
             \le \mathbb E\alpha/2+5e/2+2\gamma+o(1).
$$
It follows that $\rho\le 12e+18\gamma+o(1)$. But if $\delta\le1/600$ in the limit, then $\gamma\le 1/300$, $\rho\ge149/300$ and
$$
                 12\frac{5/600}{(149/300)^2}+18/300<149/300,
$$
contradicting (8). This proves (2).

In particular for the two copies of $K_4$ joined across a cut on the single selected axis, the other open matrix has row and column caps $1/2$ after negligible truncation by [ambient joins §§3–4](ambient-joins.md). Thus [predicted labels §3](predicted-labels.md) gives normalized count at most $1/8-1/1200+o(1)$ with the cut variables required distinct. This applies to the injective count too. The lower example $49/512$ in [Ramsey, ambient injective](ramsey/ambient-injective.md) leaves a gap.

## 6. The four costs form a rectangle

In the full-table case the bound $1/13$ for the error can be strengthened. For fixed $a$, test a cell $(u,v)$ of actual label $s$ by
$$
                  H_a H_s^{-1}v=H_{\phi(s)}H_a^{-1}v .
$$
The mean of this test over $a,u,v$ is $1-e$. The four tests in (6)–(7) occur at
$$
           (z,x),\quad (z,v),\quad (u,v),\quad (u,x),
     \qquad z=H_b^{-1}x,\quad v=H_o z,\quad u=H_c^{-1}v .
$$
These are the cells of a rectangle on independent uniform rows $z,u$ and columns $x,v$, since the three successive fresh labels are uniform. The second test is read by inverting the equality, at that very cell. Two applications of Cauchy and then averaging over $a$ show
$$
                (1-e)^4\le\Pr[(4)]\le(1+5e)/2 .                    \tag{10}
$$
In particular $e>2/25$ (one can keep the actual root). This strengthening is only used for full tables.

## 7. A sign bound

Take a full Latin table with arbitrary signs on the cells. For independent uniform labels $a,s$ and an input, let $\delta$ be the probability of nonreturn in the projected table, and $\eta$ the probability of a return with positive sign product, as in [intercalate cube §1](intercalate-cube.md). Write $\lambda=\delta+\eta$. We obtain the finite inequality
$$
          (1-\delta)^4+(1-\delta-2\eta)^4
                          \le 1+3\lambda-2\lambda^2.              \tag{11}
$$
In particular $\lambda>103/1000$. Indeed the left side is at least $2(1-\lambda)^4$ by convexity, and the inequality already fails at $103/1000$, with monotonicity below. This concerns the full signed table, with all denominators including repetitions.

Use the bit lift, as also in the Ramsey signed argument. A label $(s,h)$ sends $(i,t)$ to
$$
                  (H_s(i),t+h+f_s(i)),
$$
where $f_s(i)$ is the cell sign in additive bit notation. This is a full Latin table. Now let $H_a$ denote the **lifted** matching, let $Q$ toggle the bit on either part, and use the predictor $\phi(s,h)=(s,h+1)$. Thus $H_{\phi(a)}=QH_a=H_aQ$. Test (1) succeeds exactly at projected returns of negative parity. Projected returns of positive parity give the opposite output bit. Nonreturns give a different projected output. This follows by adding the four input offsets on the projected rectangle. In particular $e=\lambda$.

For the lower bound on (4), give each cell in §6 two scores at fixed $a$. The first is one for projected return and zero otherwise. The second is $+1$ for successful prediction, $-1$ for projected return of positive parity, and zero otherwise. If all four projected tests return, the discrepancy in (6)–(7) is the sum of the four error bits. This holds also for the inverse reading since every suffix and prefix commutes with the toggle. Half the sum of the two rectangle products is therefore a lower bound for the indicator in (4), including the case of any zero. Applying the rectangle inequality to each score separately, valid also for real signs, gives
$$
                 2\Pr[(4)]\ge (1-\delta)^4+(1-\delta-2\eta)^4.
$$

For the upper bound normalize on $Y$ by $P_i=H_iH_o^{-1}$ as in (3). The comparison of $R$ to $F$ now asks for $P_bP_c y=Q P_c P_b y$ at a uniform $y\in Y$. This follows if all three comparisons below hold at $y$:
$$
           P_bP_c y
          =Q P_bP_c^{-1}y
          =P_cP_b^{-1}y
          =Q P_cP_b y .                                           \tag{12}
$$
Their respective conditions are
$$
       (H_cH_o^{-1})^2 y=Q y,\quad
       (H_bH_c^{-1})^2 y=Q y,\quad
       (H_bH_o^{-1})^2 y=Q y .
$$
For the middle condition, apply $P_bP_c^{-1}$ to the proposed equality. All three are at the same $y$, and each condition is symmetric in its two labels by commutation with $Q$. At fixed $y$ put the bad-pair indicator on the label set, including loops. Its overall mean is $\lambda$, by the same lifted test in the column coordinates. For the three independent labels $b,o,c$ let $J$ count bad pairs with multiplicities. Then $1_{J\ge1}\le J-(2/3)\binom J2$. Each joint pair cost in $\mathbb E\binom J2$ is a mean square of a degree and is at least $\lambda^2$. Thus $\mathbb E d(R,F)\le3\lambda-2\lambda^2$. The upper bound from (5) now proves (11).

## 8. Consequence and checks

For the three probabilities $M_i$ of a monochromatic matched square in the original two-colouring, the argument of [intercalate cube §5](intercalate-cube.md) gives $\eta\le2\sum_i M_i$. Thus
$$
                 \sum_i M_i>(103/1000-\delta)/2 .
$$
This quantitative bound does not require the asymptotic removal argument. It can be weaker than the qualitative criterion in the range of small positive intercalate densities. The sign lift and comparison by three failures in (12) are also related to the independent Ramsey session's bit-lift calculation. The Cauchy and distribution comparisons here use the full rectangle and the simultaneous triangle on its fitted column.

[Checks](code/check_codex_label_transport.py) tested 16 ordinary full examples (including noninjective predictors), 17 bit lifts and 350 partial examples. There were 17,920 three-letter words and 2,512,984 rectangle samples. The checks compare both sides of the distance identity in (3), the conditional collision count with the coupled one, the four actual tests and the three square conditions in (12). The signed three-bit example in [Ramsey, ambient injective §2](ramsey/ambient-injective.md) gives $\delta=0$, $\eta=1/8$. The partial tests check the good-move and mixed-table counts of [predicted labels §1](predicted-labels.md). The limiting weighted replacements in §§4–5 are hand arguments.
