# Parity primitives and an isotropic layer of motions

[PROOF, provisional. The weight-four construction below is partial.] This replaces the short-cut repair in [long circuit §6](long-circuit.md) by one formula. It also permits a uniform class-four closing law with the prescribed uniform steps and all face omissions through layer three. The latter is **not** a class-four comparison proof.

## 1. Ordinary pairs sharing a row and a column at one vertex

Use the notation of long circuit. Write $a_i,c_i$ for evaluations of $r_i$ on two directions. In addition to (1) there we have
$$
          \sum_i(-1)^i d_i^a d_i^c=0,\qquad
          \sum_i(-1)^i d_i^a d_i^c l_i^b=0.                      \tag{1}
$$
Indeed in both cases each tile contributes the same tensor with a tensor power of its mask and alternating sign. The orders of the tensor powers are two and three.

Let $e$ leave vertex $v$ and $f$ enter it. Assign letters $a,c$ to $e,f$ respectively. Define
$$
    p_j=a_{j+((j-v)\bmod 2)},\qquad
    Z_i=[ac]X_i=\sum_{j=v}^{i-1}(p_j-a_v)d_j^c,                  \tag{2}
$$
where a sum with decreasing endpoints means the negative of the sum in the other direction. Use the same unfolded index for $v$ throughout. We first use $0<v<n$. This coefficient is zero at $v$ and both neighbours. Write $U=l_e^a,\ s=s_f,\ L=l_f$ and $G_i=[ac](X_i+Y_i)$. Take
$$
          G_i=\sum_{j=v}^{i-1}(l_j^a-U)d_j^c.
$$
This is required by the two omissions at $v$. At the column of $e$ it too is zero. Hence the assigned $Z$ gives all four required pins for the pair. For a reversed pair use just one common vertex as in long circuit §7.

The primitive in (2) is periodic and satisfies
$$
                 \sum_{0\le i<n} (l_i^b-l_{i-1}^b)Z_i=0          \tag{3}
$$
with cyclic indices. Indeed $2p_i=l_i^a-(-1)^{i-v}d_i^a$. Now use (1) here and (1) of long circuit for the sum of the increments and their pairing with $l_i^b$. All quantities in (2) are integral. The factor two can be cancelled in an integer **identity**, before reading it in a group. No group element is halved. In particular one may realize this coefficient by opposite vertex motions and two start shifts. The raw row coefficient is an integer polynomial of degree at most two in the vertex bits, hence already has zero pairing in (3). The start shifts set $Z_0,G_0$.

## 2. Cancellation with the loop

Keep the loop coefficients of [peer review §2](../third-circuit-review.md) and the notation $P_j$ of long circuit. Those coefficients still kill the top word $abc$ with $b$ on the loop. We prove that (2) kills $acb$ directly, without picking a short side of the circuit.

For $0\le k<v$ and $s\ge k$ let
$$
 D_{k,s}=\sum_{j=k}^{s-1}(-1)^{s-j}
                     (l_k^a-l_j^a)(l_k^c-l_j^c).
$$
This is the coefficient of $d_k^b$ in the prefix expression for $P_s(c,a)$, treating the increments as formal symbols. For $s=v\pm1$,
$$
 D_{k,s}+D_{k,v}=-(l_k^a-L^a)(l_k^c-L^c).
$$
This includes $k=s=v-1$. There are no nonzero coefficients beyond $k=v-1$ in $P_s$, even for $s=v+1$. Thus the coefficient of $d_k^b$ in [long circuit (4)](long-circuit.md) is
$$
\begin{split}
 &Z_k+Z_{k+1}-G_k-(l_k^a-U)(c_{k+1}-c_s)
                      +(L^a-U)(l_k^c-L^c)-D_{k,s}\\
 &\qquad=Z_k+Z_{k+1}+\sum_{j=k}^{v-1}(l_j^a-l_k^a)d_j^c +D_{k,v}.
                                                               \tag{4}
