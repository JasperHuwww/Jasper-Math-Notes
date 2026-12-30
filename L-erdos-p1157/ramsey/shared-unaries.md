# Unary functions on a shared edge with private masks

[PROOF, provisional hand proof for priority independent audit] This standalone argument concerns full binary vector spaces. It does not use a box inverse theorem. The masks may have different laws on the two sides. A coordinate can itself be a space of arbitrarily high dimension.

## 1. Statement

Let $V=\prod_r V_r$ be a product of binary vector spaces, $x$ uniform in $V$, and $I,J$ independent random subsets of the index set, independent of $x$. Assume independent draws of masks from any two laws here, including two from the same law, have probability $o(1)$ of intersecting. In particular the maximum site probability tends to zero. Write $a_I(x),b_J(x)$ for arbitrary complex functions bounded by one. The private letters of the first function are $x_I$, and those of the second are $x_J$. Put
$$
   U(a)=\sup_{|A|\le1}\mathbb E_{I,t}
     \max_{\xi}\left|\mathbb E_{x\,:\,x_I=t} a_I(x) A(x)\chi_\xi(x)\right|.
$$
Here $t$ is uniform given $I$. If $U(a)\to0$, then uniformly in $b$,
$$
  \mathbb E_{I,J,z}
   \max_\xi\left|\mathbb E_{x\,:\,x_{I\cup J}=z}
                         a_I(x)b_J(x)\chi_\xi(x)\right|\to0.       \tag{1}
$$
The outside supremum in $U$ is crucial. A single function on whole words suffices. The reverse implication for the supremum over $b$ follows by taking $b_J=A$ and Jensen.

## 2. A sampling bound without characters

For $|d(I,t,J,u)|\le1$,
$$
    \left|\mathbb E_{x,I,J} a_I(x)b_J(x)d(I,x_I,J,x_J)\right|^2
                                    \le U(a)+o(1).                \tag{2}
