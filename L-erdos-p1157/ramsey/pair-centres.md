# Reversal counts on prescribed pairs of output labels

[PROOF, provisional hand proof for independent audit] The fixed-pair problem in [rectangle centres §10](../rectangle-centres.md) requires a balance calculation before applying discrepancy arguments. Here the pair set can be an arbitrary symmetric graph, even one containing no large complete bipartite subgraph. We prove conditional lower-tail results. The condition on repeated rectangles is substantial.

## 1. Statements

Use the half regime of [half cap §7](../half-cap.md). The partial Latin square $E\subset X\times Y\times Z$ has parts of size $n$, $(1/2+o(1))n^2$ edges and $N=o(n^3)$ four-edge sets on at most seven points. Put $R=1+N/n^2$. The shadow indicators are $F,G,H$ on $XY,XZ,YZ$, the signs $f,g,h$ are twice the indicators minus one. At label $b$ the matching is $P_b:A_b\to B_b$ with inverse $T_b$. Use full denominators for averages and zero for terms with undefined maps.

For output $Y$ fix **both** $b,s$ and write
$$
 I=1_{p\in A_b\cap A_s,\ t\in B_b\cap B_s},\quad
 X_0=g(p,t),\quad L=g(T_b t,P_s p),\quad L'=g(T_s t,P_b p).