\end{split}
$$
In particular this expression no longer depends on the choices of the two neighbours. Fix $k$ and put $A_j=a_j-l_k^a/2,\ C_j=c_j-l_k^c/2$. These rational expressions are only for checking the integer identity. Expanding
$$
      (A_j+A_{j+1})(C_j+C_{j+1})
         =2A_j C_j+2A_{j+1}C_{j+1}-d_j^a d_j^c
$$
gives
$$
 D_{k,v}=2(-1)^{v-k}A_k C_k-2A_v C_v
                    -\sum_{j=k}^{v-1}(-1)^{v-j}d_j^a d_j^c.
$$
Insert (2) into (4). The signed increment sum cancels and the result is
$$
  (2a_v-l_k^a)(c_v-c_k)+(p_k-a_v)d_k^c
                     +2(-1)^{v-k} A_k C_k-2 A_v C_v=0.
$$
Indeed $C_k=-d_k^c/2$ and $p_k=l_k^a/2+(-1)^{v-k} A_k$. This proves the claim coefficientwise. For the wrap use the appropriate representatives $0,n$ for the face formulas. At a comparison vertex zero the sum is already zero at the starts. If the ordinary pair is a reversal touching zero one can instead use its nonzero end. For the two edges meeting just at zero the ordinary pair has no further comparison with the loop.


## 3. A replacement for the alternating moment calculation

The two cancellation identities for a path of length $n$ needed for $P_n=0$ suffice globally. In the notation above the exact identity for any path with zero endpoints is
$$
     2P_n(a,c)=-\sum_j l_j^a l_j^c d_j^b
                         -\sum_j (-1)^{n-j} d_j^a d_j^c l_j^b .   \tag{5}
$$
In fact $P_n=\sum_k D_{k,n}d_k^b$. In the expression for $D_{k,n}$ in §2 one has $A_n C_n=l_k^a l_k^c/4$ and $A_k C_k=d_k^a d_k^c/4$. Summing the last term first over $k\le j$ produces $r_{j+1}^b$. The other alternating term replaces $2r_{j+1}^b$ by $l_j^b$. This proves (5). In particular there is no need to have zero third-order moment on each tile separately.

## 4. Short tiles and orientation

Use this new seven-edge path of three-bit masks:
$$
                        0,2,1,6,0,4,1,0 .                         \tag{6}
$$
Write its integer rows as $b_j$ in low-bit order. Its first differences modulo two are $2,3,7,6,4,5,1$. Both the integer wedge sum and the signed second moment of the differences vanish. To see both at once write $u_i=b_{2i},v_i=b_{2i+1}$ for $0\le i\le3$. Then
$$
       \sum_{i=0}^2 (u_{i+1}-u_i)v_i^{\mathsf T}
              = e_1(e_2-(e_2+e_3)+e_3)^{\mathsf T}=0 .
$$
Take the antisymmetric part for the wedge and the symmetric part for the signed second moment, using the zero endpoints. The differences $b_{j+1}-b_{j-1}$ at $j=1,2,4$ are $e_1,e_3,-e_2$.

Let $d=4$ or $5$. Order the $2^d-1$ nonzero binary vectors $\lambda_h$ of length $d$ by alternating odd and even weights starting with odd. On tile $h$, $0\le h<2^d-1$, put
$$
      r_{7h+j}=\lambda_h\otimes b_{\sigma_h(j)},\qquad
      \sigma_h(j)=\begin{cases}j&h\text{ even},\\7-j&h\text{ odd}.\end{cases}
$$
The join rows agree at zero. In reference coordinates, every vertex $7h+j$ has the parity of $\sigma_h(j)$, and reversal changes the parity of the global edge index relative to the reference edge. Thus each identity
$$
  \sum l_i^a d_i^b=0,\qquad
  \sum l_i^a l_i^c d_i^b=0,\qquad
  \sum (-1)^i d_i^a d_i^c l_i^b=0                              \tag{7}
$$
holds globally: in the reference tile the summand has common sign $(-1)^h$ times a polynomial in the mask of degree at most three without constant term. Each such signed mask sum is zero by inclusion-exclusion. The first identity also holds separately in every tile, as does the signed second moment. By (5) the prefix recurrence closes. Every step has a coordinate occurring in exactly one endpoint.

