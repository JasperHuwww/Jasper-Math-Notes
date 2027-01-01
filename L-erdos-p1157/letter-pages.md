# A logarithmic estimate using just one pair of pages

[PROOF, provisional hand proof] Only nine physical slots are needed. We use the pin on a single letter from [letter pin](letter-pin.md) and control the smallest page masses separately. The second-moment input for the smallest pages comes from reading a punctured cube on two different axes.

## 1. Parameters and result

Use three $n$-sets with a partial Latin table $T$ of density $d$. Take
$$
 \Delta=(1/2-d)_+,\quad w=\max_X\mathbb E_x|d_x-1/2|,\quad
 K=\mathcal N/n^4,\qquad L=\log(2+K).
$$
Here $d_x$ is degree divided by $n$ and $\mathcal N$ is the ordinary ordered cube count with repetitions. Use each part in turn for $X$ and write $F,G,H$ for the $XY,XZ,YZ$ shadows. A key $D=(a,b,c)$ in $X^3$ is uniform. At $x$ use the page of four entries
$$
            (x,p,w'),(a,p,v),(b,l,v),(c,l,w').
$$
Let $\lambda_D(x)$ count its assignments divided by $n$, $b_D=\sum_x\lambda_D(x)$ and $a_x=n\mathbb E_D\lambda_D(x)$. The raw laws satisfy
$$
       b_D,a_x\le1,\qquad n\mathbb E_D\sum_x\lambda_D(x)^2=K .
$$
For the first two bounds choose respectively the path start and the three free rectangle coordinates. The last identity counts two rectangles with the same four outputs. The ordinary cube admits the three readings by permuting axes. Define $S_0$ as the maximum of $\mathbb E_D S(\lambda_D)$ over the three choices, with $S$ in letter pin §1. Include all coincidences.

For $0<\theta\le1$ let
$$
  A_\theta=n\mathbb E_D\frac{\lambda_D\lambda_D^{\mathsf T}}
                                       {\max(b_D,\theta)},\qquad
  S_\theta^{\rm wt}=\max_X\mathbb E_D
                       \frac{S(\lambda_D)}{\max(b_D,\theta)} .
$$
Set $S^{\rm wt}_1=S_0$ with this convention. The main finite statements are
$$
 \begin{split}
            1&\ll L(S_0+w),\\
            w&\ll \Delta+S_0^{2/3},\\
            1&\ll L(\Delta+S_{\theta}^{\rm wt}),\qquad
                     \theta=c_1/\sqrt L,                          \tag{1}
 \end{split}
$$
where $c_1>0$ is a sufficiently small absolute constant. In particular $1\ll L\Delta+L^{3/2} S_0$. The clipping in the last bound improves the price of counting distinct targets.

Let $U_9$ count missing triples with all three pairs occupied and unpinned conjugate-relator cost at most nine, as in [pin logarithm §1](pin-logarithm.md). Then
$$
      \boxed{\quad 1\ll L\Delta+ L^{3/2} K/n+
                                      K L^{5/2} U_9/n^3.\quad}    \tag{2}
$$
One may count only the targets produced by the displayed pages. There are no assumptions on transported successes, punctured successes, regularity, or actual witness counts. In (1) and (2) as usual the absolute constants need not be the same.

## 2. Applying the pin before choosing an entry

If the first line of (1) fails on a sequence then $d\ge 1/3$ eventually since $w=o(1)$. Fix any axis. The first moment $\mathbb E b_D$ counts ordered rectangles of $H$ divided by $n^4$, so is at least $d^4$ by Cauchy twice. There is a fixed positive proportion of keys with
$$
   b_D\gg1,\qquad n\sum_x\lambda_D(x)^2\ll K,\qquad
               \sum_x\lambda_D(x)|\delta_x|=o(1).
$$
Indeed use the first moment and $b_D\le1$, then Markov with the cube identity and the marginal $a_x/n\le1/n$. At each such key $p=\lambda_D/b_D$ has $d_p\ge1/4$. Thus $\mathbb E_D E(\lambda_D)\gg1/L$ by [letter pin (1)](letter-pin.md), while by (3) there
$$
               \mathbb E_D E(\lambda_D)\le2 S_0+w .              \tag{3}
