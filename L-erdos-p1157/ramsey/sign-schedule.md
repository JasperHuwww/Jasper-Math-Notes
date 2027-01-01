# Which sign schedules give the uniform Latin comparison?

[Provisional hand proof. The upper construction and discrepancy equivalence are elementary given the local counts. The minimum transfer uses the earlier structural reduction.]

Keep the three-tag Steiner systems over $V^*=\mathbb F_2^d\setminus\{0\}$, $n=|V^*|$, $N=3n$. Fix a physical numbering of each fibre. On each base line $L$ specify a sign triple $\sigma$ up to common negation, and in $\mathbb F_3$ take the table
$$
                       \sum_{x\in L}\sigma_x t_x=b_L .
$$
Here $b_L$ is a uniform independent shift on each line. Even for a deterministic schedule of signs this is the random cyclic relabelling of a designated part, with uniform single images. We can also choose signs randomly, independently across lines, and then choose the shifts. For distinct points write $\mu_{xy}=\mathbb E(\sigma_x\sigma_y)$ on their line. In a deterministic schedule the expectation is redundant. A deterministic change of numberings multiplies $\mu_{xy}$ by two vertex signs, which will not change either discrepancy below.

## 1. Statement

Take the supremum over all real functions bounded in absolute value by one, and use uniform ordered distinct nonzero pairs. Put
$$
 R(p,q,t)=\mathbb E_{x,y}\mu_{xy}p(x)q(y)t(x+y),\qquad
 \Delta=\sup_{p,q,t}|R(p,q,t)|,\qquad
 \Delta_2=\sup_{p,q}|R(p,q,1)|.
$$
Let $\mathcal E$ be the supremum of the absolute difference in **expected local nonsails per line**, averaged over the lines, between this model and independent uniform Latin tables. The supremum ranges over all aligned exact four-colour rules of [four-palette §§1,8](four-palette.md), including the intrafibre colours. We obtain
$$
                   \tfrac32\Delta\le\mathcal E\le24\Delta .         \tag{1}
$$
In the lower direction common charts, identity matrices and a single intrafibre colour suffice.

If $\Delta=o(1)$, the limiting minimum of unordered monochromatic seven-point nonsails over all four-colourings is still $(3+C_\infty)/108$ in $N^2$ units with high probability. The sharp value $19/504$ at the limiting sail minimum also persists, subject to the same stability input as [fibre nonsails §5](fibre-nonsails.md). These assertions include any fixed schedule sequence satisfying the test. The necessity in (1) is for simultaneous price comparison, without asserting necessity for either extremal value.

**Separation.** There exist fixed schedules with $\Delta_2=o(1)$ for which, with high probability under the shifts,
$$
                       \min B/N^2\le 1/36+o(1).
$$
This is strictly below the lower bound $2531/72000$ in [ownership centres (1)](ownership-centres.md) for the uniform Latin law. In particular ordinary cut discrepancy does not suffice even to recover the minimum.

## 2. Emitting the third-point test from the count

For colour $i$ let $a_i(x)$ be the indicator of its intrafibre block and $s_i(x)$ the sign of its chart at $x$. Put $m_i(L)=\sum_{x\in L}a_i(x)$. Write $g_i$ for the omission and $e_i(L)=\sum_{x\in L}g_i(x)$ in the binary two-dimensional letter group. Set
$$
       w_i(L)=\frac{4\,1_{e_i(L)=0}-1}{6}
          =\frac16\sum_{\lambda\ne0}\ \prod_{x\in L}
                                      (-1)^{\lambda g_i(x)} .
$$
By [fibre nonsails §2](fibre-nonsails.md), a specified single has cost $1/2$ plus $w_i(L)$ times the sum of the three pair signs in this colour's chart. A specified equal-colour pair has cost $1/2$ or $5/6$ according as the letter is zero or nonzero, plus $w_i(L)$ times its own pair sign. Indeed the constant-sign indicator equals one quarter of one plus the three pair signs. The expected difference from uniform on $L$ is therefore
$$
    \sum_{\{x,y\}\subset L}\mu_{xy}\sum_i s_i(x)s_i(y) w_i(L)
                       [m_i(L)+a_i(x)a_i(y)].                     \tag{2}
$$
Averaging a sum over three unordered pairs gives three times the ordered-pair average. Expand $m_i$ into three terms. Every resulting term has the form tested by $\Delta$, giving the upper constant $3\cdot4\cdot3\cdot4/6=24$.

Conversely, make all intrafibre blocks colour zero, take common charts of arbitrary signs $s(x)$, and choose $g_i=f+i$ with $f$ taking values zero and one fixed nonzero letter. Let $t(x)=1$ at zero values of $f$ and $-1$ elsewhere. Formula (2) averaged over lines becomes
$$
                 2R(s,s,1)+4R(st,st,t).
$$
Taking $t=1$ gives $|R(s,s,1)|\le\mathcal E/6$. Hence $|R(p,p,t)|\le\mathcal E/3$ for arbitrary signs $p,t$ by setting $s=pt$. Extend to real tests bounded by one by independent rounding, since no diagonal $x=y$ is sampled and the third test can be rounded independently. Symmetry and polarization using $(p+q)/2,(p-q)/2$ give $|R(p,q,t)|\le2\mathcal E/3$.

For the transfer under $\Delta=o(1)$, each fixed specification has a sum of $n(n-1)/6$ independent bounded line contributions. The union bound over $\exp(O(n))$ specifications gives simultaneous $o(N^2)$ error. If the signs are sampled, condition on them for the separate structural reduction by uniform single images. Only the local bound for the approximating rules uses (1) and the concentration just described. The original intrafibre colours are retained. The upper rules with common charts have no transversal-only nonsails by the injective label argument. This proves the transfer by [pair ownership §1](pair-ownership.md) and fibre nonsails §§3,5. In particular the comparison only needs an error of order $o(1)$ in the normalized test.