For group closure the orientation is important. For each mask write the row products in the same fixed generator order. The closure error of a tile is the product over its edges of $[R_i,R_{i+1}]$. It is in $\gamma_3 G$ by the wedge calculation, since the commutator is biadditive modulo $\gamma_3 G$. Reversing the path gives exactly the inverse error, including the reversal of the order of the factors. In groups of class at most three the reference error is a product of commutator powers with squarefree mask monomials of degrees two or three, by [third cycle §5](third-cycle.md). The signed product is therefore trivial. For the raw mixed row terms the required pairing with $K_i$ vanishes as well: for any monomial of degree at most two in the vertex bits its pairing is a signed sum of mask monomials of degree at most three. For this assertion express the pairing as the sum over edges of the neighbour differences against the vertex values, so it remains valid at joins.

Consequently **$n=105$ suffices for the class-three comparison**. Use $d=4$ in place of the old $465$ vertices, and the same unrestricted layer-two kernel and layer-three motions. The global spanning argument of [long circuit §6](long-circuit.md) uses the three internal differences above, with sign and order adjusted on reversed tiles. Removing the interiors of any two tiles still leaves every unit mask or a pair with that unit difference. For loop pairs use the interval formulas of [peer review §2](../third-circuit-review.md) with (5),(7). For ordinary pairs with a common vertex in both roles use §§1–2 here. The other pairs and the adjacent compatibility use no distinctness of the projected rows and are as in long circuit §7. This avoids all restoration arguments confined to a short or long side of a cut.


## 5. The second layer in class four

Let $G$ have class at most four, $D=\gamma_2G,\ E=\gamma_3G,\ F=\gamma_4G$. A problem with taking the whole old kernel for the layer-two motions is that it need not be isotropic. Two such motions can contribute a nonzero central commutator even with all first-layer inputs zero. For example take two interior adjacent positions in one tile and the corresponding two in another identical-orientation copy in a repeated-tile construction. The two differences of indicators at corresponding positions lie in the kernel for identical rows, but their skew pairing is two. The issue is the pairing $\sum_i(q_i q'_{i+1}-q'_i q_{i+1})$, not the first-layer obstruction of third cycle §3. For a direct example on the original 465-cycle, consider masks $1,2,3$ on three of its tiles. On these tiles use the coefficients $1,1,-1$ respectively at internal index 1 and zero elsewhere to form $q$. Use the same rule at internal index 2 to form $q'$. Both lie in the $K$ kernel since the weighted mask sum is zero. Their skew pairing is three. Taking $I+e_{13}, I+e_{35}$ in $UT_5(\mathbb Z/2)$ gives a nonidentity final commutator. This refutes the unmodified closing law at class four.

Use $d=5$ in §4, so $n=217$. Put $\mathcal Q$ equal to the integer span of the following sequences. They vanish at all joins. At an interior vertex, use a polynomial with integral coefficients in the coordinates of the mask $\lambda_h$, of degree at most two and with no constant term. Use separate polynomials at the six reference positions, with the **same** polynomials on every tile, reversing as in §4. Use the $6(5+10)=90$ monomial sequences as columns. Thus in
$$
      R_i=\left(\prod_{\nu=1}^{15}t_\nu^{r_{i\nu}}\right)
                           z_i u_i w_i
$$
we take $z_i$ to be the ordered product of $90$ free $D$ inputs raised to the column entries at $i$. Use $u_i$ from free $E$ inputs through an integral basis of the kernel of $\sum_{0<i<n} K_i u_i$, and arbitrary $w_i\in F$ at nonzero vertices. As usual the three extra motions at zero are identity. The $D$ coordinates need not commute. Fix their order once.

