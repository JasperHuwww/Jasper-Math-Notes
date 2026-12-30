# Reconstructing binary coordinates from large Pasch counts

[PROOF, provisional hand proof] The argument for a single host is independent of the analytic projection and the four-position theorem. Related work on near-associative quasigroups includes the 99-percent result attributed to E. Levi in [Gowers–Long, p. 2](https://arxiv.org/pdf/1904.08732#page=2), there cited as private communication, and the work of Drápal cited in that paper. We need an elementary abelian target, control of individual good rows and a linear loss in the global defect. We prove the statements used here directly. No priority claim. For background on the maximum Pasch problem see [Grannell and Lovegrove](https://grannell.net/Papers/maxpasch.pdf).

## 1. The translation metric

Let $X$ be an arbitrary Steiner triple system on $n$ points, $\mathcal B$ its blocks and $P$ its number of Pasches. Write $D_B$ for the number of Pasches through $B$. Adjoin $0$ and use a loop on $X^+=X\cup\{0\}$ of order $m=n+1$ by taking the third point on distinct nonzero inputs, $x*x=0$ and $0*x=x*0=x$. Its translations $T_x$ are involutions and any two distinct translations are at normalized Hamming distance one. Let
$$
     d(x,y)=\operatorname{dist}(T_x T_y,T_{x*y}),\qquad
     e_x=\mathbb E_y d(x,y),\qquad e=\mathbb E_x e_x .
$$
The distance is bi-invariant. If one input is zero or both are equal then $d=0$. Otherwise for $B$ their unique block
$$
                 d(x,y)=(n-3-D_B)/m.                             \tag{1}
$$
Indeed the identity $x*(y*z)=(x*y)*z$ holds on the four-element subloop. Off this subloop, with the middle row $x$, middle column $x*y$, middle symbol $y$ and other row $z$, it is precisely the nontrivial completion counted in [Pasch profile (2)](pasch-profile.md). Therefore
$$
          e=\frac{n(n-1)(n-3)-24P}{(n+1)^3}.
$$
In particular $P\le n(n-1)(n-3)/24$. This proof of the bound also gives the individual errors. The near-maximum regime here means $e=o(1)$ relative to this universal bound, with no assertion of its attainment at every order.

## 2. A finite reconstruction

Take $\tau=1/100$ and $\kappa=1/100$. Suppose $e\le 10^{-7}$. Call $x$ good if the fraction of $y$ with $d(x,y)>\tau$ is at most $\kappa$. Write $A$ for the good indices in $X^+$, including zero, and $r=1-|A|/m\le e/(\kappa\tau)\le 1/1000$. Then there is a binary vector space $G$ of order $M$ and an injection $\psi:A\to G$ with
$$
 \begin{split}
 &\psi(0)=0,\qquad
  m(1-r)\le M\le m(1+40000e),\\
 &x,y,x*y\in A,\ d(x,y)\le\tau
           \ \Longrightarrow\ \psi(x*y)=\psi(x)+\psi(y).          \tag{2}
 \end{split}
$$
For each good $x$ at most $(e_x/\tau+2r)m$ choices of $y$ fail the hypotheses in the second line. Thus the number of failed ordered pairs including all bad first inputs is at most $(e/\tau+3r)m^2$.

**Separation.** For a word $g$ of length at most four in good translations and a uniform $z\in X^+$, follow the corresponding successive loop products starting at $z$. Each intermediate point is uniform. At all but $4(\kappa+r)$ fraction of starts, each required transition has error at most $\tau$ and the endpoint is good, by a union bound (the endpoint alone costs $r$). Hence $gT_z$ is within $4\tau$ of the translation at the good endpoint. For any two words of length at most four use a common successful start. Consequently their distance is at most $8\tau$ or at least $1-8\tau$. On all such words distance less than $1/2$ is an equivalence relation by the triangle inequality and this gap.

**Multiplication.** Every word $g$ of length at most four is within $4\tau$ of a word of length at most two. Choose a good successful start $z$ and the good endpoint $w$, then use $T_w T_z$. Take classes represented by words of length at most two. Multiply representatives and shorten as above. The product is well-defined since changing two representatives costs at most $16\tau$ by bi-invariance and the two shortenings cost at most $8\tau$ more. Associativity follows by comparing both bracketings to the same unshortened product of three representatives. Each bracketing costs at most $8\tau$, even if the unshortened product has length six. The empty word supplies an identity and reversing a word gives its inverse. This defines a finite group $G$. Set $\psi(x)=[T_x]$. These classes are distinct, preserve the identity and satisfy the implication in (2), initially with the group operation written multiplicatively.

**Size and commutativity.** Put $S=\psi(A)$. For every $g\in G$ use a length-two representative. For at least $(1-2\kappa-2r)m$ choices of $z$, both start and endpoint are good and both transitions succeed. Thus $g\psi(z)$ is the endpoint class, by the gap and the shortening estimate. Summing $|S\cap gS|$ over $G$ gives
$$
             M\le |S|^2/((1-2\kappa-2r)m).
$$
Hence $|S|/M>3/4$. Every element of $S$ squares to the identity. For fixed $s\in S$, more than half of $G$ consists of $t\in S$ with $st\in S$. Each such $t$ commutes with $s$, so its centralizer (that of $s$) is the whole group. The set $S$ generates $G$, which is therefore elementary abelian.

To improve the size estimate observe that each $w\in G\setminus S$ admits at least $2|S|-M\ge0.9m$ ordered representations as a sum of two elements of $S$. Each such pair must fail the implication's hypotheses. Since the total number of failures is at most $(e/\tau+3r)m^2$, we have $M-|S|\le(e/\tau+3r)m/0.9$. This proves (2). In the case $A=X^+$ the same calculation gives $m\le M\le(1+112e)m$, since then $r=0$. No injection of discarded elements is required or claimed.

## 3. Consequences for one arbitrary near-maximum system

For a sequence with $n\to\infty$ and $e=o(1)$, **without any uniformity at individual points**, the following hold.

1. After removing $O(en)$ points, the others inject into the punctured binary space of order $M-1=n+O(en)$ so that all but $O(en^2)$ blocks are binary lines there. Conversely, all but $O(en^2)$ of the lines arise. Indeed each failure in (2) costs an ordered pair, and the total sizes of the two systems differ by $O(en^2)$. Keep only the common lines.
2. Every positive-density subset of blocks contains $\Omega_\delta(n^3)$ four-block sets on **at most seven** points. In fact it contains this many Pasches. Orient the retained blocks and apply the abelian matched square bound of [product steps §2](product-steps.md) to their ordered pairs in $G$. In a binary additive table the other entries also agree. Nontrivial hits on the retained blocks are six-point Pasches by the Steiner distinctness check, with bounded multiplicity. There are at most $M^2$ trivial hits.
3. At vanishing cubic count on **exactly seven** points the sharp block density is $1/2+o(1)$. For the upper bound apply [projective sails (1)](projective-sails.md) to the retained lines in $G$. A fixed positive excess above half gives a cubic number of sails in the common subsystem. For the lower bound choose an alternating form of radical dimension at most one on $G$, and keep the common lines taking value one. Their density is at least $1/2-O(e+1/n)$. The sail and different-outer-symbol exclusions of projective sails §§1–2 hold on this subsystem.

The sail-free extremum with zero such sets differs from $1/2$ by $O(e+1/n)$ in either direction by the same calculation. The construction is free of all exact-seven sets, while the upper bound needs only absence of sails. For the cubic upper implication one can retain the quantitative inequality of projective sails (1) with the actual retained size and ambient order $M-1$.

All three deductions here are local hand proofs. Only the ordinary abelian square count in item 2 invokes a removal input. They concern arbitrary systems in the near-maximum Pasch regime. No claim follows for arbitrary systems with just a small fixed positive proportion of the maximum.

## 4. A product criterion stated entirely with Pasch counts

[CONDITIONAL on biased defects] Now take a product of Steiner systems of arbitrary orders $n_i$ with growing minimum. Use $e_i,e_{i,x}$ of §1 for its factors. Suppose
$$
     \max_{i,x} e_{i,x}=o(1),\qquad \sum_i(e_i+1/n_i)\le C.       \tag{3}
$$
Then the candidate gives uniform cubic matched counts at any fixed positive ordered density and the exact-seven threshold
$$
                 \frac{8P^2}{|\mathcal B|\sum_B D_B^2}+o(1)       \tag{4}
$$
among unordered blocks of the **product**, using its own Pasch counts in (4). In (3) the sum condition is equivalent to a positive lower bound on $P/N^3$ for the whole product under the other assumptions, with $N=\prod n_i$.

Indeed (2) applies with **no** discarded point for large indices. Use $G_i$ as the ambient binary space of order $M_i$. The actual system embeds on a subset of its nonzero points with at most $112 e_i(n_i+1)$ missing points. In these coordinates the actual nonadditive rate $\theta_i$ of the ordered table, counting the diagonal, is $O(e_i+1/n_i)$ by (2). The maximum conditional rate $\gamma_i$ on any present letter is $O(\max_x e_{i,x}+1/n_i)$ by the individual bound and Steiner symmetry. Use [biased defects §1](biased-defects.md) on the marked oriented triples in the full ambient product. Its order is $O_C(N)$ by (3), and its projected counts satisfy those hypotheses. This proves the claimed matched input.

We detail the minor modifications in [defect seven](defect-seven.md) to allow missing points.

* Use $\rho=\prod(1-\theta_i)$ on the actual tables. The different-symbol argument is unchanged because addition is tested in the ambient binary spaces and the uniform free row is taken on present letters. The per-cell dichotomy and the product proof of [Pasch profile §§1–4](pasch-profile.md) likewise apply unchanged.
* In the sampling of a fixed binary source regard an image line as legal exactly when all three images are present and are an additive block. The probability of failure on any fixed line is $O(e_i+1/n_i)$ by the ambient size bound and the defect rate. Given a fixed legal line, for a different source line meeting it, the shared image is present. The new generator can be missing with probability $O_D(e_i)$, and the pair can be defective on present points with probability $O_D(\gamma_i)$. A nondefective present pair forces its sum to be present. For a disjoint source line first expose its first generator, charging possible absence, then use the same estimate. Thus (2) of defect seven holds with $O_D(\gamma_i+e_i)$, and the mean deviation there is $O_D(e_i+1/n_i)$. The product squared-error sum is still $o(1)$. The basis-image atom bound uses the ambient orders and the same bounded sum. In the lower example a uniform legal pair is within $O(e_i+1/n_i)$ in total variation of the ambient distinct pair. This proves the transfer and (4).

Finally, by (2) of Pasch profile the mean $p$ on a factor is $(n_i^2+24P_i)/n_i^3$. Its deficit from one is exactly
$$
       3/n_i-3/n_i^2+(1+1/n_i)^3 e_i .
$$
The mean multiplies across factors and for the whole product it is $1/N+24P/N^3$. Under the first condition of (3) the largest individual deficit tends to zero, proving the equivalence by taking logarithms. A group size comparable only up to a fixed factor per coordinate would not suffice in this argument.
