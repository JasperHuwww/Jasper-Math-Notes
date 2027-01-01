# Changing anchor while keeping the same marked vertices

[PROOF, provisional hand deduction] This uses the conditional case of [pencil links §§5–6](pencil-links.md). It gives additional tests on actual blocks. The arguments in §§2–4 use only finite cut estimates and incidence counting once the high and low link description is supplied.

## 1. Hypotheses and finite markings

Suppose a sequence of fifteen-coloured partial $S(4,6,n)$ systems has vanishing missing fraction and $o(n^5)$ monochromatic six-block witnesses on at most seventeen points. **Assume additionally** that there is a number per anchor pair, common to all its colours, with mean squared error $o(1)$ on the normalized codegrees of active link edges as in pencil links §6. Use $d=1/15$, $p=8d$. Put $H_{ab}=1$ on the high pairs there, $L_{ab}=1-H_{ab}$. Use arbitrary symmetric diagonal conventions and zeros on repeated indices in the face tests, at aggregate cost $O(1/n)$. All averages here are uniform with replacement unless specified otherwise. All functions called tests have absolute value at most one.

Let $F_i(abxz)$ be the indicator of colour $i$ on the four-set and $G_{ab,i}(x,z)=F_i(abxz)$. At high pairs we can take symmetric in $a,b$ marks $J_{ab,i}(x)\in\{0,1\}$ satisfying, in mean over the anchors,
$$
\begin{split}
 \mathbb E_{ab} L_{ab}\|G_{ab,i}-d\|_\square &=o(1),\\
 \mathbb E_{ab} H_{ab}
 \left\|J_{ab,i}(x)\big(G_{ab,i}(x,z)-J_{ab,i}(z)/8\big)
                                                \right\|_\square &=o(1),\\
 \sum_i J_{ab,i}(x)&=8 \quad(H_{ab}=1).                              \tag{1}
\end{split}
$$
The norm uses the full $n^2$ denominator. Bounded signed rectangle factors cost at most four times the indicator cut norm. To justify the finite choice, use any simultaneous convergent sequence of typical high anchors as in pencil links. The limit has fifteen isolated constant squares of value $1/8$ and every vertex lies in eight of them. Transfer the finite partition by the membership patterns to whole vertices up to vanishing measure. On rows in an indicated square its entire kernel equals the displayed function of $z$. Restricting cut tests to these rows and replacing the membership patterns by their approximations therefore gives (1). Choose markings minimizing the sum of errors with eight marks per vertex, using the same choice on both orders of a pair. A subsequence with a fixed positive typical failure would contradict this transfer. Low anchors may use arbitrary marks.

## 2. Calibration at one endpoint

For each colour we have
$$
     \mathbb E_a \left\| H_{ab}(J_{ab,i}(z)-p)\right\|_{\square(b,z)}
                      =o(1).                                        \tag{2}
$$
In particular for **any** family of tests $g(a,z)$,
$$
  \mathbb E_{ab}H_{ab}
   \left|\mathbb E_z g(a,z)(J_{ab,i}(z)-p)\right|=o(1),
$$
uniformly in the family. The selected set of $z$ may depend on $a$. The quantifier does not allow choosing it separately after seeing $b$.

Write $\ell_a=\mathbb E_x L_{ax}$ and $u_{ab,i}=\mathbb E_x L_{ax}J_{ab,i}(x)$. Suppress $i$ temporarily. For arbitrary $f(a,b)$ and $g(a,z)$ test the face on $a,b,x,z$ with
$$
             H_{ab} f(a,b) L_{ax} J_{ab}(x) g(a,z).
$$
At the low anchor $ax$ this is a product test in $b,z$, so the face can be replaced in the test average by $d$. At the high anchor $ab$ it is an admissible test for the second line of (1), so the same face can be replaced by $J_{ab}(z)/8$. These statements hold for the same four vertices with the indicated weights. Subtract the two tests and choose $f$ by sign to get
$$
  \mathbb E_{ab} H_{ab}u_{ab,i}
     \left|\mathbb E_z g(a,z)(J_{ab,i}(z)-p)\right|=o(1).             \tag{3}
$$
Taking $g=L$ yields $\mathbb E H u_i|u_i-p\ell_a|=o(1)$. Now the **whole palette** gives $\sum_i u_i=8\ell_a=15p\ell_a$ on high pairs. Consequently
$$
   \mathbb E H\sum_i (u_i-p\ell_a)^2
    =\mathbb E H\sum_i u_i(u_i-p\ell_a)=o(1).