$$
For $\sigma=\pm1$ put
$$
 K_\sigma(b,s)=\mathbb E_{p,t} I1_{X_0=\sigma}
       \frac{(1+L)(1+L')}{4},\qquad K_3(b,s)=K_+(b,s)+K_-(b,s).
$$
Write $\bar K$ for the same counts with both crosses complemented. The averaged $K_\sigma$ is [centre split §1](../centre-split.md). Say a nonnegative function $K$ stays away from zero in probability if
$$
           \lim_{\epsilon\downarrow0}\limsup_n
                        \Pr_{b,s}(K(b,s)\le\epsilon)=0 .           \tag{1}
$$
This means a positive lower bound on its average on **every** sequence of positive-density pair sets, with the bound allowed to depend on density. It need not give one fixed constant with vanishing exceptional proportion. It suffices to rule out $\mathbb E_{b,s}1_D K=o(1)$ on any subsequence for symmetric pair sets $D$ of density bounded below, by taking sublevel sets. For a minimum over finitely many functions we can pass to one of them.

Use $\mathcal N_E$ for the number of ordered pairs of ordered rectangles with identical ordered entries, allowing repetitions. This count is independent of the entry axis as in [isolated arcs §5](isolated-arcs.md). Set $\nu=\mathcal N_E/n^5$ and call a sign flat when its squared ordinary singular values divided by $n$ are uniformly integrable under uniform index sampling. The same definition applies after zeroing outside a positive-density strip. A flat strip yields flatness of that entire sign by [cut extensions §7](cut-extensions.md).

* **Unsigned count.** If $N=O(n^2)$ and $\nu=o(1)$, then $K_3(b,s)$ satisfies (1), with no flatness assumption. In fact if $K_3$ tends to zero on average on a symmetric positive-density graph, the corresponding triangle multiplicity divided by $n$ stays away from zero in the occurrence law of that graph.
* **Balance at a fixed sign.** If $\nu=o(1)$ and any one sign is flat, then $\mathbb E_{b,s}|K_\sigma(b,s)-\bar K_\sigma(b,s)|=o(1)$. This uses only subcubic $N$. Section 2 gives the estimate before imposing either condition.
* **Both signs.** If $N=O(n^2)$, $\nu=o(1)$ and there is a flat strip of any one sign, then $\min_{\sigma}K_\sigma(b,s)$ satisfies (1). By permutation the result holds at each of the three outputs. For output $Y$ with one **adjacent** flat sign $f$ or $h$, $R=o(\sqrt n)$ and $\nu R^2=o(1)$ suffice.

The last condition in the adjacent case is equivalent to $R=o(\sqrt n)$ and an $o(n^5/R^2)$ count of ordered Latin octahedra without repetitions, by the $O(n^4)$ degeneracy bound. The global results of [flat centres](flat-centres.md) and [rectangle centres](../rectangle-centres.md) do not require a separate octahedron assumption. Their deduction of $\nu=o(1)$ from a globally vanishing bit uses simultaneous comparisons of three colours and need not apply to a graph of label pairs.

## 2. A mixed moment bounded by the rectangle count

First $\sup_{b,s}|K_3(b,s)-\bar K_3(b,s)|=o(1)$. Indeed the difference equals $\mathbb E_{p,t} I(L+L')/2$, and each summand is a rectangle of the cut-small sign $g$ after injective relabelling. The signed difference has the additional term $\sigma\mathbb E I X_0(L+L')/4$. It suffices by symmetry to estimate $C_{bs}=\mathbb E I X_0 L$. Write $F_b(p)=F(p,b)$ and $H_s(t)=H(s,t)$. Substitute $t=P_b r$ to obtain exactly
$$
 C_{bs}=\mathbb E_{r,p} F_b(r)F_b(p) F_s(p) H_s(P_b r)
                     g(p,P_b r)g(r,P_s p).                        \tag{2}
$$
Expand $2H_s=1+h_s$. The constant part has vanishing mean absolute value. Test against any $|w(b,s)|\le1$ and fix $b,p$. In $r,s$ the two weights are $F_b(r)g(p,P_b r)$ and $w(b,s)F_s(p)$, and $s\mapsto P_s p$ is injective where defined. Apply the cut estimate on $g$.

Let $T$ denote the weighted mean of the term with $h_s$ in $2C$. Apply Cauchy in the outer variables $b,s,p$, dropping $w(b,s)F_b(p)$ with its norm bound of one. Keep $F_s(p)$ for definedness. The resulting bound is
$$
 |T|^2\le
 \mathbb E_{r,r',b,s,p}
 F_s(p) F_b(r)F_b(r')
 \prod_{x=r,r'} h(s,P_b x)\,g(p,P_b x)\,g(x,P_s p),                \tag{3}
$$
where the product is over two slots even for equal rows. In particular there is no general pair weight left inside the next cut test.

For a sign matrix $J$ with columns indexed by $Z$, define
$$
 \mathcal B_J=\mathbb E_{r,r',b,b'}1_{\rm rect}
          \left(\mathbb E_y\prod_{x=r,r';\ j=b,b'}J(y,P_j x)\right)^2 ,
                                                                    \tag{4}
$$
where all four actual entries are required, and $y$ runs over the row axis of $J$. Then
$$
                  |T|^8\le\min(\mathcal B_h,\mathcal B_g).         \tag{5}
$$
Indeed fix $r,r',p$ in (3). Test the matrix
$A(b,s)=F_b(r)F_b(r')h(s,P_b r)h(s,P_b r')$
against a product of two bounded vectors on $b$ and $s$. Two Cauchy inequalities bound the fourth power by $\mathbb E_{b,b'}(\mathbb E_s A(b,s)A(b',s))^2$. Jensen and averaging give (5) for $h$. Instead fix $r,r',s$ and test
$A(b,p)=F_b(r)F_b(r')g(p,P_b r)g(p,P_b r')$
in (3). The remaining factors separate in $b,p$, giving (5) for $g$. If $f$ is the available sign, exchange $X,Z$ in the original problem, which interchanges the two crosses and leaves both counts unchanged.

Here is an estimate allowing unbounded singular truncations. Let $\tau_J(C)$ be the normalized Frobenius norm of the part of $J$ above ordinary singular threshold $C\sqrt n$. For each symbol tuple $\lambda\in Z^4$ let $r_\lambda$ count rectangles with those entries, and let $q_\lambda$ be its inner average in (4). Then
$$
 \mathcal B_J\le n^{-4}\sum_\lambda r_\lambda |q_\lambda|
                  \le \tau_J(C)+ C\sqrt{\nu}.                    \tag{6}
$$
Replace just the first factor of $q_\lambda$ by the low part. The other three factors have magnitude one. Each symbol occurs in the first position of at most $n^3$ rectangles by Latin uniqueness. The averaged loss is thus bounded by the discarded norm. For the modified $q'$, at any fixed last three symbols the sum over the first symbol of $|q'|^2$ is at most $C^2$ by the operator bound. Now use $\sum_\lambda r_\lambda^2=\mathcal N_E$ and Cauchy. This proves (6), and gives the asserted signed balance by letting $n$ and then $C$ tend to infinity. In particular vanishing of one of the mixed boxes in (5), or its transposed version, is enough for the balance step without any flatness or octahedron condition.

## 3. Restriction to a graph of label pairs

Fix any symmetric $D\subset Y^2$ of density bounded below. Take only the triangles
$$
   \tau=((a,s,t),(r,b,t),(r,s,c)),\quad
      F(a,b)=G(a,c)=H(b,c)=0,\qquad (b,s)\in D.
$$
Write $m_D$ for multiplicity at $\omega=(a,b,c)$ in this family, $z=P_b p$ on $A_b$,
$$
 W_\omega(p)=g(p,c)g(a,z),\quad Q_\omega=2\mathbb E_p 1_{A_b}W_\omega(p),
 \qquad d_{bs}=2\mathbb E_p 1_{A_b} f(p,s)h(s,z).
$$
By [reverse words §5](../reverse-words.md) the two orders give $n(1+d_{bs})/8+o_{L^1}(n)$ and $n(1-d_{bs})/8+o_{L^1}(n)$ triangles respectively. The skew error $d_{bs}+d_{sb}$ is $o_{L^1}(1)$. Thus the graph carries $\Omega(n^3)$ triangles and so do its favourable orders $d_{bs}\ge-\eta_n$ for a sufficiently slow $\eta_n\downarrow0$. At most $n$ occurrences use any given $b,s$, $a,b$ or $b,c$. Each of $b,s,t$ together and $a,b,s$ together is a key.

If $\mathbb E 1_D K_\sigma=o(1)$ and the signed balance of §2 holds, then except on $o(n^4)$ tests $(\tau,p\in A_b)$,
$$
 W_\omega(p)=-1\ \Longrightarrow\
 \begin{cases}
  F(p,s)=0 &\text{if } g(p,t)=\sigma,\\
  H(s,z)=0 &\text{if } g(p,t)=-\sigma .
 \end{cases}                                                       \tag{7}
$$
Indeed the crossed indicators cannot agree, up to the stated errors, when $I=1$ and the centre sign is prescribed. On a triangle with $p\in A_s$ the first cross sign is $-g(p,c)$ by the flip at $s$ and the second is $g(a,z)$. Interchanging $X,Z$ preserves the pair and replaces the centre sign by $g(r,z)=-g(p,t)$ using the flip at $b$. Each bad angle costs at most $n$ extensions. This is the two-test argument in [centre split §2](../centre-split.md) with its balance step replaced. For $\mathbb E 1_D K_3=o(1)$ use unsigned balance directly to obtain $W=+1$ on $p\in A_b\cap A_s$ without any spectral hypothesis.

For either vanishing hypothesis and any fixed $K$, the occurrences on $m_D\le K$ have $Q=o(1)$ in mean absolute value with original denominator $n^3$, by [centre split (3a)](../centre-split.md). Indeed the sum of squares over all roots divided by $n^3$ is at most four times the fourth singular moment of $g/n$, which tends to zero by cut. The same small-comparison argument gives, for the signed hypothesis,
$$
             \#\{\tau:m_D\le K,\ d_{bs}\ge-\eta_n\}=o(n^3).        \tag{8}
$$
To check the restriction in this step, let
$$
 Z_s(p)=\tfrac12(f(p,s)+h(s,z)),\qquad
 U_s(p)=\tfrac12\sigma g(p,t)(f(p,s)-h(s,z))\quad (p\in A_b).
$$
On any positive subfamily where $Q=o(1)$ in probability, we get
$$
                       W_\omega=Z_s+U_s                            \tag{9}
$$
up to $o(n^4)$ test errors. The right side has $n/4+o(n)$ positive positions in triangle mean by the two baseline sizes of centre split §2, which hold before restriction. Equation (7) makes these positions positive on the left, and $Q=o(1)$ exhausts the positives. If (8) fails, fix a typical $b$ with $\Omega(n^2)$ contrary cells $(a,s)\mapsto c$ and $o(n^3)$ errors. Within these cells each column is injective and each entry in a row occurs at most $K$ times. The column mask $D_s=\{p\in A_b:f(p,s)=h(s,z)\}$ has size $|A_b|/2+nd_{bs}/4\ge |A_b|/2-o(n)$. On it (9) gives $g(p,c)=f(p,s)g(a,z)$. These are exactly the hypotheses contradicted by [column masks §§2–7](../column-masks.md). The table there permits an arbitrary choice of its occupied cells.

## 4. The unsigned necessity of linear multiplicity

Suppose $N=O(n^2)$ and $\mathbb E 1_D K_3=o(1)$. We first get $m_D\to\infty$ in occurrence probability **on the whole graph family**. On bounded lists $W=+1$ on $A_b\cap A_s$ up to negligible errors. This uses $n/4+o(n)$ positions, and $Q=o(1)$ exhausts the positives. So $g(p,c)=f(p,s)g(a,z)$ on all of $A_b$ up to negligible errors there. The same table argument as in (8) applies with full masks, without favourability.

Now at a sampled root take $U_\omega=\{p\in A_b:W_\omega(p)=-1\}$. Conditional on this root a uniform representation has $s$ atoms at most $1/m_D$, with marginal $O(1/n)$. Truncate below a slow diverging threshold, losing negligible mass. By [fresh flip (5)](../fresh-flip.md), the vanishing mean of $|U_\omega\cap A_s|/n$ forces $|U_\omega|/n\to0$ in mean. In particular $Q\to1$ in this occurrence law.

If $m_D/n$ does not stay away from zero, retain a positive mass of occurrences with $m_D\le M=o(n)$ on a subsequence and remove holes $a,b$ left with fewer than $\alpha n$ occurrences for small fixed $\alpha>0$. Sample uniformly from the remainder. Conditional on $a,b$, the symbol $c$ has atoms at most $M/(\alpha n)=o(1)$, and its marginal atoms are $O(1/n)$. The set
$$
             V_{ab}=\{p\in A_b:g(a,P_b p)=+1\}
$$
has size $n/4+o(n)$ in mean by the cut estimate on $G$ at $B_b$ and the degree bounds. Almost all of it lies in the support of $G(\cdot,c)$ in mean by $Q\to1$. Draw $c,c'$ independently given $a,b$ and a fresh uniform label $y$. Both $T_y c,T_y c'$ are defined in $V_{ab}$ with probability at least $1/16-o(1)$ by Jensen and Latin uniqueness. A missing opposite cross costs at most $\mathbb E|V_{ab}\setminus G(\cdot,c)^{-1}(1)|/n=o(1)$ per direction by the same uniqueness. Repetition costs $o(1)$, while two occupied opposite crosses at distinct symbols cost $O(N M/n^3)=o(1)$ by the unconditional pair atom bound $O(M/n^2)$. This contradiction proves the assertion on $m_D/n$.

Finally [prism overlap (2)](../prism-overlap.md) applies to any sublist in the full square, giving
$$
       \left(n^{-4}\sum_\omega m_D^2\right)^2\le\nu .             \tag{10}
$$
Thus the vanishing unsigned average forces $\liminf\nu>0$ on this subsequence. This proves the first assertion of §1.


## 5. A short proof for a flat input sign

Assume $g$ flat, $N=O(n^2)$ and $\nu=o(1)$. Suppose one signed average vanishes on $D$. Equations (7)–(8) hold. Equation (10) gives $m_D/n\to0$ in occurrence probability. Thus $Q\to0$ in that law. For clarity, above $m_D>un$ the mass is negligible for each fixed $u>0$. On $m_D\le un$ the normalized sum of squares is bounded by $8u C^2+8\tau_g(C)^2$ by [opposite centres §3 (9)](../opposite-centres.md), where the tail term uses at most $n$ occurrences per $b,c$ or $a,b$. Send $u$ to zero and then $C$ to infinity. Hence (9) holds.

Take just the favourable occurrences, of positive mass, and use their own lists. Their sizes still escape every fixed bound. Indeed each retained root of favourable size at most $K$ either has $m_D\le J$ or is among at most $n^3/J$ roots for each fixed $J$. Apply (8) and then let $J\to\infty$. Retain entire favourable lists of size at least $l_n\to\infty$ slowly. Sample an occurrence uniformly there and draw an independent second representation at the same root. Use labels $s,j$ respectively, with internal symbols $t_s,t_j$. Use the masks of (9) on $A_b$, extended by zero off it. In probability inner products on the full row part we have
$$
                  \mathbb E|\langle U_s,Z_j\rangle|=o(1).         \tag{11}
$$
Indeed $U_s$ is $g(\cdot,t_s)$ times a bounded vector fixed by $b,s$, and the other vector is fixed by $b,j$. Each $b,s,j,t_s$ has atom $O(1/(n^3l_n))$ since $b,s,t_s$ determine the first occurrence. Truncate $g$ at $C\sqrt n$ and use the sum-of-squares bound $C^2$ per $b,s,j$, then the marginal $O(1/n)$ of $t_s$ for the tail.

But (9) on both occurrences gives $\langle U_s,Z_j\rangle=|D_j\setminus D_s|/n+o_{L^1}(1)$, since on this difference both nonzero signs equal $W_\omega$. Put $V_j=\{p\in A_b:F(p,j)=H(j,z)=1\}$. This set has size at least $n/8-o(n)$ in the mean lower bound by favourability. Equation (11) and (9) therefore give $\mathbb E|V_j\setminus A_s|/n=o(1)$, since on $D_s\cap V_j$ the sign $Z_s$ equals $+1$ off the errors. This is impossible by fresh activation, as in [fibre descent §3 (9)](../fibre-descent.md). Condition on the root and $j$, draw independent $s,s'$ and a uniform fresh symbol $v$. Both $T_s v,T_{s'}v$ are defined in $V_j$ with probability at least $1/64-o(1)$. An absent cross costs the displayed mean loss, a repeat costs $1/l_n$, and two present crosses at distinct labels cost $O(N/(n^2l_n))=o(1)$. This proves (1) for both signs under this hypothesis. The proof uses no iterative spectral descent. The rate on $N$ here is used for this last activation.

## 6. An adjacent flat sign

Suppose $f$ flat, $R=o(\sqrt n)$ and $\nu R^2=o(1)$. The case $h$ follows by exchange. Suppose one sign has vanishing average on $D$. We verify the hypotheses for the comparison argument in [flat centres §§3–6](flat-centres.md), specifying the changes for $R$ unbounded. The comparison and switch here use only (7)–(9), without requiring small global centre counts.

Take a slow $l_n\to\infty$ so that on $m_D<l_n$ equation (9) holds with negligible total error and the favourable mass there is negligible. On the other lists put $B^-=\{p\in A_b:W_\omega(p)=-1\}$. Testing $f(\cdot,s)$ against $1_{B^-}$ gives
$$
              |B^-\cap A_s|/n=|B^-|/(2n)+o_{L^1}(1).
$$
Indeed $s$ given the root has atoms at most $1/l_n$, so the truncated Bessel estimate applies with the diffuse label marginal. Errors use the original denominator. Put $J_{ij}=\{p\in A_b:F(p,s)=i,\ H(s,z)=j\}$ and $b_{ij}=|B^-\cap J_{ij}|/n$. By (7), $b_{11}=o_{L^1}(1)$ and the counted rows in $J_{10}$ must have $g(p,t)=-\sigma$. By the cut bound on $g$ and injectivity in $t$ at fixed $b,s$, at most $(1-d_{bs})/16+o_{L^1}(1)$ of the full row part is available there. On the large lists this gives
$$
        Q_\omega\ge(1+d_{bs})/2-o(1),\qquad
                  b_{10}-b_{01}=b_{00}+o_{L^1}(1).                \tag{12}
$$
The inequality uses $|B^-|/n=(1-Q_\omega)/4+o_{L^1}(1)$. On the small lists (9) gives $b_{10}=b_{01}+o_{L^1}(1)$ by the same cut bound in the two quadrants.

The test switch [one flat side §5](../one-flat-side.md) equates the **total** masses of $b_{10}$ and $b_{01}$ up to $o(n^3)$. A $10$ test at $p$ switches to the opposite triangle with middle row $p$, first row $T_bP_s p$, internal symbol $P_s p$ and outer symbol $P_b p$, tested at $a$. The label pair becomes $(s,b)\in D$. The inverse is the $01$ switch, and [opposite centres (6)](../opposite-centres.md) preserves $W$ except for $o(n^4)$ errors. This needs the whole graph family before the multiplicity split. Consequently on the large lists $b_{00}=o_{L^1}(1)$ by (12), and on $B^-$ we have
$$
                     f(p,s)=-h(s,z)=-\sigma g(p,t)                \tag{13}
$$
apart from $o(n^4)$ exceptions.

There is thus positive mass of favourable triangles satisfying (12)–(13) in mean, with $Q\ge1/2-o(1)$ after negligible deletions. By (10), $\mathbb E_\tau m_D R/n=O(R\sqrt\nu)=o(1)$, so we may require $m_D\le M_0=o(n/R)$. Here and below $M_0$ is an upper cutoff, distinct from the median $M$ in flat centres §5.

At bounded $R$ this is precisely the input to flat centres §§3–6. That argument only resamples **within** a selected family and uses its own multiplicities, the keys in §3 above, and the full host signs for fresh tests. In detail the smaller half of a fixed comparison bin around $q\ge1/2$ gives $(q-\epsilon)^2\le(15/32)B$ at a separated rank $k=o(M)$, and the larger half using (13) gives $B\le3/2-1/(2(q+\epsilon))$. The resulting gap at $\epsilon\downarrow0$ is strict for every $q\in[1/2,1]$.

For general $R$ apply the same restriction to the proof of [conflict packs §3](../conflict-packs.md). Its step 1 has just been supplied explicitly using $D$. In steps 2–4 the only use of this family is through the comparison, discrepancy, size cutoff and marginal bounds above. For $l=\lfloor\min(\sqrt n,n/M_0)\rfloor$ we have $l/R\to\infty$. In each kernel there, a conditional law with atoms $O(1/l)$ and marginal $O(1/n)$ has pair conflict expectation $O(N/(n^2 l))=o(1)$, by the total kernel weight at most $12N/n$. The same holds at size $\lfloor\sqrt n\rfloor$. This supplies all three sampling tests of those steps, including after any fixed conditional refinements. Thus the same incompatible bounds hold. Equivalently a pack of fixed level there would give $N=\Omega(n^2l)$. This proves the adjacent case.


## 7. A common dense set of labels needs no rectangle hypothesis

Suppose $N=O(n^2)$ and one shadow sign is flat. For every $S\subseteq Y$ of density bounded below,
$$
          \liminf_n\min_{\sigma}\mathbb E_{b,s}1_S(b)1_S(s)
                                                K_\sigma(b,s)>0. \tag{14}
$$
This strengthens the global conclusion but takes the minimum **after** averaging. It holds without a bound on $\nu$.

Indeed suppose a fixed sign has vanishing average on $S^2$. At each $p,t$ complement balance on $S^2$ follows by applying cut discrepancy to $g$ on the relabelled rectangle of eligible arms in $S$. This works at the prescribed sign because $p,t$ are fixed. Thus (7) holds there. For $E_S$ consisting of all edges with label in $S$, the repeated rectangles of [octahedron diamonds §§2–3](octahedron-diamonds.md) have all four entries in $S$ in the $XZ$ orientation. Every diamond comparison used there tests two labels from $S$, so (7) excludes failures up to $o(n^4)$ errors. In detail the two arcs $i\to j,k\to l$ of colour $b$ at $s$ give $p=i,\ r=k,\ a=l,\ t=P_s l,\ c=P_s k$. Both $F(p,s),H(s,P_b p)$ equal one. Equation (7) forces $W=+1$, giving the required opposite signs on the two pairs of endpoints. The activation and the odd product on the three pairs of arcs therefore give $\mathcal N_{E_S}=o(n^5)$. All edges of each selected triangle belong to $E_S$, so (10) holds with $\mathcal N_{E_S}/n^5$ on the right. Sections 5 and 6 now apply without other changes.

More locally still, in §§1–6 with an arbitrary graph inside $S^2$ one may assume the indicated octahedron estimate just for $E_S$. In (2)–(5) restrict $b$ to $S$ before squaring, retaining the indicator $1_S(b)$ in the matrix $A$. The constant part still uses the host cut bound. Equation (6) only counts rectangles with both labels in $S$ and (10) only uses $E_S$. This argument imposes no flatness condition on the signs of the restricted square itself.

## 8. An alternative balance test via one input product

A separate route uses the product family of [one product §1](one-product.md). Fix any dense $S\subseteq Y$. With operator norms on probability spaces suppose
$$
     \mathbb E_r\|U_r1_S\|_{\rm op}=o(1),\qquad
           U_r(p,b)=F_b(r)f(p,b)g(p,P_b r).                       \tag{15}
$$
The dual condition after interchanging $X,Z$ also suffices. At subcubic count (15) implies
$$
        \mathbb E_{b,s}1_S(b)|C_{bs}|=o(1),                       \tag{16}
$$
using the orientation of (2) for the indicated condition. Thus on $S^2$ signed balance holds for arbitrary graph weights. There is no assumption here on $\nu$ or on the singular tails of any individual shadow.

To see this let $V_r(p,b)=F_b(p)g(r,P_b p)$. The angle at $b$ gives
$$
 C_{bs}=-\mathbb E_r F_b(r)H_s(P_b r)
                     \langle V_r(\cdot,b),V_r(\cdot,s)\rangle
                                     +o_{L^1(b,s)}(1).
$$
A second use of the same flip gives
$$
  F_b(r)V_r(p,b)=-\tfrac12\left(F_b(r)g(p,P_b r)+U_r(p,b)\right)
                                                        +e_r(p,b),
 \qquad \mathbb E_r\|e_r\|_2^2=o(1).
$$
Here the matrix $2$-norm denotes normalized Frobenius norm. The first term in parentheses has vanishing operator norm uniformly in $r$ by injection and cut discrepancy of $g$. Restrict to $b\in S$, drop $H_s$ in absolute value, and use the operator times Hilbert–Schmidt bound on the matrix of inner products with $V_r$, whose normalized Frobenius norm is at most one. This proves (16).

In particular, at quadratic count, with (15) and one flat sign,
$$
       \boxed{\quad\liminf_n\mathbb E_{b,s}1_S(b)1_S(s)
                      \min_\sigma K_\sigma(b,s)>0.\quad}          \tag{17}
$$
For otherwise partition $S^2$ into two symmetric graphs by the minimizing sign. Apply (16) and its transpose, hence (7) with the minimizing sign on each graph. On every arc comparison of §7 both tests are available according to the value of $g(p,t)$, so failures still have total $o(n^4)$. Hence $\mathcal N_{E_S}=o(n^5)$ as before. Now one of the two graphs has positive density on a subsequence and §§3–6 contradict vanishing there. This is a minimum **inside** the average, with no external hypothesis on repeated rectangles.


## 9. When a vanishing bit forces a vanishing sum on the same pairs

Assume $N=O(n^2)$ and fix $S$ as in §8. Under either of the following hypotheses, for every sequence of symmetric graphs $D\subset S^2$,
$$
  \mathbb E 1_D\min_\sigma K_\sigma=o(1)
                  \quad\Longrightarrow\quad
                      \mathbb E 1_D K_3=o(1).                    \tag{18}
$$

* One shadow sign is flat and (15) holds, or its dual holds.
* One product family $U_r1_S$ or its dual is flat **in mean** as in [one product (2)](one-product.md). No individual sign is required to be flat in this case.

Consequently (17) holds under either hypothesis, by [marked reversals (1)](../marked-reversals.md) with all rows and the mark set $E_S$. The implication also works on every subsequence. In particular with any fixed $c>0$ the mass of pairs in $S^2$ where $K_3\ge c$ but $\min K_\sigma\le\epsilon$ vanishes as in (1). The event that *both* signs are small is left open without a further hypothesis such as the small rectangle count.

Partition a contrary graph by the minimizing sign. We may assume one fixed sign, positive density and $\mathbb E1_D K_3$ bounded below, on a subsequence. By exchanging inputs take (15) in its displayed form. Product flatness in mean implies (15) by truncation, so §§3 and 8 apply. If $Q\to1$ in the occurrence law of $D$, the discrepancy mass is negligible and so is $\mathbb E1_D K_3$. Indeed orient the two eligible labels at $t$ by their occupied cross. For either order to give two positive crosses requires $W=-1$ by the flip at $s$, up to $o(n^4)$ errors. All three outer holes in this orientation follow from the three angle rules, with at most $n$ extensions per faulty angle. We prove $Q\to1$ below.

### 9.1. The first hypothesis

On $m_D\ge\alpha n$ for fixed $\alpha>0$ the mean discrepancy vanishes. At each root test on $B^-=\{p\in A_b:W=-1\}$, common to all its representations. There (7) forbids $F(p,s)(1+\sigma g(p,t))=2$. In its expansion
$$
                  4\,F(p,s)1_{g(p,t)=\sigma}
                       =1+f(p,s)+\sigma g(p,t)+\sigma U_a(p,s)
$$
the three nonconstant terms are negligible when summed over $B^-$ and the list at the root and normalized by $n^2$. The first two errors are uniform by cut and the injections. For the last, each $a$ supports at most $n/\alpha$ such roots by the $n^2$ occurrence bound, so (15) suffices in the total denominator $n^4$. Thus $Q=1+o(1)$ there in the unconditional error convention.

On the favourable orders $m_D/n$ stays away from zero in probability. Otherwise retain positive mass at $m_D\le M_0=o(n)$. For $g$ flat, §5 from its small-$Q$ estimate through (11) applies there. Its second draw uses the favourable members of just those lists. For an adjacent flat sign, §6 through (13) applies on **all** graph triangles before the upper cutoff. The contrary favourable subfamily now supplies this cutoff instead of (10) and the residual comparison gives the same contradiction. Exchanging inputs at this step preserves the graph, $d_{bs}$ and $Q$, and only uses balance already proved. Thus almost every favourable occurrence has $Q=1+o(1)$.

For an unfavourable order the reverse is favourable off negligible pairs. The $10$ switch in §6 shows $b_{10}=o_{L^1}(1)$ there as well, since these discrepancies inject up to vanishing errors into the reverse discrepancies. In the adjacent case we may orient the inputs to take $f$ flat. On the large lists (12) and (7) now give negligible $b_{00},b_{01},b_{11}$. On the small lists (9) gives $b_{10}=(1-d_{bs})/16+o_{L^1}(1)$, precluding a positive unfavourable mass. In the input-flat case any positive mass of discrepancies would have to survive on $m_D/n\to0$ after selection, by the first paragraph. There $Q=o(1)$ in mean by the estimate of §5, giving (9) and the same impossible lower bound on $b_{10}$. This proves (18) in the first case.

### 9.2. The second hypothesis

Here we use the longer descent in [one product §§2–7](one-product.md). We give the localization details since in that proof the final contradiction uses a fact about a common set of labels that is unavailable on $D$.

1. Choose $v=n^{o(1)}\to\infty$ so slowly that the two small-list estimates before (3) in that note hold with $m_D$ on the $D$ family. These are precisely (8) and the second moment in §3 at every fixed cutoff. Uniform integrability in mean implies the head bound there at $\lfloor n/v\rfloor$ by truncation at $C\sqrt n$ followed by $C\to\infty$. The spread and product test in its §2 use **all** labels in $S$ for the projection pairing, independently of any graph restriction. Thus $B_f(i)B_g(j)=o(1)$ when $ij=o(n/v)$.
2. In its §3 the matrix with columns indexed by selected labels at $a,b$ is still supported inside $S$, and there are at most $n/v^{16}$ distinct outputs among lists with $m_D>v^{16}$. The rank test and the conditional mean bound (6) there are unchanged. Its (7) only needs the first baseline of (7) here. Both common-sign exclusions, the median estimate and the descent of its §4 allow arbitrary selections with joint triangle atoms $O(n^{-3})$. At fixed $b,c$ either internal $s$ or internal $t$ still determines the triangle. Thus the projection bound (14) there and the same sixteen iterations apply. This excludes every positive mass with $Q$ bounded strictly between zero and one.
3. By baseline exhaustion from below, $Q$ has negligible negative part. Split the graph triangles into $Q=o(1)$ and $Q=1+o(1)$ in mean. If the low part is negligible we have finished. If it has positive mass, then a positive mass of it is favourable. Otherwise the reverse of almost every low occurrence is on a favourable pair with at least $n/8-o(n)$ reverse occurrences, nearly all high in total pair count. This contradicts the switch in [opposite centres §2 (8)](../opposite-centres.md), whose proof only needs (9) on the low family and $W=+1$ up to negligible errors on the high family. This replaces the invocation of marked reversals in one product §5.
4. On the resulting low favourable family $v^{16}<m_D<n^{2/3}$ outside negligible mass as in one product §§3,5. The proof of [fibre descent §§2–4](../fibre-descent.md) uses exactly the two baseline implications on the original list, the occurrence atom bound and the injective list keys. At fixed $b$ the conditional law in its (6) only uses the retained entries at each root, and the bound there uses $m_D$ before thinning. It gives the same head on $g$ at $\lceil n^{1/8}\rceil$, hence the vanishing head on $f$ at $\lceil n^{1/2}\rceil$. In one product §6 use the entire $D$ family in the switch, since $D$ is symmetric. The tests at fixed $b$ of the projected product against $f$ just zero the disallowed columns $s$ of that product. The injective rectangle and nuclear norm bounds are unchanged. Restrict only after proving the squared difference estimate on $00$. The low-family squared sum then forces (18) of that note. Its §7 uses (6) there on an arbitrary subfamily and two fresh common-sign exclusions, giving the same contradiction.

This proves (18) under the second hypothesis. No descent step is inferred merely from a vanishing average on $S^2$ when the actual assumption is a vanishing average on $D$.


## 10. Tests and limits of the method

[DATA] [check_pair_centres.py](check_pair_centres.py) checks (2)–(6) on 114 boards including 4,560 ordered label pairs. There were 5,383 nonzero signed differences out of 9,120 cases before averaging, 912 truncations including 244 with entries exceeding one in absolute value, and 456 graphs with 4,348 triangle occurrences for the restricted prism test. The additional product calculation checked 2,632 ordered pairs with explicit costs for 4,834 bad flip slots including repetitions. The tests of [octahedron diamonds](check_octahedron_diamonds.py), [flat centres](check_flat_centres.py) and [one product](check_one_product.py) were rerun as well. These checks do not certify the limiting arguments.

[OPEN] A graph of small unsigned pairs forces linear multiplicity and many repeated rectangles. To apply the three-arc obstruction one needs repeated **active** rectangles with entries $s,c,b,d$ for which $sb,sc,sd$ all lie in the graph. The Cauchy step at a common outer label in the prism proof can instead put all four entries into the same neighbourhood. For a bipartite graph this does not supply the required star. Exact finite-group reasoning is also not a consequence of a large octahedron count. The inverse theorem in [Gowers–Long, Theorem 1.9](https://arxiv.org/abs/1904.08732) gives a metric approximation. See also [Green](https://arxiv.org/abs/1911.11866) for the obstruction from rounding. Neither input by itself licenses use of an exact multiplication table.
