# A three-face obstruction to the class-three circuit lift

[PROOF, provisional hand proof, priority independent review] This concerns a direct generalization of [seven cycle §§2–4](../seven-cycle.md). The class-two proof is unaffected. Already on the group of upper unitriangular four-by-four matrices over $\mathbb F_2$, retaining the indicated projected simplex parameters is impossible, even with **arbitrary higher entries** and with only three of the face omissions. The obstruction applies to every maximal binary edge space with full support as specified below. It does not disprove (L), an odd circuit with another parametrization, or the density theorem.

## 1. Edge space and scope

Number the vertices $0,\ldots,n-1$ cyclically. Suppose the first-layer variables have vertex coefficient vectors $r_i\in\mathbb F_2^d$ with $r_0=0$. Define
$$
     d_i=r_{i+1}+r_i,\qquad
     U=\{(d_i\cdot a)_{i=0}^{n-1}:a\in\mathbb F_2^d\}.
$$
Every word of $U$ is even. The wedge condition $\sum_i r_i\wedge r_{i+1}=0$ gives $U\perp U$: expand $\sum_i d_i d_i^{\mathsf T}$ and cancel the two copies of each diagonal product. Assume full support, meaning every $d_i$ is nonzero.

The first superdiagonal of a group element is a vector of three bits. The projected substitution in [seven cycle (6)](../seven-cycle.md) at fixed zero exterior has, at a face $(a,b)$ with a free input bit in one superdiagonal coordinate along direction $v\in\mathbb F_2^d$, coefficients
$$
                 (r_i+r_a)\cdot v\quad\text{in }X_i,\qquad
                 (r_i+r_b)\cdot v\quad\text{in }Y_i .             \tag{1}
$$
Sum these contributions in each coordinate over the face bits. Negative signs disappear over the binary field. We ask for the matched equations
$$
          X_iY_{i+1}^{-1}=X_{i+1}Y_i^{-1}
          \quad\text{or equivalently}\quad
          Y_{i+1}=Y_i X_{i+1}^{-1} X_i                              \tag{2}
$$
at every edge, with the two group inputs of each tested face independent of that face's variables in the sense of **literal omission**. The second and third superdiagonals may be arbitrary functions consistent with these omissions. We make no distributional or degree assumptions on them.

## 2. A sufficient condition for impossibility

Suppose $U$ contains two words $R,T$ with, at some cut $k$,
$$
       R_k=T_k=0,\qquad R_i=1\ (i>k),\qquad T_i=1\ (i<k).         \tag{3}
$$
Take any $S\in U$ with $S_k=1$. Necessarily $0<k<n-1$: otherwise (3) and orthogonality against $S$ contradict its even weight.

Use only the following five independent binary variables in (1). For each word take a direction that produces that edge word.

| Face | Entry 12, direction for $R$ | Entry 23, direction for $S$ | Entry 34, direction for $T$ |
|---|---|---|---|
| $(k,k+1)$ | $A$ | 0 | $C'$ |
| $(k+1,k)$ | $A'$ | 0 | $C$ |
| $(0,0)$ | 0 | $B$ | 0 |

All other inputs vanish. Write $u=A+A'$ and $w=C+C'$. Since $R_k=T_k=0$, (1) gives **identical** first superdiagonals at $X_i$ and $Y_i$ for each $i$. Their consecutive differences at edge $i$ are
$$
                              (R_i u,\ S_i B,\ T_i w).             \tag{4}
$$
In particular at edge $k$ the first and last of these differences vanish.

## 3. Two telescopes and a contradiction

For a two-input quantity write $\Delta_B$ for the sum of its values at $B=0,1$ holding the four other bits fixed. Set
$$
     J_i=\Delta_B X_i(13),\quad L_i=\Delta_B X_i(24),\qquad
     H_i=\Delta_B(X_i(14)+Y_i(14)).
