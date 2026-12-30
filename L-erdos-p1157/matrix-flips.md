# An operator estimate for one marked colour

[PROOF, provisional hand proof for independent audit] This extends [skew products §1](skew-products.md) to unitary matrices of **bounded dimension**. All probability norms use uniform measures. The matrix norms on individual fibres are ordinary operator norms. The group application below bounds the representation degrees of the derived subgroup only.

## 1. Statement

Let $X,Y,Z$ have equal size $n$. We can use a partial Latin table of marked triples, with shadows $F(x,y),G(x,s),H(y,s)$. At $s$ write $P_s$ for its partial matching from rows to columns. Assume each shadow differs from $1/2$ by $o(1)$ in cut norm and, with $f=2F-1$,
$$
 f(x,P_s u)=-f(u,P_s x)
 \quad\text{on all but }o(n^3)\text{ ordered pairs of marked edges at }s .
 \tag{1}
$$
This follows at density at least $1/2-o(1)$ and subcubic four-count from [half cap §§1,7](half-cap.md). Indeed the sum of the two cross indicators has mean one on these pairs up to $o(1)$ by the cut on their rectangle at fixed $s$, and both-positive pairs are negligible.

Let $T_{xy}$ be unitaries between two common finite dimensional complex Hilbert spaces, from the column fibre to the row fibre, of bounded dimension. On a marked cell of letter $s$ suppose $T_{xy}=T_s$, and assume on ordered marked pairs at $s$ that
$$
          T_{x,P_s u}=T_s T_{u,P_s x}^*T_s.                      \tag{2}
$$
An $o(1)$ error in mean operator norm on the $n^3$ denominator is allowed. Set $d_{xy}=f(x,y)T_{xy}$. Then
$$
   \boxed{\quad\|d\|_{L^2(Y;\mathcal H_Y)\to L^2(X;\mathcal H_X)}
             =o(1),\qquad (d b)(x)=\mathbb E_y d_{xy}b(y).\quad}    \tag{3}
$$
A more general convention in (2) allows distinct unitaries at the two marked cells. Write $T_i=T_{i,P_s i}$ temporarily. Replace the right side by $T_x T_{u,P_s x}^*T_u$. All the arguments below use this general convention. Thus in dimension one *any* phase with equal diagonal products on the active rectangles works. Its own cut norm need not be small.

## 2. Transport of a three-factor product

Put $S=dd^*d$ as a probability kernel and
$$
 S_s(x,y)=4\mathbb E_{i,j}G(i,s)H(j,s)d_{xj}d_{ij}^*d_{iy}.
$$
The following estimates are in operator norm inside the average, using the fixed dimension bound:
$$
 \mathbb E_{x,y,s}\|S_s(x,y)-S(x,y)\|=o(1),\qquad
 \mathbb E_{x,s}G(x,s)\|S_s(x,P_s x)-S(x,P_s x)\|=o(1).           \tag{4}
$$
Values at undefined arguments with zero weight may be chosen arbitrarily. Expand entries in fixed bases and take a bounded scalar test depending on the outside arguments. Remove $2H(j,s)$ first. In the first estimate fix $x,y,i$ and in the second fix $x,i$, with $y=P_s x$. All remaining factors separate on $s,j$. To remove $2G(i,s)$ fix $x,y,j$ in the first estimate. In the second change to $y,s$ on the marked cells, with $x=P_s^{-1}y$, and fix $y,j$. The remaining factors separate on $s,i$. The cut bounds give (4) since the number of entries and terms is bounded.

At fixed $s$ index the marked rows by $i$ and use the same indices for their columns $P_s i$. On that square the matrix of blocks
$L_{ij}=T_i^*d_{i,P_s j}$ is skew-adjoint in mean entry error by (1),(2). Thus $LL^*L$ is also skew-adjoint in mean entry error. In these products average each internal index with denominator $n$ even when the matching is short. For the diagonal as well as the full square this follows by reversing the three factors, taking adjoints and replacing each by its negative. Each erroneous pair costs at most one copy of its mean norm error since each of the three slots uses two different summation indices even on a diagonal path $i,j,k,i$. Restoring the factor four and using (4) gives
$$
 T_i^* S(i,P_s j) = -S(j,P_s i)^* T_j+o_{L^1}(1)                 \tag{5}
$$
both for all active pairs in $n^3$ units and on $i=j$ in $n^2$ units.

Define $R_{xy}=T_{xy}^*S(x,y)$ and $a(x,y)=\|\operatorname{Re}R_{xy}\|$ where the real part means $(R+R^*)/2$. The diagonal case gives $\mathbb E F a=o(1)$. Write $A=(i,P_s j)$ and $D=(j,P_s i)$. By (2),(5)
$$
 R_A=-T_j^* T_D R_D^* T_D^* T_j+o_{L^1}(1).
