# Repetition and singular values on activated prisms

[PROOF, provisional hand proof] The multiplicity below belongs to **pairs of outputs at fixed inputs**. It is different from the number of representations at one missing tip, and different from the multiplicity of the unrestricted rectangle. In particular the middle-window exclusion for single triangles in [adaptive triangles](../adaptive-triangles.md) does not apply to it.

## 1. Counting conventions and two masks

Use the half regime of [pair centres §1](pair-centres.md), with $N=o(n^3)$ unless stated otherwise, and $R=1+N/n^2$. A record consists of the following actual triples
$$
 (a,i,t),(x,j,t),(x,i,v),\qquad
 (a,l,u),(p,j,u),(p,l,v),\qquad (p,i,w).                         \tag{1}
$$
Take any sublist of distinct ordered records. No holes or label marks are required. At fixed $t,u$ write
$$
 J=\{k:t,u\in B_k\},\qquad X_k=T_k t,\quad S_k=T_k u\quad (k\in J).
$$
Then $x=X_j,p=S_j$. The partial map $i\mapsto l$ is injective, given by $P_l T_i t=u$. In each fibre $t,u$ a position $(i,j)$ determines the record. Each of $v,w$ is separately injective on each row and each column of this partial table. For fixed $i$ use $v=P_i X_j,w=P_i S_j$, and for fixed $j$ use Latin uniqueness at $X_j,S_j$. Define
$$
 m=m_{tu}(v,w)=\#\{\text{records at }(t,u,v,w)\},
 \qquad B_{vw}=\{k\in J:g(S_k,v)\ne g(X_k,w)\}.
$$

Let $A=A_{tu}$ be any zero-one matrix in $i,k$ supported on $k\in J$ such that
$$
       A(i,j)=1\text{ on records},\qquad
       \sum_{\rm records}\sum_{k\in B_{vw}} A(i,k)=o(n^5).        \tag{2}
$$
Two examples will be useful.

* Take the incidence matrix of the records themselves, or enlarge it to all $i,k$ for which $l$ exists and $P_i X_k=P_l S_k$ with both sides defined. Indeed the flips at $l,i$ give
$$
          g(S_k,v)=-g(S_j,P_l S_k)=-g(S_j,P_i X_k)=g(X_k,w).
$$
For an exception at $l$, prescribe $(l,S_j,S_k)$ and then $i,u$. The two images at $l$ give $X_j,X_k$ by inversion under $P_i$. The prescribed $u$ gives $j,k$, hence also $t$. For an exception at $i$, prescribe $(i,S_j,X_k)$ and then $t,u$. This gives $j,k$, hence $v$ and $l$. Thus $o(n^3)$ exceptional angles cost $o(n^5)$ including repetitions, as in [prism separation §2](prism-separation.md).
* Let $D$ be a symmetric graph as in [local completion](local-completion.md), with $N=O(n^2)$ and $\mathbb E 1_D K_3=o(1)$. Require $ij,lj\in D$ in (1). We may then use
$$
                A(i,k)=1_J(k)1_D(i,k)1_D(l,k),                  \tag{3}
$$
setting undefined rows to zero, by §6 of that note. In particular (2) uses no test of $F(p,k)$ in this case.

The diagonal $j\in B_{vw}$ is forced apart from $o(n^4)$ exceptions by the flip at $i$. We will use the previously proved large-multiplicity exclusion, which already incorporates this diagonal.

## 2. Two unconditional restrictions on multiplicity

For every fixed $L$ and every fixed $\epsilon>0$,
$$
  n^{-4}\#\{\text{records}:m\le L\ \text{or}\ q_{tu}(v,w)\ge\epsilon n\}
                  \longrightarrow 0 .                           \tag{4}
$$
Here $q$ counts all rectangles with these ordered entries as in [prism separation §1](prism-separation.md). In particular $m\le q$. The large end of (4) is [prism separation (5)](prism-separation.md), with no restriction on the current list.