Here is an exact closure proof. Temporarily omit $u,w$. Each reference tile has error in $\gamma_3 G$, as in §4, since the extra $D$ factors do not affect its error modulo this subgroup. Its expression in this abelian subgroup is a product of commutator powers with integer squarefree mask polynomials of degree at most four without constant term. One justification is to collect the finite word first with distinct formal letters of weights one and two. Every basic input is present or absent according to a mask monomial of degree at most its weight. Commuting terms into fixed order creates errors of weight at least the sum of their weights, supported only when both terms are present. Equivalently, use a separate letter for each **occurrence** in the reference word, and collect before setting any to identity. After substituting the original letters, the weight-two terms can be collected in fixed orientation using only higher commutators with the same mask factors. The coefficient of each formal weight-two commutator is zero by the wedge calculation on the projected rows. There is no single weight-two input in this error. The remaining factors have weights three or four. Thus they commute with one another, and a monomial of degree at most four suffices for each. Reversing the path inverts the entire tile error. The signed sums over masks are zero since $4<5$. This proves closure for $t,z$. Inserting $u_i$ only adds central commutators against the first-layer differences $K_i$, giving identity by the kernel condition. The $w$ shifts do not enter. This proves closure in the full group. Every step has the uniform law with independent uniform parameter coordinates by the same single occurrence argument as in [long circuit §2](long-circuit.md).

In particular $\mathcal Q$ is isotropic: the pairing on any two members is a signed sum of mask polynomials of degree at most four, with no cross-join cost since both vanish there. The same applies to the pairings against $K$ and to the weighted moments of (7) with any one direction replaced by $q\in\mathcal Q$. For the last two moments the bound on total mask degree is $2+1+1=4$. For signed second moments with one replacement the degree is at most three. Use the global signs as in §4. The replaced directions need not have zero second moments on individual tiles.

## 6. Correcting through degree three

For a simplex with one full parameter copy per face, use the layer-by-layer approach of long circuit. The motions available from changing the free $D$ inputs in weight two give exactly the column span above in the associated graded calculation. At weight three the independent $E$ inputs give the whole $K$ kernel. We explain why the restriction to $\mathcal Q$ in weight two does not obstruct **any** of the corrections through weight three.

* For a loop and an ordinary face the explicit $J_i^s$ from [peer review (1)](../third-circuit-review.md) is in $\mathcal Q$. Indeed the prefix $S_i=\sum_{j<i} l_j^a d_j^b$ vanishes at each join by §4, and within a reversed tile its value at a reference vertex is the negative of a suffix, hence the original prefix. Vertex parity agrees with reference parity. The resulting formula is linear or quadratic in the local mask, even though its coefficients can use the fixed pin. The raw mixed coefficient minus its value at zero is likewise in $\mathcal Q$ by expansion of the ordered products.
* For a pair of ordinary faces meeting in both roles at $v$ use (2). Its increments sum to zero on **every tile**, by the wedge, the signed second moment and the zero endpoints there. Viewed from its start, the primitive in a reversed tile takes the same values at corresponding reference vertices, since the selected endpoint parity is unchanged and the increment negates. Consequently $Z_i-Z_0\in\mathcal Q$. This argument uses a nonzero common vertex. At zero use the separate choice below.
* For the other ordinary pairs, the row and column pin equations have no doubly specified vertex. The raw mixed coefficients of both readings agree at all joins, separately for rows and columns. For the columns this uses the closure of an individual tile through degree two, and for the rows it follows directly from their formula. Thus the start shifts solve every join prescription. Internal pins in distinct tiles at the same reference index can be set independently by linear mask functions since at most two distinct masks are involved. Two different nonzero binary rows have a unit two-by-two minor. Repeated prescriptions on one role at the same actual vertex are identical.
* Singleton terms use the starts. The remaining weight-three corrections are the same as in long circuit §7, except for restoring the $K$ kernel at the end. At most three ordinary edges are pinned. Deleting the strict interiors of their tiles leaves every unit mask or two masks with that difference, since there are fifteen disjoint nonzero pairs in each unit direction. The three spanning columns of §4 in each intact tile therefore suffice. The mixed triples through weight three have already passed the adjacent and loop tests.

At the parity break $v=0$ with one edge on each side, choose the two starts to correct at zero. For the other two endpoints simply prescribe the required values of the layer-two shifts in the respective tiles as in the third bullet. The two masks are distinct. There is no second nonzero comparison for this pair with the loop present. For a reversed edge touching zero use the comparison at its **nonzero** end. Thus there is no need to identify the two parities of the physical zero vertex. This qualification also applies when discussing the two pins in §1.