$$
So the factor $u_i$ in (3) can be replaced by $p\ell_a$ at vanishing cost.

Finally the fraction of vertices with $\ell_a\le\epsilon$ is at most $\epsilon+o(1)$ for fixed $0<\epsilon<1/2$. Indeed any two of them have at least $(1-2\epsilon)n$ common high neighbours, so $o(n^2)$ high edges occur within them by the high-triangle bound. The internal low pairs account for at most $\epsilon$ times the size fraction in normalized units. This proves the assertion. First restrict to $\ell_a>\epsilon$ in (3) and then let $\epsilon$ decrease to zero. The estimate is uniform over $g$ and we may optimize the rectangle independently at each $a$, proving (2).

## 3. Orthogonality on the actual owner

Set $B_{ab,i}(z)=H_{ab}(J_{ab,i}(z)-p)$ with the full $n$ denominator in inner products. Let $E$ be a uniform actual block across the palette. The following errors tend to zero in mean absolute value, including absolute values **before** averaging over blocks. Positions may be summed over all choices in each block and colours may be selected after seeing the block.

* $\mathbb E_z B_{K,i}(z)=o(1)$ and $\|B_{K,i}\|_2^2=H_K p(1-p)+o(1)$ for all pairs $K$ in $E$.
* For different pairs $K,K'$ in $E$, $\langle B_{K,i},B_{K',j}\rangle=o(1)$ for any colours $i,j$.
* For $|T|=3$ in $E$ and $|K\cap T|=1$, put $A_{T,j}(z)=F_j(Tz)$. Then $\langle B_{K,i}, A_{T,j}\rangle=o(1)$ for any $i,j$.
* If $K\subset T$ and $E$ has colour $i$, all four marks $J_{K,i}(x)$ for $x\in E\setminus K$ agree on high $K$ apart from a vanishing fraction of blocks. Denote the common bit by $s_{E,K}$ there, with an arbitrary choice on exceptions. We have
$$
   \langle B_{K,i}, A_{T,i}\rangle
       = d H_K(s_{E,K}-p)+o(1).                                     \tag{4}
$$

For the first three assertions work first with uniform points. The constant test in (2) gives the first result since the mark is binary. For pairs sharing $a$, freeze $c$ and use $g(a,z)=B_{ac,j}(z)$ to test $B_{ab,i}$. For disjoint pairs freeze both points $c,e$ of the other pair and use $g(a,z)=B_{ce,j}(z)$. For the third assertion freeze $c,e$ and take $g(a,z)=F_j(acez)$. The sign tests in §2 already permit the absolute value inside the average. After averaging the frozen positions, at most four distinct old points occur in each test. Sampling up to four positions of a uniform block has bounded density against the uniform tuple law by packing and the block count, so these assertions transfer. Equivalently a random four-subset of a random block is uniform on the covered faces. The finite colour and position choices cost only a fixed factor.

For the last assertion (1) shows that the total mass of high-anchor active link edges going between opposite bits is $o(1)$, testing both directions by symmetry. Thus the four points of each actual designated clique agree in the indicated mean sense. Also for all but a vanishing proportion of triples, each colour's extension fraction is $d+o(1)$ by the degree estimate of pencil links. For $T=Kx$ the active neighbours $z$ therefore have the bit of $x$ up to vanishing normalized error, giving (4).

The third assertion is not proved for $K\cap T=\varnothing$. The test would then involve five old points in a size-six block. Boundaries of this scope were also noted in [marked face removal §4](marked-face-removal.md).

## 4. Transport within a specified side at a specified high pair

For a high pair $K=ab$ put
$$
     r_K=\mathbb E_x(H_{ax}+H_{bx}),\qquad p_1=p,\quad p_0=1-p .
$$
For each colour $i$ and $s\in\{0,1\}$ consider a uniform block $E$ through $K$ in this colour on side $s$, and then a uniform four-subset $Q$ containing $K$ in $E$. Use $Z_Q=c_Q/(nd)$ as in [pencil links §9](pencil-links.md). For all but $o(n^2)$ high pairs simultaneously,
$$
  \frac1{80}+\frac7{80}r_K-o(1)
      \ \le\ \mathbb E[Z_Q\mid K,i,s]\ \le\ d+o(1).
                                                                         \tag{5}
$$
In particular $r_K\le 13/21+o(1)$. The two sides are both tested with the same $r_K$.