For the other end suppose a positive mass has $m\le L$ along a subsequence. Use the first mask in §1. Delete rows with fewer than $dn$ tests for small fixed $d>0$, losing at most $dn^4$ records since every position tests its own $j$. By (2) we can fix $t,u$ with $\Omega(n^2)$ remaining records and $o(n^3)$ total disagreements there. Now use the table
$$
                          (i,w)\longmapsto v .
$$
Each input pair gives at most one position. At a fixed first coordinate each output occurs at most once, and at a fixed second coordinate at most $L$ times. Test $G(S_k,v)$ with the mask $A(i,k)$ and a prescribed value of $g(X_k,w)$. The test coordinate can be $S_k$ since $k\mapsto S_k$ is injective on $J$, extending the masks by zero. The two masks depend only on the first input and test, or the second input and test, respectively. Split by the prescribed sign, keeping a sign with positive mass. By [moving glue §§3–4](moving-glue.md) both values of the tested indicator have positive mass, contradicting (2).

In particular even the total number of distinct occurring quadruples $(t,u,v,w)$ is $o(n^4)$, by keeping one record per quadruple. The conclusions apply also to records chosen after inspecting the host. A positive prism moment $P=n^{-4}\sum_\omega m_{\rm tip}(\omega)^2$ gives a positive mass of (1). At each tip $(a,j,v)$ the two lists of $i$ and of $p$ are injective, so by the cut of $F$ the activations count half the squared multiplicity up to $o(n^2)$ per tip. Apply this first to tips with multiplicity at least $\eta n$, of which there are at most $n^2/\eta$, and then send $\eta$ to zero since smaller tips contribute at most $\eta n^4$. Thus without any reversal assumption the activated mass is $P/2+o(1)$ for the corresponding list.


## 3. Spectral mass between bounded and linear rank

Suppose the list has at least $\delta n^4$ records for fixed $\delta>0$ and
$$
          Rm/n=o(1)\qquad\text{in record probability}.            \tag{5}
$$
This is automatic at $N=O(n^2)$ by (4). For subcubic $N$ we retain (5) as an extra assumption. Let $\sigma_s$ denote singular values in decreasing order. For every choice of (2) we have
$$
 \boxed{\quad \inf_{r\ge1}\liminf_n
      \mathbb E_{t,u}\sum_{r<s\le\lfloor n/r\rfloor}
                          \sigma_s(A_{tu}/n)^2>0 .\quad}          \tag{6}
$$
Here $r$ ranges over fixed positive integers. The lower bound can depend only on $\delta$. In particular (6) excludes the sum of a part approximable in mean square at bounded rank for each fixed accuracy and a part with ordinary operator norm $O(\sqrt n)$, allowing $o(1)$ further error in mean square. Indeed a rank-$b$ plus operator norm $C\sqrt n$ approximant has squared singular mass in that band at most $C^2/r$ in normalized units when $r\ge b$. Use the singular-value distance bound in Frobenius norm or truncate the error itself by the min-max principle.

### 3.1. A fixed strip permits few distinct partners

We give details of the packing estimate used below. Set $d=\delta/8$, $a=d^2/16$, $\beta=a/3$ and $\lambda=\beta^2/16$. At each $t,u$ allow any fixed bounded number of sets $U\subset J$, each of size at least $an$. For every such set and every $v$ consider symbols $w$ with
$$
              |U\cap B_{vw}|\le\lambda n .                        \tag{7}