## 7. Isolating the remaining weight-four condition

[PROOF, partial] One can impose the fourth-layer omissions on all formal terms containing an independent input of weight at least two. In this statement input means a coordinate of an original face copy. Terms from the substitution of lower-weight corrections themselves are expanded before counting support. Work with the ordinary commutator filtration, treating a $D$ input as having weight two. Through weight four such a term involves at most three inputs. Single-face terms can use the starts, two-face terms can only require a reversal comparison, and the same adjacent proof works for three faces. To see the last point with weights $(2,1,1)$, use the common right factor modulo layer four. The representative on each side still omits one of the three letters, and the coefficient under consideration is the first possible weight using all three. Two or three inputs with an exterior and at most two faces also fall under the singleton and reversal checks.

The only remaining test for such terms involves the loop and two ordinary faces with a common vertex. It necessarily uses one $D$ input and two weight-one letters. Its first possible reading in the noncommuting expansion can equivalently be computed with a new formal letter of degree two for the $D$ input. In the multilinear part Jacobi gives the same two generators of the three-letter component as in long circuit §7. Coefficients in the two orders still distinguish them, with the formal weight-two letter left intact. For example substituting a commutator of two fresh weight-one letters gives the same coefficients on the words with those letters consecutive in the chosen order. Independently of any such substitution, the proof by collecting uses only the actual weight of the input.

The row and column coefficients of that single $D$ letter before mixing are $q_i-q_s,q_t-q_i$, where $q\in\mathcal Q$ is its column and $(s,t)$ its face. Indeed singleton start shifts impose these values. Thus one of $a,b,c$ in §§1–3 is simply replaced by $q$. All required identities hold by the last paragraph of §5. In particular (5) supplies the terminal zero without assuming any tilewise prefix cancellation for $q$.

* For a mixed pair of weight three involving this input, choose $J$ at a loop pair by the same interval formula as in [peer review §2](../third-circuit-review.md) and $Z$ at a doubly specified ordinary pair by (2). Both have zero global pairing with $K$ by the interval proof and (3), testing against all ordinary directions. They need no membership in $\mathcal Q$ since they use the free layer-three kernel. Their raw row terms, less the values at zero, have mask degree at most three at interior reference positions and vanish at joins. This follows by expanding the ordered products in $X_i$, where starts are constant in $i$. The pairing with $K$ therefore vanishes by the signed mask sum of degree at most four. The other weight-three terms can still use arbitrary kernel restoration away from their pins.
* If the $D$ input is on the loop, $Z$ for the other two faces has already been chosen in weight two. Its cancellation in (4) works for every loop direction, including $q$. When the $D$ input is on one of the two ordinary faces, the lower-weight $J$ for the other one agrees with the formula used in (4). In particular no pair is assigned two competing motions. Terms with different choices of a $D$ input are separate formal coefficients. Any changes supported on such an input can be made in its original letters and disappear on erasing them.
* Having resolved the sums, use arbitrary top motions on the nonzero vertices. As before a reversed pair need only be tested at one of its nonzero ends, and the exceptional pair straddling zero has no other comparison with the loop.

This reduces the outstanding top obstruction to **four occurrences of weight-one letters**, including coincidences of letters or faces and any dependence on the exterior. It does not show simultaneous compatibility there. In particular a pairwise modification made when resolving one four-face comparison might affect others.

## 8. Finite tests

[DATA] [Checker](check_parity_circuit.py) verifies the obstruction to retaining the whole old kernel at class four, 12,609 skew pairings, 644 mask interpolation tests and 3,872 mixed comparisons, including replacements by dense directions from $\mathcal Q$. Over $UT_5(\mathbb Z/q)$ at $q=2,3,4,5,8,9$ it checked 72 complete class-four closures and 15,624 matched step identities with the stated auxiliary variables. It does not test the unresolved fourth-order compatibility or certify the group-theoretic lift.