There are deterministic schedules with $\Delta=o(1)$. Choose uniform sign patterns independently. For each of the $2^{3n}$ triples of sign tests the centered sum is a sum of independent bounded line contributions. Bounded differences and the union bound give the result, since the supremum is attained at signs. One may then fix the schedule before choosing any shifts.

## 3. A schedule fooling every ordinary cut

Independently at each point take two independent fair bits $(a(x),f(x))$. Use the same binary digit inside the two-bit letter group for each, allowing only zero and a fixed nonzero letter. Use $a$ for the intrafibre colour, common physical charts, and $g_i=f+i$ for the omissions. This is a genuine four-colouring rule. Its owner is the binary sum of the three offsets, uniform even conditional on the three intrafibre colours.

Given all point data, choose sign patterns independently on different lines. A mixed sign pattern has a unique exceptional position. The following table specifies the probabilities and the resulting expected local costs under uniform shifts.

| Intrafibre colours | Owner | Sign law | Cost |
|---|---|---|---:|
| $c,c,c$ | $c$ | Mixed, uniform exceptional position | $1$ |
| $c,c,c$ | Other | Constant | $2$ |
| $c,c,d$ | $c$ | Mixed, uniform exceptional position among the two $c$ roles | $2/3$ |
| $c,c,d$ | $d$ | Constant with probability $1/3$, exceptional at $d$ with probability $1/3$, and exceptional at each $c$ role with probability $1/6$ | $7/3$ |

In the last row the costs of the three alternatives are $8/3,2,7/3$. The [exact check](check_sign_schedule.py) uses the four-block enumeration for all 96 prices and the 64 point-type triples. The mean local cost is
$$
          \tfrac14(1+2)/2+\tfrac34(2/3+7/3)/2=3/2 .
$$
Changing one point type affects only $O(n)$ lines and each independent sign draw affects one line. Thus the average shift-expected cost concentrates around $3/2$ by bounded differences, using independent random seeds for the sign draws.

For each pair the sign product has mean zero conditional on the two endpoint types. Indeed at unequal endpoint colours either choice of the repeated colour gives mean zero from the two mixed-colour rows of the table. At equal colours, the third colour repeats them with probability $1/2$. In that case the equally likely owner choices give pair means $-1/3,1$. In the other case the pair means are $-1,1/3$. The total is zero. This uses the fresh third offset bit in both cases.

To prove the cut assertion, write $W_{xy}$ for the sampled pair sign, zero on the diagonal. In the average of $W_{xy}W_{xy'}W_{x'y}W_{x'y'}$ over four independent points, all four points and their four indicated sums are distinct nonzero with probability $1-O(1/n)$. This follows by the union bound on collisions between eight distinct nonzero binary linear forms. For such indices, condition on the four endpoint types. The four remaining point types and the line seeds are independent, so the conditional expectation is zero. Hence the expected four-corner product average is $O(1/n)$. The average is nonnegative and bounds the fourth power of the cut discrepancy with the full denominator by two applications of Cauchy. The distinct-pair denominator changes this estimate by a factor tending to one. Thus $\Delta_2=o(1)$ in probability for the sampled schedule viewed as fixed.

Choose realizations satisfying both conclusions. Keep the point data as a witness colouring and fix the signs permanently. Randomize **only the independent shifts** now. The actual local cost concentrates at $3/2+o(1)$ per line. There are no other nonsails for this rule. Dividing by 54 proves $1/36$. The prescribed schedule can also be viewed as an initial choice of Latin tables followed by cyclic relabellings on one designated part of each line. It need not have uniform permutations on that part.

## 4. Even a uniform permutation on any prescribed part

The separation still holds under the stronger one-part randomness, including an adversarial choice of the designated roles **before** the schedule is constructed. For every sequence of such choices there are prescribed tables for which $\Delta_2=o(1)$ and with high probability
$$
                          \min B/N^2\le 11/324+o(1).
$$
Here $\mu$ uses the mean after the uniform relabelling. If the roles can be chosen along with the tables the upper bound improves to $5/162+o(1)$.

Take the same independent point types as in §3. Every line has a repeated intrafibre colour $c$. On the two nondesignated parts fix the pair sign to be negative if $c$ is the owner, positive otherwise. Choose any initial signs realizing this. A uniform permutation of the designated part preserves exactly this pair sign and gives a fair sign for that part, with a uniform independent shift. Thus the two other entries of $\mu$ on the line are zero.

Even conditional on the three colours and on both endpoint offsets, the third offset is fair, so the surviving pair sign has mean zero. The same fourth-moment argument for $\mu$ applies to any fixed choice of designated parts. It also works if the part depends only on the three intrafibre colours of that line.

| Line type | Two nondesignated colours | Owner $c$ | Other owner |
|---|---|---:|---:|
| $c,c,c$ | Equal | $1$ | $10/3$ |
| $c,c,d$ | Equal | $2/3$ | $7/3$ |
| $c,c,d$ | Unequal | $7/6$ | $5/2$ |

These costs follow either from (2) or from [direct local counts](check_sign_schedule.py). For a predetermined part the row probabilities are $1/4,1/4,1/2$. Each owner column has conditional probability $1/2$, yielding $11/6$ per line. If we may designate the singleton on $c,c,d$ lines, the row probabilities are $1/4,3/4,0$ and the mean is $5/3$. Fix the types at a realization with small discrepancy and cost close to the mean, possible by the same concentration argument. Now expose the independent uniform permutations on the designated parts. The normalized costs concentrate at the stated upper bounds. Both are below $2531/72000$. This construction specifies the initial tables using the designated roles. No assertion for unknown initial tables is used.