$$
This is impossible. In the first line of (1) even a single specified axis suffices with its own mean absolute degree error and success. No regularity is needed for this part. The same proof allows replacing $L$ by $1+I$ if a fixed positive proportion of keys have $b_D,d_p$ bounded below and endpoint information at most $I$.

## 3. Controlling the frequency of small keys

Put $v_0=S_0+w$. Whenever $v_0$ tends to zero, on every part we have
$$
       \mathbb E_D(b_D-1/16)^2\ll\sqrt{v_0},\qquad
       a_x\ge c_2>0\quad\text{for all } d_x\ge1/2 .                \tag{4}
$$
Here is the argument to track the use of $w$ without any transport. For $0\le \rho_D\le\lambda_D$, [transported degree (2)](transported-degree.md) or letter pin (3) gives $\mathbb E\|L\rho_D\|^2\le S_0+w$ (use the signed upper bound by the positive test). In this paragraph $L\rho$ denotes the two signed degree vectors, not the logarithm. Qualitative cut convergence to half follows by [transported degree §3](transported-degree.md) from $\Delta+S_0=o(1)$. For clarity, $a_x$ is the sum over entries of $x$, divided by $n$, of the normalized three-step path densities between their other vertices in $H$. Except on $O(w)n$ vertices on either opposite part the individual degrees are at least $n/4$. Every pair of such vertices has path density at least $1/32-o(1)$ by applying the cut estimate on their two neighbourhoods. Each matching has at most $O(w)n$ entries using exceptional vertices. This proves the second assertion, also for $d_x\ge1/4$ with smaller $c_2$. Taking $\rho_D(x)=\lambda_D(x)c_2/a_x$ on any subset of the latter vertices and zero elsewhere gives cut error $O(\sqrt{v_0})$ by Jensen, and the discarded vertices have density $O(w)$. Rotate through all axes.

For the first assertion use the [punctured cube](pin-variance.md) with measure $n^{-5}G_7(s,y,z)$. In the $X$ reading it is the image of
$$
       \mathbb E_{D,y}\sum_s\lambda_D(s)1_{\{P_D y\text{ defined}\}},
       \qquad z=P_Dy=M_cM_b^{-1}M_a y ,
$$
where $M_x:Y\to Z$ is the matching of $x$. Its total mass is $1/128+O(\sqrt{v_0})$. Indeed $\mathbb E b_D=1/16+O(\sqrt{v_0})$ by the cut estimate on rectangles (telescope each edge with the other two vertices fixed). The domain fraction of $P_D$ is $1/8+O_{L^1}(\sqrt{v_0})$ by taking the three fresh letters in order. At each step the surviving input is uniform on a subset in the original denominator, and the mean absolute deviation of the next surviving mass from half the previous one is at most twice the cut error by splitting the tested letters by sign. Now the integral of $2F(s,y)-1$ is $O(\sqrt{v_0})$ by averaging $s$ and applying the signed degree bound to $\lambda_D$ on uniform $y$. Closing $F(s,y)$ gives exactly $\mathbb E (b^Z)^2$ by the $Z$ reading, so the second moment is $1/256+O(\sqrt{v_0})$. For that reading the three path slots give one side of the open cube and the four page slots the other. The extra entry at $(s,y)$ closes the second side with an unrestricted output. This permutes the named slots even if some vertices coincide. Rotating proves (4).

## 4. Positive degree excess and the lower cutoff

Let
$$
   W=\max_X\mathbb E_x(\delta_x)_+,\qquad
   p_*=\max_X\Pr_D\{b_D<1/32\}.
$$
We have $w\le2W+\Delta$. When $\Delta+S_0=o(1)$, $w=o(1)$ by [transported degree §3](transported-degree.md), hence $p_*\ll\sqrt{S_0+w}$ by (4). On a maximizing part set $j_D=\sum_x\lambda_D(x)(\delta_x)_+$. Then
$$
          \mathbb E j_D\ge c_2 W,\qquad
          \mathbb E j_D^2\le S_0 .
$$
For the second assertion apply the signed identity on $\rho_D=\lambda_D 1_{\{\delta>0\}}$ with both arguments equal. Its positive test dominates $(\sum\rho_D)j_D\ge j_D^2$ and is dominated by that on the original law. Hence small keys contribute at most $\sqrt{p_*S_0}$ to the first moment of $j_D$.