$$
The values at zero are zero by omission of the loop bit. Matrix arithmetic gives, in the strictly upper triangular entries,
$$
  (X_{i+1}+Y_{i+1})-(X_i+Y_i)
          =(I-Y_i X_{i+1}^{-1})(X_{i+1}-X_i).                     \tag{5}
$$
The first factor has zero diagonal and first superdiagonal (4). Thus comparing entries 13 and 24 and summing up to vertex $j$ gives
$$
 J_j+\Delta_B Y_j(13)=u\sum_{i<j}R_i S_i,\qquad
 L_j+\Delta_B Y_j(24)=w\sum_{i<j}S_i T_i .
$$
Let $\lambda=\sum_{i<k}R_iS_i$ and $\theta=\sum_{i<k}S_iT_i$. Orthogonality, (3) and even weight give
$$
                    \lambda+\theta=\sum_{i>k}S_i+\sum_{i<k}S_i
                                   =S_k=1.                        \tag{6}
$$
By the two face omissions, $J_k$ is a function only of $A',C$, while $\Delta_B Y_k(13)$ is a function only of $A,C'$. Their sum is $\lambda(A+A')$. Consequently $J_k=\lambda A'+j_0$ for a constant $j_0$. At vertex $k+1$ the roles are reversed, and $L_{k+1}=\theta C'+l_0$ since $T_k=0$. In particular these assertions impose no linearity on the unknown entries: they follow from equality of functions on disjoint variables.

At entry 14 of (5) there are two terms, the product of entry 12 of the first factor with entry 24 of the second, and the product of entry 13 of the first with entry 34 of the second. Hence $H_k=H_{k+1}=:H$. The two special slices simplify separately.

* If $u=0$, both first-layer 12 readings are identically zero by (1),(3). Entry 13 of $I-Y_i X_{i+1}^{-1}$ is then $Y_i(13)+X_{i+1}(13)$, whose $B$-difference is $J_i+J_{i+1}$ by the 13 relation above. Summing from edge zero through $k-1$ and using $T_i=1$ there gives $H=w J_k$.
* If $w=0$, the entry 34 difference is zero. Summing from edge $k+1$ through $n-1$ and using $R_i=1$ there gives $H=u L_{k+1}$.

Finally $H$ is a sum of a function of $A',C$ and a function of $A,C'$ by the omissions at vertex $k$. On $A=A'$ the mixed difference in $A',C$ of the resulting function is $\lambda$, by the first slice. Only the first summand contributes. On $C=C'$ the mixed difference in $A',C$ is $\theta$, by the second slice. Again only the **same first summand** contributes. This contradicts (6).

## 4. Every maximal self-orthogonal edge space of odd length

Suppose $n=2m+1$ and $\dim U=m$. Then $U^\perp=U+\langle\mathbf 1\rangle$. Its even words are in $U$, and any two odd words in $U^\perp$ have dot product one. Choose the smallest $k$ with an odd word $z\in U^\perp$ supported on $[0,k]$. Thus $z_k=1$.

The prescription for $T$ in (3) is feasible by linear duality. A failure would give a word in $U^\perp$ supported on $[0,k]$ of odd weight strictly before $k$. If it vanishes at $k$, this violates minimality. If it is one at $k$, it is even and adding it to $z$ violates minimality. For $R$, a failure gives a word in $U^\perp$ supported on $[k,n-1]$ of odd weight strictly after $k$. If it vanishes at $k$, it is an odd word disjoint from $z$. If it is one there, it is an even word meeting $z$ just at $k$. Both contradict the dot product rules. Thus (3) holds.

For the seven vertices $0,b,a,a+c,a+b,b+c,a+b+c$ of the peer proof one may take $k=3$ and directions extracting respectively $a,b,b+c$ from the coefficient rows for $R,S,T$. The seven edge words then read
$$
                 R=0100111,\qquad S=1101001,\qquad T=1110100 .
$$
Here $\lambda=1$ and $\theta=0$. The entire argument takes place in a group of order 64, so it is a counterexample to a proposed exact auxiliary construction there. It is not a family of sparse square counts.

The proof leaves open lower-dimensional self-orthogonal spaces for which no cut satisfies (3). It also leaves open modifications of the first-layer map, different repeated vertices, or arguments allowing errors instead of exact face omissions.


## 5. A longer circuit that closes in class three

[PROOF, partial construction] A 15-vertex binary test used the list
$$
      0,3,5,9,2,7,13,10,4,11,6,15,14,12,8 .
$$
Here and below integers denote rows of bits starting with the low bit. Its differences run over all nonzero four-bit words, so (3) fails. This particular choice of the bit coordinates has nonzero integer wedge sum. Changing coordinates to the four parity tests with masks $1,2,5,12$ fixes the integer wedge sum but does not give the degree-three symmetry used below.

Use instead the linear map $M$ on $\mathbb F_2^5$ with row masks
$$
                         23,\ 15,\ 25,\ 28,\ 26 .
$$
The orbit of the first unit vector $e$ has length 31. Take $r_i=M^i e+e$ in binary coordinates and read the output bits as ordinary integers $0,1$. For verification the list is
$$
 0,6,30,29,9,31,26,22,3,18,8,24,5,10,11,12,
 19,15,7,25,2,21,23,4,13,20,16,27,17,28,14 .
$$
Every difference over $\mathbb F_2$ occurs once except zero since $M+I$ is invertible. Two linear forms on the edge space vanish together on at least seven of these nonzero inputs, ruling out (3). The projected two-face condition of [seven cycle (5)](../seven-cycle.md) holds: for two distinct faces with different rows and columns the two difference rows are independent modulo two unless the faces are reversals, since the seven-cycle edge argument uses just the distinct nonzero differences. An odd minor is a unit since all entries are $0,\pm1$. A single nonzero row is primitive.

More importantly, in the list of consecutive pairs $(r_i,r_{i+1})$, every set of at most three bit coordinates has the same joint counts under reversal. Indeed under a uniform input $u$, any three different coordinates of $(u,Mu)$ are independent. The rows of $M$ are independent, their weights are at least three, and every two have distance at least two, as one checks on the five masks. This rules out all dependencies on at most three coordinate functions. Add $(e,e)$ and discard $u=0$, whose output is fixed by reversal. This proves the joint counts, including the integer wedge cancellation.

Let $G$ have class at most three. Choose independent uniform $g_1,\ldots,g_5$. Put $R_i$ equal to the ordered product of the letters selected by $r_i$, $C_0=1$, and
$$
             s_i=R_i^{-1}R_{i+1},\qquad C_{i+1}=C_i s_i^{-1}.
$$
As $R_0=1$ the following recurrence reduces closure to a commutator product:
$$
           C_{i+1}R_{i+1}=C_i R_i\,(R_i^{-1}R_{i+1}^{-1}R_i R_{i+1}).
$$
All displayed commutators commute since $[G',G']\subseteq\gamma_4G=1$. For ordered subwords $U,V$ the function $U^{-1}V^{-1}UV$ of the two bit lists is a product of fixed elements of $G'$ raised to squarefree bit monomials of degree at most three. Indeed use $[ab,c]=[a,c]^b[b,c]$ and $[a,bc]=[a,c][a,b]^c$ with $[a,b]=a^{-1}b^{-1}ab$, $h^b=b^{-1}hb$ in this paragraph. Each letter-pair commutator uses the two corresponding bits. Conjugating it by a list of selected letters multiplies it by the product of its central commutators with each such letter, adding just one bit per factor. Consequently the product over all edges is unchanged by reversing the two lists at every edge. This last assertion by itself would give only that the product squares to one.

To get **exact identity including at two**, expand in the abelian group $G'$ by multiplicative inclusion-exclusion on the ten bits. The coefficient on a subset is uniquely determined by the evaluations on its submasks, by dividing out the proper-subset coefficients. Reversal takes the function to its inverse, so coefficients of two distinct reversed subsets cancel at equal total multiplicities. A subset fixed by reversal of size at most three is empty or consists of the same letter on both lists. The coefficients there are identity because powers of a single letter commute and the function vanishes multiplicatively if either list is empty. This proves $C_{31}=1$ with no division by two.

With independent uniform starts $x,y$, take $X_i=xR_i,\ Y_i=yC_i$. Each matched pair on an edge satisfies (2) exactly. The step $s_i$ has a letter occurring only once and hence is uniform. Given the generators the two starts of that matched pair are independent uniform. Thus each edge has the desired uniform ordered square law. What remains is positive simultaneous density for the 63 specified cells. Closure and two-face minors do not supply that input.

## 6. Tests and boundary

[DATA] [Checker](check_third_cycle.py) with [binary equations](cycle_freebits.py) confirms the three-face obstruction in §3 by summing 60 binary equations to $0=1$. The system keeps all second and third superdiagonal functions, identifying values only by face omission. Setting any one of the five bits to zero leaves a consistent reduced system. For the 31-cycle it checked all 175 joint reversal tests through degree three, 1,953 pairs of faces, and 2,400 complete closures with 74,400 matched edges on unitriangular matrices over integers modulo $2,3,4,5,8,9$.

The exploratory [shared-coefficient search](check_cycle_lift.py) imposed a common response rule on entries 13 and 24. [Separate coefficients](cycle_certificate.py) dropped that restriction on the mixed tests. Their diagnostics led to the five-bit test, but neither search is needed for the negative proof and consistency of the relaxed mixed systems would not prove the positive lifting statement.

## 7. A further obstruction in odd characteristic

[PROOF, provisional, priority independent review] Even the 31-cycle in §5 fails a more restrictive test in odd characteristic. This time we use only the loop and the **forward** faces. We assume that the mixed three-variable differences of the second superdiagonal are zero. In particular this covers the usual corrections of degree at most two on that layer. The highest entries are still arbitrary. Unlike §§1–4 this does not address arbitrary second-superdiagonal functions.

Use upper unitriangular matrices over a prime field. Require the projected map of the simplex with the usual signs: a variable on face $(a,b)$ in a given input direction contributes coefficients $r_i-r_a$ and $r_b-r_i$ to the corresponding entries of $X_i,Y_i$. Fix one coordinate with binary sequence $A_i$, $A_0=A_n=0$. Define
$$
    d_i=A_{i+1}-A_i,\qquad l_i=A_i+A_{i+1},\qquad K_i=A_i A_{i+1}.
$$
The following is necessary for any $n\ge3$:
$$
                        2\sum_{i=0}^{n-1}(-1)^i K_i=0.            \tag{7}
$$
In the list of §5 the five alternating sums are $-1,-2,-2,0,0$. Thus the first coordinate alone rules out this particular type of lift over every odd prime. There is no conflict with the closure calculation.

### Mixed differences along a path

Index the forward faces by $f=(f,f+1)$, reusing $f$ for the index modulo $n$. On each forward face take an independent variable $a_f$ at entry 12 and another $c_f$ at 34. On the loop take a variable $b$ at 23. Use just the fixed coordinate direction $A$ for all these variables. All others are zero. Each variable may be restricted to $\{0,1\}$. A coefficient below means its mixed difference at zero, using subtraction. Matrix identity (5) remains valid.

Let $J_i^f$ be the $a_f b$ coefficient in $X_i(13)$ and $L_i^h$ the $b c_h$ coefficient in $X_i(24)$. The coefficients at the zero vertex vanish by the loop omission. The first superdiagonal of $I-Y_i X_{i+1}^{-1}$ has corresponding coefficients $l_i-l_f,l_i,l_i-l_h$ and that of $X_{i+1}-X_i$ has $d_i$ in each position. Therefore the respective coefficients of $X_i+Y_i$ at 13 and 24 are
$$
              (1-l_f)A_i,\qquad A_i ,
$$
since $l_i d_i=d_i$ and $A_0=0$. Write
$$
                 W_i^h=(1-A_h)A_i-L_i^h .
$$
For each face $f$, the two sequences $J^f,W^f$ vanish at $0,n,f$, and at vertex $f+1$ they both equal $-K_f$. This follows by applying omission first on $X_f$ and then on $Y_{f+1}$. These rules include the wrap at $n$.

For $f\ne h$ denote the $a_f b c_h$ coefficient of $X_v(14)+Y_v(14)$ by $F_v$. This vanishes at $0,n$ and also when one of the two faces enters vertex $v$ and the other leaves it. At all such vertices each of the two readings omits at least one of the three variables. Expanding (5) at 14 gives
$$
 F_v=\sum_{i<v}\big[(l_i-l_f)(L_{i+1}^h-L_i^h)
       +d_i(J_{i+1}^f+J_i^f-(1-l_f)A_i-(l_i-l_f)A_{i+1})\big].    \tag{8}
$$
Indeed the $a_f b$ coefficient of entry 13 of $I-Y_i X_{i+1}^{-1}$ is the difference of the corresponding entries of $X_{i+1}$ and $Y_i$, less $(l_i-l_f)A_{i+1}$. The second-layer mixed-degree assumption is used when multiplying by a first-layer variable. Otherwise a term already involving all three variables could contribute.

### The two recurrences

Define
$$
    P_v^f=\sum_{1\le i<v}(l_i-l_{i-1})J_i^f,\qquad
    Q_v^h=\sum_{1\le i<v}(l_i-l_{i-1})W_i^h .
$$
Substituting for $L^h$ in (8) and collecting successive differences gives, for $1\le v\le n$,
$$
 F_v=P_v^f+Q_v^h+
       d_{v-1}J_v^f-(l_{v-1}-l_f)W_v^h-(1-l_f)A_h A_v.           \tag{9}
$$
For the constant terms only edges with $d_i\ne0$ contribute, and there $l_i=1$. Their sum is $-(1-l_f)A_h\sum_{i<v}d_i$.

At $v=n$, (9) yields $P_n^f+Q_n^h=0$ whenever $f\ne h$. Since there are at least three indices, all $P_n^f$ have one common value and all $Q_n^h$ its negative.

Write $P_i=P_i^i,Q_i=Q_i^i$ for $0\le i<n$, and $P_n=P_n^0,Q_n=Q_n^0$. At each $1\le v\le n$ first take $f=v,h=v-1$ modulo $n$. The boundary term involving $J_v^f$ vanishes. The two remaining terms outside the sums in (9) combine to $(l_{v-1}-1)K_{v-1}=K_{v-1}$. Also $Q_v^{v-1}=Q_{v-1}$ by the zero at the outgoing row of that face. Next take $f=v-1,h=v$ modulo $n$. Then $W_v^h=0$, $d_{v-1}J_v^f=0$, and $-(1-l_f)A_v^2=K_{v-1}$, with the same identity at the wrap since $A_n=A_0=0$. Hence
$$
                    P_v+Q_{v-1}=-K_{v-1},\qquad
                    Q_v+P_{v-1}=-K_{v-1}.
$$
From zero initial values $P_v=Q_v$ for all $v$. As $P_n+Q_n=0$, iterating proves (7).

[DATA] [Independent elimination](cycle_transfer.py) uses (8) directly with distinct 13 and 24 functions. At lengths three through eight, among 756 binary sequence and prime tests it rejects exactly the 216 cases with nonzero left side in (7). It also rejects the first three 31-cycle coordinates over both $\mathbb F_3,\mathbb F_5$, with consistency of these scalar tests at the last two. Consistency does not include different directions or triples away from the loop.