To check the sampling, for almost all $K$ the uniform block through $K$ in colour $i$ followed by a uniform $x\in E\setminus K$ gives $o(1)$ total variation error from uniform vertices. Indeed each $x$ has multiplicity the block degree at $Kx$ and this is $nd/3+o(n)$ in mean by degree regularity and averaging. The number of such blocks is $(d/12+o(1))n^2$. By (2) taking the tests $1,H_{az},H_{bz}$ and swapping the two endpoints when necessary, the proportion on side $s$ is $p_s+o(1)$. In the stated conditional law the mean of $j_{Kx}$, the number of high pairs in $Kx$, is $1+r_K+o(1)$. Errors with vanishing full mean on block incidences still vanish for almost all of these conditional laws by their lower sizes and Markov. This proves the upper bound of (5) since $Z_Q\le d$ up to vanishing mean excess.

For the lower bound retain just the pencils with common pair $K$ and colour $i$. They preserve the side across all their blocks outside negligible error. Indeed each block has a common mark on its four points outside $K$ by §3, and a member meets the transversal at a hit outside $K$. A vanishing fraction of exceptional blocks costs $o(n^5)$ pencil incidences across the whole system, since each block is in $O(n)$ angles. Thus the directed contribution is two thirds of the weight restricted to this core, colour and side, in aggregate up to $o(n^5)$ absolute errors. This is [pencil counts §3](pencil-counts.md) with the same core on every contribution and the discarded weight error there. Normalize by $D=nd/3$ times the number of blocks in this conditional law.

There are six graph edges with intersection $K$ per block, of normalized weight $1/8-Z_Q+o(1)$ in mean. Each directed contribution with core $K$ is among the outgoing demands $m_T$ at one of the four triples $T\supset K$ in its source block. By [pencil links (10)](pencil-links.md) we obtain
$$
     4(1/8-\mathbb E[Z_Q\mid K,i,s])
       \le 4(1/5-(7/80)(1+r_K))+o(1).
$$
Rearranging gives (5). The ratio bound follows since $(1/15-1/80)80/7=13/21$.

## 5. A sharper density bound using four points

Retain the per-anchor hypothesis. Let $h,v$ have their meanings in pencil links §9, the limits of the high pair density and of the two-edge density at a common vertex. Then
$$
              0<h<\frac{\sqrt{257}-6}{52}
                       =0.192908\ldots .                              \tag{6}
$$
This part is independent of the marking construction. Write $J$ for the number of high pairs on a random four-set, and $Y=Z_Q/d$, taking zero at holes and clipping to $[0,1]$. Clipping costs $o(1)$ in the means. By the same-core estimate in pencil links §9 **before Cauchy**,
$$
       \mathbb E Y\to 35h/16,\qquad
       \liminf\mathbb E[JY]\ge 9h/8+18v.                              \tag{7}
$$
The integer test $JY\le 3Y/2+J(J-1)/4$ alone gives $h\le23/112$ from $\mathbb E[J(J-1)]\to24v+6h^2$ and $v\ge h^2$.

For the stronger test take limits along a further subsequence. Let $u,w,c$ be ordinary homomorphism densities of the three-edge star, three-edge path and four-cycle in $H$. As the high graph has vanishing triangle density,
$$
         \mathbb E(J-1)_+\ \longrightarrow\
             12v+3h^2-4u-12w+3c .
$$
In fact the binomial expansion is $\binom J2-\binom J3+\binom J4$ for $0\le J\le4$ and the remaining cases have negligible probability. Among triples of pairs on four labelled points are four stars, twelve paths and four triangles. The only triangle-free four-edge pattern is a cycle, in three orders as an edge set. Now $c\le w$, $u\ge h^3$, and $w\ge h^3$. For the last bound sample a uniform ordered edge, and let $\Delta_x,\Delta_y$ be its endpoint degrees divided by the order. The mean log degree at either endpoint is at least the log of the ambient edge density, by convexity of $z\log z$ in the ambient vertex law. Jensen applied to the log of the product then gives the claim after multiplying by the edge density.

Use $JY\le Y+(J-1)_+$. The gap has positive limiting lower bound. Indeed a positive fraction of four-sets have $J=0$ by Ramsey on pairs with the high triangle excluded, and almost all are covered. On this family [marked face removal §1](marked-face-removal.md) at $b=5$ supplies a positive lower bound on $Y$ except on an arbitrarily small fixed fraction, using each colour separately. Thus (7) gives
$$
     9h/8+18v < 35h/16+12v+3h^2-13h^3.
$$
Since $v\ge h^2$ this gives $13h^2+3h<17/16$, proving (6). The positivity argument for strictness uses ordinary hypergraph removal. Dropping strictness gives the nonstrict bound by elementary counting alone.