To charge the rest take $\lambda_D$ and $\rho_D$ in the two different slots of [transported degree (2)](transported-degree.md). Averaging with Cauchy gives
$$
     \mathbb E b_D j_D
                 \le S_0+\sqrt{(S_0+w)S_0}.
$$
Since $b_D\ge1/32$ off the small keys, this proves
$$
              w\ll\Delta+S_0+\sqrt{(S_0+w+p_*)S_0}.              \tag{5}
$$
It follows that $w\ll\Delta+S_0^{2/3}$ by considering $w\ge S_0$ and absorbing a small multiple of $w$ in $w^{1/4}\sqrt{S_0}$. These arguments along sequences prove absolute bounds, since failure with unbounded ratio requires $\Delta+S_0\to0$.

For the weighted statement, keys with $b_D\ge\theta$ actually satisfy a stronger test. Put $z=S_\theta^{\rm wt}$, $0<\theta\le1/32$. By the same mixed identity, now averaged with weights $1/\max(b_D,\theta)$, we get
$$
      \mathbb E\frac{b_D j_D}{\max(b_D,\theta)}
                          \le z+\sqrt{(z+w)z}.
$$
In the degree correction of the full squared norm we used $b_D/\max(b_D,\theta)\le1$. The excluded first moment at $b_D<\theta$ costs at most $\theta p_*$, giving
$$
           w\ll\Delta+z+\theta p_*
                   \ll\Delta+z+\theta\sqrt{z+w}.                  \tag{6}
$$
The mixed square root was absorbed by Young's inequality. We obtain $w\ll\Delta+z+\theta^2$. Use (3) and the first line of (1), and choose $c_1$ sufficiently small in $\theta=c_1/\sqrt L$ to absorb $O(L\theta^2)$. This proves the last line of (1).

## 5. Counting the targets

The positive semidefinite matrix $A_\theta$ has row sums at most one by the $a_x$ bound, so
$$
     \sum_{x,s}A_\theta(x,s)^2\le\operatorname{tr}A_\theta
                                    \le K/\theta .                \tag{7}
$$
The weighted test counts a target $(s,y,z)$ by choosing $(x,y,z)$ actual and $s$ with joint pair mass $A_\theta(x,s)/n$, paying a further $1/n$ for $y$. If the target is itself actual then $s=x$. These terms cost at most $K/(n\theta)$. For any $U$ missing targets the mass is at most $\sqrt{K U/(\theta n^3)}$ by (7), Cauchy and at most $n$ entries at each $x$. Two pages sharing the three other outputs prove the endpoint difference by eight relators as in [eight and ten §2](eight-ten.md). Adding the actual entry proves the target at cost at most nine. Its other pairs are occupied by the successful test, so
$$
                S_\theta^{\rm wt}\le K/(n\theta)
                                   +\sqrt{K U_9/(\theta n^3)} .
$$
Inserting the chosen $\theta$ proves (2). In the unweighted case the same calculation with $r=\max_X\sum A_1(x,s)^2$ in place of the Frobenius upper bound gives $1\ll L\Delta+L^{3/2}K/n+r L^3 U_9/n^3$ by the first two lines of (1). When $wL=o(1)$ we can use just the first line, giving the stronger $1\ll LK/n+rL^2 U_9/n^3$.

## 6. The shorter alternative allowing one transport

With $S_1$ the maximum success after transporting a page law once through a fresh matching as in [transported degree](transported-degree.md), that note gives $w\ll \Delta+S_0+S_1$. Thus (3) and §2 here give
$$
      1\ll L(\Delta+S_0+S_1),\qquad
      1\ll L(\Delta+K/n)+rL^2 U_{11}/n^3 .                        \tag{8}
$$
For the second inequality use [pin logarithm (3)](pin-logarithm.md), since the extra transport is an average of partial injections on endpoint pairs. This also covers the case when $K L=o(n)$ but $K L^{3/2}/n$ does not tend to zero. No test in (8) needs two transports or a shifted puncture. The price is permitting two extra slots in the second family of targets.

## 7. A simultaneous deletion