$$
Apply Cauchy in $(x,J)$, dropping $b$, and expand with independent $I,I'$. In the two $d$ factors together replace $x_J$ by a common fresh uniform $u$. This costs $o(1)$ after averaging. Indeed, ignore intersections of $J$ with $I\cup I'$ at their probability cost. Condition on $I,I',x_{I\cup I'}$ and project $a_I(x)\overline{a_{I'}(x)}$ on the centered functions of $x_J$ in the remaining product. The expected squared projection is bounded by the maximum site probability of $J$, by orthogonal tensor supports. This bounds the change by its square root, since the product of the $d$ factors has absolute value at most one. For clarity, the squared projection for disjoint $J$ is the sum of squared norms of nonempty supports contained in $J$. Average with the disjointness indicator under the original independent law. Restore omitted cases on the new side at cost $o(1)$.

The result is
$$
  \mathbb E_{J,u}\mathbb E_x
        |\mathbb E_I a_I(x)d(I,x_I,J,u)|^2 .
$$
For each fixed $J,u$ the inner second moment is at most the first absolute moment. Test the latter by one bounded function of $x$ and take the zero frequency in $U(a)$. This proves (2). The bound remains true if $a_I$ and $b_J$ are first modulated by characters depending separately on $(I,x_I)$ and $(J,x_J)$, because $U$ is unchanged.

## 3. Deterministic matching of frequencies on dense sets

Let $s=(I,t),q=(J,u)$ denote independent labels with the indicated uniform letters. A table of frequencies $\xi_{sq}$ is given on a relation $E$ of labels. Suppose with probability at least $\kappa>0$ four independent labels $s,q,s',q'$ have all four edges in $E$ and satisfy
$$
       \xi_{sq}+\xi_{s'q}+\xi_{sq'}+\xi_{s'q'}=0
                  \quad\text{off } I\cup J\cup I'\cup J'.         \tag{3}
$$
Then some functions $\alpha_s,\beta_q$ of the separate labels satisfy
$$
                \xi_{sq}=\alpha_s+\beta_q
                               \quad\text{off }I\cup J            \tag{4}
$$
on a subset of $E$ of probability at least $\kappa^2/2$ for all sufficiently large parameters.

Indeed draw two independent pairs of auxiliary labels $(s',q')$ and $(s'',q'')$ for the same $s,q$. Jensen gives probability at least $\kappa^2$ of two successful tests. The two auxiliary unions of masks are disjoint except with probability $o(1)$. Fix auxiliary labels with disjoint unions preserving probability at least $\kappa^2/2$. Off the first auxiliary union use $\alpha_s=\xi_{sq'}$ and $\beta_q=\xi_{s'q}+\xi_{s'q'}$. On that union use the corresponding second pair. Fill unused values arbitrarily. This proves (4) simultaneously on the doubly successful relation. A single pair would leave all its own coordinates unconstrained.

## 4. Proof with arbitrary character choices

In (1) choose the maximizing characters and unit scalar multipliers for each pair of labels, ignoring mask intersections of probability $o(1)$. We must bound
$$
  \mathbb E_{x,I,J} a_I(x)b_J(x)H_{IJ}(x),\qquad
  H_{IJ}(x)=1_E(s,q)d_{sq}\chi_{\xi_{sq}}(x),\quad
                      s=(I,x_I),\quad q=(J,x_J),
$$
where $E$ initially consists of disjoint mask pairs, $|d|\le1$. All further restrictions of $E$ will depend only on $s,q$. On any subrelation where (4) holds this integral restricted to the subrelation is $o(1)$ by (2). Indeed the discrepancy frequency is supported on $I\cup J$, so its value is incorporated in $d_{sq}$, and the two separate characters modulate the two fields.

Fix a tolerance $\epsilon>0$. If the current integral exceeds $\epsilon$ in absolute value, two applications of Cauchy at fixed $x$, followed by Jensen, give
$$
 \epsilon^4 <
  \mathbb E_{x,I,J,I',J'} H_{IJ}(x)\overline{H_{I'J}(x)}
                         \overline{H_{IJ'}(x)}H_{I'J'}(x).
$$
Discard all mask intersections, at cost $o(1)$. On disjoint masks the four labels under a common $x$ have precisely the independent uniform conditional letter law. Integrating over the remaining coordinates gives zero unless (3) holds. Thus the frequency relation of §3 has probability at least $\epsilon^4/2$. Remove the resulting subrelation of mass at least $\epsilon^8/8$ from $E$. Repeat at most $8/\epsilon^8$ times. The removed contributions are $o(1)$ in total at fixed $\epsilon$ by the uniform estimate in §2. The remainder is bounded by $\epsilon$. Sending $\epsilon$ down proves (1).

## 5. A further independent freeze

The conclusion of (1) persists if after the two masks a third independent diffuse mask $K$ is drawn and the inner average and maximum are instead taken after fixing the letters on $I\cup J\cup K$. Indeed, given the first two masks and letters let $G$ be the resulting bounded product on the remaining space. Its ordinary Gowers $U^2$ fourth power $\sum_\xi|\widehat G(\xi)|^4$ is at most $\max_\xi|\widehat G(\xi)|^2$. The mean fourth power remains $o(1)$ on the extra sections by the two-direction random restriction argument of [box slices §3](box-slices.md), using two full translation directions on the single word. The law of $K$ restricted to the remaining sites satisfies the same diffuse bound uniformly. Each maximum Fourier coefficient is at most the $U^2$ norm. This proves the assertion by Jensen.

Only the marginal distribution of the frozen word in these estimates is used. It must be uniformly distributed conditional on the masks, or within $o(1)$ in mean total variation. In particular no claim here allows the original two masks to be identical with nonnegligible probability of a nonempty intersection.


## 6. Two private letters on the same mask, with separate extra freezes

Here take a single mask $I$. Work on $V_{-I}$ with an arbitrary family of unit-bounded functions $a_{I,t}(p)$ and independent private $t,t'$ given $I$. Suppose
$$
      \sup_{|A_I|\le1}\mathbb E_{I,t}
         \max_\xi |\mathbb E_p A_I(p)a_{I,t}(p)\chi_\xi(p)|=o(1).
                                                                    \tag{5}
$$
Draw an extra mask $S$ outside $I$, independent of the private letters given $I$, with independent copies having intersection probability $o(1)$ uniformly in $I$. Freeze $p_S=z$ in the first field and $p_S=z'$ in any second bounded field $b_{I,t'}$, with **independent** uniform $z,z'$. Then
$$
      \mathbb E_{I,S,t,t',z,z'}\max_\xi
       |\mathbb E_w a_{I,t}(z,w)b_{I,t'}(z',w)\chi_\xi(w)|=o(1),    \tag{6}
$$
where $w$ runs over the remaining space.

To prove this, fix $I,S$ and bound the expected fourth power of the maximum by the mean $U^2$ fourth power. Write $D$ for the four-point multiplicative difference on a common uniform parallelogram of the remaining space. That mean is
$$
    \mathbb E_{\rm para}
     \left(\mathbb E_{t,z} D a_{I,t}(z,\cdot)\right)
     \left(\mathbb E_{t',z'}D b_{I,t'}(z',\cdot)\right).
$$
Cauchy drops the second parenthesis and Jensen bounds the squared first factor by $\mathbb E_z|\mathbb E_t D a_{I,t}(z,\cdot)|^2$. Expanding the latter gives the $U^2$ fourth power for the product of two independent copies from the first family, with one conjugated and now with the **same** $z$. Average over $I,S$ and apply the random slice lemma to remove the common freeze at cost $o(1)$. The resulting unsliced fourth moment is $o(1)$ by (5), taking $A_I$ to be a conjugate copy with private letter fixed separately for each $I$, then averaging those choices. This proves (6). No assertion about an arbitrary coupling of $z,z'$ is needed.