$$
Hence $a(A)=a(D)+o_{L^1}(1)$. At almost every active pair at least one of the two crosses is marked by (1). Each cross has mass at most $1/n^2$ in full units, so the active mean of $a(A)$ tends to zero. At fixed $A=(x,y)$ the active density is $\mathbb E_s G(x,s)H(y,s)=1/4+o_{L^1(x,y)}(1)$ by the cuts. For example, expand the first and second moments and remove each edge by freezing the two other variables in the four-cycle. This proves $\mathbb E a=o(1)$ on the whole square.

Finally let $b$ be a unit right singular field for the largest singular value $\sigma>0$ of $d$. It satisfies $\|b(y)\|\le1/\sigma$ by the adjoint equation. Using the diagonal kernel of $d^*S=(d^*d)^2$ gives
$$
 \sigma^4\le\mathbb E_y\langle b(y),(d^*S)(y,y)b(y)\rangle
    =\mathbb E_{x,y} f(x,y)\langle b(y),(\operatorname{Re} R_{xy})b(y)\rangle
    \le \sigma^{-2}\mathbb E a .
$$
Indeed in the positive spectral expansion the term for $b$ is $\sigma^4\mathbb E_y\|b(y)\|^4$. This proves (3). Equivalently in bounded dimension take the ordinary trace on this diagonal. The return from the marked diagonal to both crosses is important even in dimension one, since a phase need not itself have small cut norm.

For arbitrary dimension the proof after (4) still works **if** both estimates (4) are supplied in operator norm. A direct vector cut argument for (4) has a gap. In $\langle d_{xj}d_{ij}^*d_{iy}b_s,a_s\rangle$ both unit vectors may vary with $s$. Even the simpler average of a cut-small scalar array $c(s,j)$ times $\langle U_j b_s,a_s\rangle$ can be one. Take a Walsh sign matrix, $U_j$ diagonal with entries $c(t,j)$, and $a_s=b_s=e_s$. This example concerns the cut substitution alone.

## 3. Application to finite groups

Suppose a family of finite groups $L$ has the degrees of the complex irreducible representations of $L'$ uniformly bounded. This includes **all metabelian groups**. Work on the multiplication table $B(u,y)=uy$. Use independent uniform $u,y,x$, put $v=x^{-1}uy$ and use the ordered positions
$$
 A=(x,y),\quad B'=(u,y),\quad C=(x,v),\quad D=(u,v).
$$
Assume the hypotheses of §1 on a mark in the table. Then
$$
 \sup_{\|h\|_2,\|k\|_2\le1}
 \left|\mathbb E f_{B'}h(u,v)\overline{k(x,y)}\right|=o(1).        \tag{6}
$$
The fields are arbitrary functions on the pair space. Let $P_s$ on functions denote pullback $P_s h(x)=h(x^{-1}s)$ for this paragraph. Its order of multiplication gives
$P_s P_b^*P_s=P_{s b^{-1}s}$. When $u y=x v=s$, the two outer entries $a=xy,b=uv$ satisfy $a=s b^{-1}s$. Thus the array $T_{uy}=P_{uy}$, with **input indexed by $u$ and output by $y$**, satisfies (2) in the transposed convention. Multiplication on the left by a unitary depending only on the output index and on the right by one depending only on the input index preserves the general convention in §1. Normalize to
$$
       P_y^{-1}P_{uy} P_u^{-1}P_1 :
             h(t)\longmapsto h(t\,y^{-1}u y u^{-1}).               \tag{7}
$$
The shifts belong to $L'$. Decompose the single common fibre into irreducible subspaces for its right translations. Each restriction still satisfies (2), and (3) holds uniformly since the dimension is bounded. The full operator norm is the maximum of the restricted norms. Undoing the unitaries proves (6). In particular it is unnecessary to sum errors over characters or cluster nearby characters. The same proof works in all three orientations by cyclically writing the triples as $xyz=1$.

Write $Q(F)=\mathbb E F_A F_{B'}F_C F_D$. Then $Q(F)-Q(1-F)=o(1)$. In the difference of products only linear and cubic terms occur. For a cubic using both matched cells, freeze the common symbol and apply the cut bound on the remaining cross against two separated signs. The other two cubics follow from (6) and exchange of the matched pair.

Consequently, a uniform two-colour cubic count on these groups in the sum of the three orientations implies a **strict half gap with cubic supersaturation** in their full Latin tables. Otherwise take a sequence of marks of density at least $1/2-o(1)$ and subcubic four-count. Section 1 applies in all orientations, so both colours have subcubic count, a contradiction. In particular for nilpotency class at most three one can already use [nilpotent palettes §§1–2](ramsey/nilpotent-palettes.md), since $[\gamma_2,\gamma_2]\subseteq\gamma_4$. See [group colours](group-colours.md) for a wider two-colour argument.

**Update.** [Group gap §§1–3](group-gap.md) removes the restriction on the derived subgroup using [averaged flips §1](ramsey/averaged-flips.md) on large representations. For full transport on the *whole* table see also the later argument in [averaged flips §§5–7](ramsey/averaged-flips.md). The bounded-dimension proof here only requires transport on marked pairs.