Suppose throughout $\Delta L=o(1)$ and fix $\epsilon>0$. Write $R=1+K$. The following three rows are available under the indicated additional hypotheses. The number in the certificates column is for **each** retained target, up to a constant factor. The parameter $J$ controls the selection.

| Extra hypotheses | Length $l$ | $J$ | Certificates |
| --- | --- | --- | --- |
| $R L^{5/2}=o(n)$ | $9$ | $R L^{5/2}$ | $n^3/L^{3/2}$ |
| $R L^2=o(n)$ | $9$ or $11$ | $R L^2$ | $n^{(l-3)/2}/L$ |
| $R L^2=o(n)$ and $wL=o(1)$ | $9$ | $R L^2$ | $n^3/L$ |

In each row there are $\Omega(n^3/J)$ distinct missing targets with three pair owners. At that many targets one may delete the first centres of the five-slot proofs separately for each target, keeping the listed supply. A **single deletion** of at most $\epsilon n^2$ entries keeps $\Omega_\epsilon(n/J)$ such targets with vertex-disjoint loose triangles, the same order of certificate supply and both minimum costs in $[7,l]$. If $J=o(\sqrt n)$ the maximum degree lost can also be at most $\epsilon n$.

Here are the weight details. Use the test of (1) at its chosen $\theta$ for the first row. For the other rows use a single unweighted test supplied by (8) or the first line of (1). In each case its success is at least $\kappa/L$ for an absolute $\kappa>0$. Actual targets cost $o(1/L)$. Write $D_q$ for the first centres as in [short triangle loads §2](short-triangle-loads.md). At length nine only the six internal page slots can be hit by $D_q$. For one such slot let $L_\theta(s,x,E)$ count page pairs at those endpoints using entry $E$ there, weighted by $1/\max(b_D,\theta)$, with $\theta=1$ in the unweighted case. For a fixed output and specified internal entry at most $n$ first-side pages are possible. Cauchy over those pages gives
$$
  \sum_{s,x,E}L_\theta^2
  \le n\sum_D n b_D\frac{\sum_x(n\lambda_D(x))^2}{\max(b_D,\theta)^2}
  \le n^2\mathcal N/\theta.
$$
Indeed $n b_D$ counts all first-side pages. Summing over $q,E\in D_q$ costs at most $n^4$ terms with at most $n$ uses of each $(s,x,E)$ since the base entry contains $x$. Dividing by $n^6$ gives loss at most $\sqrt{K/(n\theta)}$ per slot. At eleven use [fifteen deletion §3](fifteen-deletion.md), giving $O(\sqrt{K/n})$ in the unweighted law. These losses are $o(1/L)$.

After these local deletions discard targets below a sufficiently small constant times the listed supply. There are at most $n^3$ targets and each assignment weighs at most $n^{-(l+3)/2}/\theta$, so the cost is at most $\kappa/(4L)$. Apply the restricted Cauchy bound in §5, or its one-transport version, to the remaining list. This gives the claimed $\Omega(n^3/J)$.

Take independent uniform samples from this list, numbering $\lfloor c n/J\rfloor$. The probability at one sample to meet a prescribed vertex of the loose triangle or erase a prescribed entry by the attached $D_q$ is $O(J/n)$ in either case. Indeed a vertex occurs in $O(n^2)$ possible triangles with a specified meeting triple as index, and a first centre admits at most $n^2$ targets. The expected number erased per draw is $O(nJ)$. Conditional on a sample, the probability of a collision or loss of one of its owners through other draws is $O(c)$, and each of its previously surviving certificates has probability $O(c)$ of being lost, summing over at most eleven entries. By Markov with $c$ small in terms of $\epsilon$ we can keep a positive fraction with half the supply while respecting the deletion budget. Take the union of deletions for kept samples only. All five-slot proofs there are killed by construction, so oddness and [five and seven §2](five-seven.md) give the lower cost. The ordered diagrams give the upper costs. For the degree assertion use [five and seven §5](five-seven.md) with $J$ in place of its concentration parameter. The needed mean squared normalized degree sum is $O(J^2/n)$ by the point mass bound $O(J/n^3)$ and that note's (2) with $K\le O(J)$.

The conclusions through cost nine are on the original table up to the stated deletion. No assignment has to be a simple word, and no assertion is made that two tips of one of these triangles have an occupied pair.
