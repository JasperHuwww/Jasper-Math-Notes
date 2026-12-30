# Small cyclic sections in full Steiner pair designs

[Proof, provisional, priority independent review] This transfers the approximate sections of [circle stars §§2–4](../circle-stars.md) to **full pair designs**, including both triples and five-sets. The base is affine, the two ordered matching tests exchange their potential values at opposite lines, and the approximation occurs only in the exclusion proof.

## 1. Statement

For every fixed integer $r\ge3$ there are constants $c_r>0$ and $C_r<\infty$ with the following property. At every sufficiently large admissible order $N$ there exists a full $S(2,r,N)$ with a $C_r$-colouring of all its blocks for which the total number of monochromatic four-block sets on at most $4r-5$ points is at most
$$
                  N^3\exp(-c_r\log N/\log\log N).                \tag{1}
$$
This is a fixed but large palette. The logarithm in the denominator of the exponent is still present. The transversal bound for prime powers is elementary. Section 7 covers other block sizes. For the every-order completion use the near-complete case of [Keevash, Theorem 1.4](https://arxiv.org/pdf/1401.3665#page=2) as in [anchored stars §6](anchored-stars.md).

## 2. Simultaneous exact interpolation and small external errors

Let $V=\mathbb F_r^d$, $M=r^d$, $q=1+r!\,K d$ with $K$ a sufficiently large fixed integer, and $A=\mathbb Z/q$. All integer factors from 1 through $r$ are units in $A$. For $a\in A$ write $|a|_q$ for distance to zero in the cyclic metric. Fix a small constant $\eta>0$ depending only on $r$. There is an abelian group $W$ of size $q^{O_{r,\eta}(d)}$ with evaluations $w\mapsto w(u)$ in $A$ for $u\in V$. It contains constants and has the following properties.

* Substitution $u\mapsto z+\lambda(u-z)$, $z\in V$, $\lambda\in\mathbb F_r^\times$, acts by a specified invertible additive map $D_{z,\lambda}$ on $W$.
* For every affine line $B$ and vector $v\in A^B$ there is a fixed choice $R_B(v)\in W$ with
$$
          R_B(v)(p)=v_p \quad(p\in B),\qquad
          |R_B(v)(u)|_q\le\eta q\quad(u\notin B).
\tag{2}
$$
Consequently restriction to $B$ is onto, and has a kernel $W_B$ preserved by $D_{z,\lambda}$ whenever $z\in B$.

Here are full details. Take $m=\lceil C d\rceil$ independent uniform linear maps $\ell_j:V\to\mathbb F_r$, with a large constant $C=C(r,\eta)$. Take $W$ to be the formal constant and $m$ independent formal functions $\mathbb F_r\to A$ vanishing at zero, evaluated by adding the constant to the sum of the functions at $\ell_j(u)$. Under substitution, compose the functions with $a\mapsto \ell_j(z)+\lambda(a-\ell_j(z))$ and move their values at zero into the constant term. The inverse uses $\lambda^{-1}$. These identities hold for formal elements even without injective joint evaluation.

For every line choose a nonzero direction $h$. Separate the list of forms into those with $\ell_j(h)=0$ and those with $\ell_j(h)\ne0$, keeping the original order in each. Both lists have at least $q$ elements simultaneously for all lines with probability tending to one, by a binomial lower tail and a union bound over at most $M^2$ lines, taking $C$ large. For fixed $p\in B$ and $u\notin B$ the variables
$$
                    r[\,\ell_j(u)=\ell_j(p)\,]-1
$$
are independent, centred, with range of length $r$, even conditional on the entire list of values at $h$ for this line. Indeed $u-p,h$ are linearly independent. Thus simultaneously for both lists of every line, for every such $p,u$ and every prefix of length at most $q$, their sum has absolute value at most $\eta q/(r+1)$ with probability tending to one when the ratio $q/d$ is sufficiently large in terms of $r,\eta$. Thus take
$$
                          q=1+r!\,K d
$$
with a sufficiently large fixed integer $K=K(r,\eta)$, then take $C$ large enough in terms of this choice. Indeed for any such prefix the failure probability is at most $2\exp(-2\eta^2q/((r+1)^2r^2))$ by the bounded-variable exponential moment bound, and the number of tests is $O_r(M^3 q)$. This uses the conditional argument for each fixed line separately, followed by the union bound. Fix forms satisfying both requirements.

Write $\bar v=r^{-1}\sum_{p\in B}v_p$. A prefix of the list constant on the line, using any fixed $p\in B$ in the displayed summand, contributes $r-1$ per term at each point of $B$. Take length representing $\bar v/(r-1)$ modulo $q$. For each $p\in B$ take a prefix of the nonconstant list with length representing $(v_p-\bar v)/r$ modulo $q$, using that $p$ in the summand. All lengths are in $[0,q-1]$. Each such term restricts on the line to $r1_p-1$ since a nonconstant affine function on a line is bijective. The latter lengths sum to zero modulo $q$ and therefore these contributions together give $v-\bar v$. Adding the constant-list contribution proves (2). All these sums lie in $W$ by moving each scalar offset into the formal constant. No linearity of the choice of section is required.

## 3. Point data and the colour

Give each affine line $B$ a fixed order of its $r$ points. For a pivot $z\in B$ choose a reference $c_B=c_{z,B}\in B\setminus\{z\}$. Index the leaves by $i\in H=\mathbb F_r^\times$ via $p_i=z+i(c_B-z)$. Fix a bijection $\tau:H\to\{1,\ldots,r-1\}$. Use every permutation $\pi$ of $H$, with a plus and a minus channel. Write $J=(r-1)!$.

Every actual point above $p$ has these independent $W$ coordinates.

* One sail coordinate $L_p$.
* Two potentials $P_p^{\pi,+},P_p^{\pi,-}$ for each $\pi$.
* For each $\pi$ and both signs, $r-1$ incident coordinates. In a block $B$ they are designated $X_{p,z}^{\pi,\pm}$ for the $r-1$ other points $z$, by rank of $z$ in $B\setminus\{p\}$. These are relative addresses in a list of fixed length, not new coordinates for every base point $z$.

In total there are $s=1+2rJ$ coordinates and a fibre has size $b_0=|W|^s=\exp(O_r(d\log d))$. In a block $B$ first prescribe the restrictions of all these coordinates to $B$. For each coordinate in its numerical list order, and each point of evaluation in $B$, require the resulting $r$ readings across the actual points of the proposed block to be values of one affine polynomial with assigned integer roles $0,\ldots,r-1$ in the order of $B$. Any two inputs determine these selected values exactly since role differences are units. In particular every restriction appearing in the following equations is known.

Colour by binning **all** $sr^2$ selected entries into a fixed number $H_0$ of consecutive intervals partitioning $A$, of sizes differing by at most one. For each colour let $U$ be the set of one representative per displayed bin in its record. Every selected value differs from one of the at most $sr^2$ representatives by at most $q/H_0+1$ in cyclic distance. In any other block of this colour, **any** of its selected entries is equally close to some element of this same set. We will not require the numerical addresses to agree across different blocks.

## 4. Corrected affine tests

At fixed selected data, any raw expression $F\in W$ below has a known restriction to $B$. Put
$$
                     F^\circ=F-R_B(F|_B)\in W_B .
$$
Each test requires the $r$ corrected expressions, one per point of $B$, to be evaluations of one affine polynomial with values in $W_B$. Equivalently for roles $0,\ldots,r-1$ they have the form $a+t b$ with $a,b\in W_B$. Any two roles determine all, since differences are units modulo $q$.

In the sail test use roles $t=0,\dots,r-1$ in the order of the line, with raw expressions
$$
                       L_p-t^2 D\,\mathbf1.
\tag{3}
$$
Here $D\in A$ depends only on the colour and $\mathbf1$ is the constant unit. In tests at $z,\pi$ the pivot has role zero. Use the following raw expressions, where $C\in A$ is another constant depending only on the colour.
$$
\begin{array}{c|c|l}
 &\text{role}&\text{raw expression}\\ \hline
 +,\ z &0& P_z^{\pi,+}-P_z^{\pi,-}(c_B)\mathbf1+C\mathbf1\\
 +,\ p_i &\tau(i)& D_{z,\pi(i)}X_{p_i,z}^{\pi,+}\\
 -,\ z &0& P_z^{\pi,-}-P_z^{\pi,+}(c_B)\mathbf1+C\mathbf1\\
 -,\ p_j &\tau(\pi^{-1}(j))&D_{z,\pi^{-1}(j)}X_{p_j,z}^{\pi,-}.
\end{array}                                                       \tag{4}
$$
Use all pivots. These tests are exactly completable. At each point each list entry occurs once as the free $W$ coordinate of a test. All subtracted scalar readings in the pivot expressions are already selected. Conditional on the restrictions, each raw expression is an invertible linear change of its own remaining coordinate followed by a known translation. Correcting it gives a bijection from the fibre of its prescribed restriction to $W_B$. The chosen roles therefore determine all missing actual points from any two. Every pair of points in different fibres has a unique completion since two base points lie on exactly one line.

## 5. Exclusion by fixed offsets

We use the following elementary avoidance principle. For a fixed finite set of integer relations
$$
                      e T \simeq \sum_j a_j u_j
$$
with bounded integer coefficients, $e\ne0$, and $u_j$ from a set of bounded cardinality, one can choose $T\in A$ avoiding all of them to distance at least $\xi q$, for some fixed $\xi>0$ and all large $q$. Indeed for fixed right side, at most $|e|(2\xi q+1)$ residues fail, since multiplication by $e$ has fibres of size at most $|e|$. Choose $\xi$ small enough for a union bound over all patterns and assignments. Here all bounds are in terms of $r$ alone. First take the resulting $\xi$, then choose $H_0$ large and $\eta$ small so that every error below is less than $\xi q$ for large $q$. This order is consistent since $|U|\le sr^2$ is independent of $H_0$.

For a sail with projected transversal $B$ and external centre over $w$, let $a,b,c$ be the roles of the hits. Evaluating (3) at $w$ gives affine values at those roles up to the quadratic shift and errors at most $\eta q$. In a monochromatic sail each of the three $L_p(w)$ is selected in its spoke and hence lies near $U$. Using the coefficients $(b-c,c-a,a-b)$ to annihilate the affine terms would give
$$
     \big((b-c)a^2+(c-a)b^2+(a-b)c^2\big)D
           \simeq (b-c)u_1+(c-a)u_2+(a-b)u_3 .
$$
The integer coefficient is nonzero by the Vandermonde determinant. Choose $D$ to avoid all these relations. The error is at most $3r(\eta q+q/H_0+1)$. If $w$ belongs to the projected transversal, each spoke has that same projection by the pair property and transversality. This belongs to the single-line exception.

For two actual blocks over distinct lines $B,E$ at the same actual pivot over $z$, take any two disjoint crosses and extend their partial matching to a permutation $j=\pi(i)$ in the leaf indices from the two reference points. Evaluate the plus test over $B$ at $c_E$ and the minus test over $E$ at $c_B$. Both evaluations are external. At zero the two raw readings sum to $2C$, by exact cancellation of the two potentials at the same actual point. At each matched leaf the two raw readings are
$$
                 X_{p_i,z}^{\pi,+}(p'_{\pi(i)})
                    +X_{p'_{\pi(i)},z}^{\pi,-}(p_i),
$$
since the substitutions carry the opposite reference to the mate. The roles on the two sides agree. At both successful crosses the summands are selected on the completing line, which contains both base endpoints, so each lies near $U$. The sum of the corrected tests is affine. At the two distinct roles $a,b$ of the successful crosses its intercept would give
$$
             2(b-a)C \simeq b(u_1+u_2)-a(u_3+u_4).
$$
The error is at most $6r(\eta q+q/H_0+1)$ by applying the interpolation relation with integer coefficients to the values at $0,a,b$. Choose $C$ avoiding all these relations, proving the exclusion. No ordering of the two original blocks is needed since both tests are present in every block.

## 6. Completion

By [design stars §1](design-stars.md) every remaining transversal monochromatic target contains an angle over a single line. Its total cost is $O_r(M^2 b^3)=O_r(N^3/M)$ for fibre size $b$, also when an independent extra transversal factor is included everywhere and ignored in the colouring. The proof used the true shadow of the complete system on pairs from distinct fibres. No later filling changes those pairs.

For given admissible $N$ take $d=\lfloor c_*\log N/\log\log N\rfloor$ with $c_*$ small enough that $b_0\le N^{1/2}$. Apply [anchored stars §6](anchored-stars.md) with $b=b_0 A_0 u$ in the notation there for the fixed padding factor and the variable one. Only the extra order $A_0u$ must admit a transversal design of block size $r$, since the primary table on $b_0$ was proved above. Insert the common subsystem and the enlarged fibre decompositions. Their total number of blocks is $O_r(Mb^2)$, costing $O_r(N^3/M)$ further targets by the angle bound. This proves (1).

The construction also works for $r=3$ with no implicit assumption that $3$ is invertible in the base field. The polynomial constraints and sections use the separate ring $A$, where $2$ and $3$ are units.


## 7. Removing the prime-power restriction on block size

[Proof modulo Wilson and the completion input] For arbitrary fixed $r\ge3$, choose a sufficiently large fixed prime power $R\equiv1\bmod r(r-1)$ by taking powers of a prime larger than $r$. Fix an $S(2,r,R)$ by [Wilson](https://www.sciencedirect.com/science/article/pii/0097316575900679). Use the affine lines of size $R$ in $\mathbb F_R^d$ and refine each by that fixed system, so every pair still belongs to exactly one refined block. Use §2 with $R$ in place of $r$, including in the modulus. Keep the $r$ actual positions of a refined block, but select all their readings on the **whole** line. Every correction uses this entire line and its kernel.

Use a reference point on the full line through each pivot, and index leaves on that line by $\mathbb F_R^\times$. Use all permutations of this larger index set and a bijection $\tau$ to the integers $1,\dots,R-1$. Apply (4) only at the actual leaves. Each test still uses $r$ distinct roles with invertible differences. Two crosses always extend to a permutation of the full leaf sets. Their two roles agree across the tests even when the unused roles differ. The two affine polynomials are still evaluated on one common ring. The palette and the avoidance bounds change only by fixed factors. With the larger role range use $R$ in place of $r$ in the error bounds.

If two matched blocks project into the same full line, charge the angle to that line. A full line contains constantly many refined blocks, so their tables on $O_R(b)$ points have $O_R(b^3)$ angles in total. For a sail with projected centre on the full line of the transversal, all spokes also project into that line since they contain the centre and a distinct projected hit. The number of full lines is $O(M^2)$. Thus the same exception estimate and completion prove (1) at every fixed block size.