$$
Delete symbols of total two-positive conflict cost greater than $C R n$ for large fixed $C$. Here $e(w,w')$ for $w\ne w'$ counts $y$ with both inverse images $T_y w,T_y w'$ present and both $G(T_y w,w'),G(T_y w',w)$ equal to one. The total ordered cost is at most $12N$ by [fresh flip (3)](../fresh-flip.md) with the parts exchanged. Thus deletion costs at most $12n^4/C$ over all records since $w$ occurs at most $n$ times per fibre. At each fibre also omit all symbols with fewer than $\beta n$ activations into $X(U)=\{X_k:k\in U\}$ for any of the chosen sets. This costs $o(n^4)$ by the uniform cut estimate on $G$, since the number of sets is bounded.

Among survivors there are $O_{\delta,C}(R)$ different $w$ satisfying (7) for any given $v,U$. Indeed take the graph of pairs of cost $>\lambda n$. Its maximum degree is at most $CR/\lambda$. In an independent set of $b$ eligible symbols the activation sets
$$
                     \{y:T_y w\in X(U)\}
$$
have pair intersections of size at most $5\lambda n$. At most $\lambda n$ common labels are conflicts. In either direction a missing cross implies that the two columns disagree at the row in $X(U)$, giving at most $2\lambda n$ choices by (7) and injectivity. Thus $b^2\beta^2\le b+5\lambda b(b-1)$ by Cauchy. A greedy independent set proves the bound.

### 3.2. Average before taking a net

For a fixed $r$ decompose each $A$ by its singular expansion as $L+M+T$ in ordinary entry scale, with $L$ through rank $r$, $M$ in the band of (6), and $T$ beyond it. Let $\|\cdot\|$ on row vectors denote $L^2$ with probability normalization. Each $L_i$ has norm at most one by projection, and
$$
              \|T\|_{\rm op}\le\sqrt{nr}
$$
in ordinary Euclidean norm since $\|A\|_{\rm Frob}\le n$. For each occurring $z=(v,w)$ put a bar on a row vector to denote its average over the $m$ records at $t,u,z$. These use distinct rows $i$, whence
$$
               \|\overline T_z\|\le\sqrt{r/m}.                    \tag{8}
$$
The average of $\|\overline M_z\|^2$ with record weights and full denominator $n^4$ is at most the band energy in (6) before taking limits. This is Jensen, since each $i$ occurs at most $n$ times per fibre.

Choose $\gamma=d\lambda/100$. Suppose along a subsequence the band energy is below $\delta\gamma^2/8$. The following deletions are by **whole** groups $t,u,z$.

* Groups with mean $\mathbb E_k\overline A_z(k)<d$ have at most $dn^4$ records. Indeed the full sum of row means over the list is at least the sum of squared row degrees of the record table divided by $n$. Applied just to the deleted records (whose degrees are bounded by those of $A$), Cauchy gives at most $dn^4$ deleted records.
* Delete groups with $\|\overline M_z\|>\gamma$, losing at most $\delta n^4/8$ records. By (4), (5), (8) and (2) delete a further $o(n^4)$ records to have $\|\overline T_z\|\le\gamma$, uniformly $m=o(n/R)$ and $\mathbb E_k\overline A_z(k)1_{B_{vw}}(k)\le\gamma$.

At each fibre take a $\gamma$-net of the unit ball of the row space of $L$, of size bounded in terms of $r,\gamma$ only. For each surviving $z$ choose a centre $c$ within $\gamma$ of $\overline L_z$. Then $\|c-\overline A_z\|\le 3\gamma$. Put $U_c=\{k\in J:c(k)\ge d/2\}$. This set has size at least $an$, since
$$
 d-3\gamma\le\mathbb E_k 1_J c\le d/2+\sqrt{|U_c|/n}.
$$
Moreover
$$
     (d/2)|U_c\cap B_{vw}|/n\le\gamma+3\gamma ,
$$
so (7) holds. Make the deletions of §3.1, with $C$ sufficiently large. A positive mass remains, but there are only $O_{r,\delta,C}(nR)$ possible $z$ per fibre and each now carries $o(n/R)$ records. This contradiction proves (6).


## 4. A conditional version and a rank range

The means $\overline A_z$ cannot even be approximated in record mean square by bounded-dimensional spaces allowed to vary with $t,u,v$. In this statement one may instead keep $w$ fixed and approximate as $v$ varies. We give a proof that avoids needing a uniform cut estimate on strips depending on $v$.

More precisely suppose $m\le M$ except for $o(n^4)$ records and $RM=o(n)$. This is available by (5) with some possibly very slowly improving $M/n$. Let $r=r_n\ge0$ satisfy
$$
                      r=o(\log(n/(RM))).                        \tag{9}
$$
For each $t,u,v$ take any subspace $L_{tuv}$ of dimension at most $r$. Then
$$
       \liminf_n n^{-4}\sum_{\rm records}
            \operatorname{dist}(\overline A_{vw},L_{tuv})^2>0.    \tag{10}
$$
Fibre indices on the bar are suppressed. Otherwise along a subsequence take nets of the unit balls of these subspaces at accuracy $\gamma_n\downarrow0$ sufficiently slowly to have size $q_n\le (1+2/\gamma_n)^r=o(n/(RM))$. The net bound follows by disjoint balls of radius $\gamma_n/2$ about a maximal separated subset. As in §3.2 retain a positive mass of groups with $m\le M$, mean at least $d$ and vanishing mean disagreement and squared approximation error. Choose the closest net representative to the projection of each group. Its strip $U_c$ as above has size at least $an$ and $|U_c\cap B_{vw}|=o(n)$ in record mean.

Group these records by $\omega=(t,u,v,c)$. There are at most $n^3q_n$ groups. Discard groups of size below $b_n$ where $RM\ll b_n\ll n/q_n$, with both ratios tending to zero. This costs $o(n^4)$. On a uniform surviving record the unconditional atoms of $w$ are $O(1/n)$ and the atoms conditional on $\omega$ are at most $M/b_n=o(1/R)$. The prescribed sign at $X_k$ on the strip is $g(S_k,v)$, depending on $\omega$ only. On the part where it is negative the moving set $X(U_c^-)$ has vanishing mean fractional size by [fresh flip (5)](../fresh-flip.md) applied to $G$. On the positive part the same holds by the direct common-input estimate. Indeed draw two independent $w,w'$ conditionally at $\omega$. Count labels sending each to a row of $X(U_c^+)$. Their expected fractional intersection is at least the square of the mean activation fraction by Cauchy. A missing cross costs at most a discrepancy in the prescribed strip, since each output row occurs once for each symbol. Equal symbols cost $o(1)$ and the two-positive cost is at most
$$
       n^{-1}\sum_{w\ne w'}e(w,w')\,O(1/n)\,o(1/R)=o(1).
$$
Thus the mean activation fraction vanishes. It differs from the mean strip fraction by $o(1)$, a contradiction after including both parts. Interchange the output and test lists to prove the other direction.

This also gives a version of (6) on a growing band. If all but $o(n^4)$ records have $\ell\le m\le M$ with $\ell\to\infty$ and $RM=o(n)$, the band
$$
                        r<s\le n/b,\qquad
           r=o(\log(n/(RM))),\quad 1\le b=o(\ell)                 \tag{11}
$$
has positive lower-limit energy. Apply (10) to the leading $r$ right singular vectors. The tail has squared cost at most $b/\ell$ off the exceptions by (8), and projection costs at most one on the exceptions. The middle cost is bounded by its mean energy as in §3.2.

## 5. A narrower band with a flat input sign

For this section assume $N=o(n^3)$ and $g$ flat in the sense of [pair centres §1](pair-centres.md). We do not require (5). Suppose $\delta n^4$ records have $\ell\le m\le M$. Keep those groups. For constants $c>0$ sufficiently small and $C$ sufficiently large, depending on $\delta$ and the flatness bound, we have
$$
      \liminf_n\mathbb E_{t,u}
            \sum_{\lfloor c n/M\rfloor<s\le\lfloor Cn/\ell\rfloor}
                          \sigma_s(A_{tu}/n)^2>0 .               \tag{12}
$$
This claim concerns a window of positive mass. It does not assert tightness on one dyadic scale.

In each fibre put $Y_{vw}(k)=1_J(k)g(S_k,v)g(X_k,w)$, zero off $J$. Then
$$
              n^{-4}\sum_{\rm kept}\langle A_i,Y_{vw}\rangle
                         \ge\delta^2-o(1)
$$
by (2) and the squared row degrees of the kept positions. For the tail beyond $Cn/\ell$ its contribution is at most $1/\sqrt C$ by (8) with the operator bound $n/\sqrt{Cn/\ell}$. The middle contribution is at most the square root of the energy in (12), by Cauchy.

For the head, approximate the second occurrence of $g$ in $Y$ by a matrix $g_0$ with ordinary operator norm at most $B\sqrt n$ and normalized Frobenius error at most $\epsilon$. This uses the assumed uniform integrability at a fixed accuracy. In the pairing with projected rows of norm at most one the error is at most $\epsilon$ by Cauchy, since $k\mapsto X_k$ is injective and $w$ occurs at most $n$ times per fibre. For a unit vector $e$ in probability norm and fixed $v$,
$$
       \sum_w\big|\mathbb E_k 1_J(k)e(k)g(S_k,v)g_0(X_k,w)\big|^2
                         \le B^2 .
$$
This follows by applying $g_0^\top$ to the ordinary vector of norm at most $\sqrt n$ and dividing by $n$. Summing over an orthonormal basis of the first $r=\lfloor cn/M\rfloor$ right singular vectors of $A$, then over $v$, the squared projection cost with record weights is at most $B^2rM/n$ since each pair of symbols occurs at most $M$ times on the kept table. Hence the head contribution is at most $\epsilon+B\sqrt c$. Choose $\epsilon$, then $B$, then $c,C$ so that $\epsilon+B\sqrt c+1/\sqrt C<\delta^2/2$. This proves (12).

## 6. Consequences and limits

* If $N=O(n^2)$ and the unrestricted coincidence masks in §1 have vanishing middle energy in the sense contrary to (6), the missing-tip moment $P$ tends to zero, provided this spectral hypothesis holds also along subsequences with positive $P$. The same applies directly to the incidence matrices of the corresponding activated lists.
* If $\mathbb E 1_D K_3=o(1)$ on a graph of positive lower density at quadratic count, peel to positive minimum degree on the support. The marked triangle list gives a positive moment and a positive activated mass by [compact pairs §2](compact-pairs.md), independent of covering in the unsigned case. Thus (6) and (11) hold for (3) on the peeled graph. One may use the original graph without peeling by applying the proof to an increasing family of peeled graphs as the degree threshold tends to zero. Indeed each deleted pair has at most $n^3$ lifts to $(t,u,i,j,k)$ in (2), whether the pair is $ik$, $lk$, $ij$ or $lj$, by injectivity at fixed $t,u$. Hence (2) holds on the original graph as well.
* In particular it is the family of **intersections** in (3) that is constrained. We have no implication that a middle band of the adjacency matrix of $D$ itself has positive energy. Nor have we proved that the middle band of the coincidence masks vanishes in general. No half-density gap follows from these restrictions alone.


## 7. Why flatness of the graph alone is insufficient for the matrix step

[COUNTEREXAMPLE to a linear-algebra shortcut, outside the few-witness regime] The following construction has density tending to half and all three shadows cut-close to half. Its graph $D$ is bipartite, a bounded-rank matrix plus an ordinary $O(\sqrt n)$ operator. Nevertheless (3) has nonvanishing energy in (6). The graph here is arbitrary. It is not asserted to consist of small reversal pairs.

Put $q=2^{3s}$, $n=2q$ and index all three axes by $\mathbb F_2\times(\mathbb F_2^s)^3$. Start with $P_i x=i+x$ and keep each cell independently with probability $1/2$. Label the two sides of $D$ by the first bit. On the block from left to right, suppress that bit and write
$$
 \pi(a,b,c)=(a,b,c+a\odot b),\qquad
 D(i,k)=\tfrac12(1+(-1)^{\langle\pi(i),k\rangle}),
$$
where $\odot$ is coordinatewise multiplication. Reflect this block and use zero diagonal blocks. The map $\pi$ permutes the rows of the order-$q$ Walsh matrix, proving the claimed bound on $D$ by row orthogonality.

Consider $t,u$ with the same first bit and $t\ne u$. Write $\Delta=t+u=(0,\alpha,\beta,\gamma)$. On defined rows $l=i+\Delta$. On the left-to-right block of (3) the row and column restrictions are respectively
$$
       H(i,t)H(i+\Delta,u),\qquad H(k,t)H(k,u).
$$
Before these restrictions the product of the two graph entries is one quarter times the sum of an all-ones matrix, two row-permuted Walsh matrices, and a matrix $C$ whose $i$-th row is the character of frequency
$$
      (\alpha,\beta,\gamma+\alpha\odot\beta+
                                  a\odot\beta+\alpha\odot b).
$$
Let $d$ be the size of the union of the supports of $\alpha,\beta$. The frequencies take $2^d$ values equally often, so $C$ has rank $2^d$ and operator norm $q/\sqrt{2^d}$. A positive fraction of $(t,u)$ have the same first bit and $s/2\le d\le s$. In fact the mean and variance of $d$ conditional on equal first bit are $3s/4$ and $3s/16$.

At each such pair the two restrictions each retain at least $q/8$ indices with probability tending uniformly to one. Indeed $H$ has independent Bernoulli entries and each list separately uses disjoint pairs of entries. With high probability all but $o(n^2)$ of the chosen fibres meet the two size conditions, by averaging. Write $C'$ for the restriction of $C$, padded by zeros. Its squared Frobenius norm is at least $q^2/64$ and its operator norm cannot increase.

For precision, in the full matrix project on the left onto the column space of $C'$ embedded on the left side, removing the restricted constant column by intersecting with its orthogonal complement. The dimension is at most $2^d$ and this loses at most $q^2/2^d$ squared Frobenius mass from $C'$. Restrict the input to the right side. The two Walsh terms after projection have total Frobenius norm at most $2\sqrt{2^d q}=o(q)$. The resulting matrix thus has Frobenius norm $\Omega(q)$ and operator norm $o(q)$. Its singular values are bounded individually by those of the full matrix before projection, by min-max. The first fixed $r$ terms contribute $o(q^2)$ and $2^d\le 2^s=o(n/r)$. This proves (6).

In this experiment each shadow separately has independent fair entries. For its centred sign matrix $B$, $\mathbb E\operatorname{tr}((BB^\top)^2)\le 2n^3$ by expanding the four corners, so all three have operator norm $o(n)$ with high probability. This gives the asserted cuts and density. However the original table has $n^2(n-1)/4$ distinct four-cell intercalates, obtained from a row pair and a column pair of the same nonzero difference. Each survives with probability $1/16$, and each intersects only $O(n)$ others. The variance of the count is $O(n^4)$, so there are $\Omega(n^3)$ witnesses with high probability. Consequently this example does not settle whether the extra angle and reversal constraints force a different answer.


## 8. Finite accounting

[DATA] [check_prism_scales.py](check_prism_scales.py) checks 118,309 records, 743,087 pairs with a test position and 15,600 fibres on 192 partial Latin squares. All 105,637 disagreements were accounted for by the two flips, including the repeated positions. Of the records, 87,617 had $m<q$. The script also checks 720 norm and projection identities on Walsh matrices and 266,304 bitwise derivative identities in §7. The seeds are 1157303 for the boards and 1157306 for the norm tests. These computations do not certify the limiting estimates.

