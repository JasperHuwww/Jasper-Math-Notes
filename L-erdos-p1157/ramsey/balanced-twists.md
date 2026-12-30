# Exact balance and an obstruction to stability for two colours

[Local hand proof, provisional. This uses the classification in [signed eighth §§6–9](signed-eighth.md). It distinguishes minimization of the signed parity statistic from minimization of the Ramsey count.]

## 1. Balance as disjoint Fourier supports

Let $G=U\oplus H$ be binary with $U=\mathbb F_2^3$, $h=|H|$ and $n=8h$. Fix the kernel $H$ and quotient coordinates. Write $\sigma(u,v)=(-1)^{L(u,v)}$ for the three-bit sign from [signed eighth (2)](signed-eighth.md), also the transpose of the sign in [group crossing §8](group-crossing.md). Write $x=(u,s),y=(v,t)$. We consider the family
$$
     F(x,y)=\sigma(u,v)A_u(s)B_v(t)C_{u+v}(s+t),                       \tag{1}
$$
where $A,B,C$ are arbitrary signs on the three axes. For any one of these, set
$$
    \widehat A_u(\chi)=\mathbb E_s A_u(s)\chi(s),\qquad
    P_A(\chi)=\tfrac18\sum_u\widehat A_u(\chi)^2
                  \qquad(\chi\in\widehat H).
$$
The three $P$ are probability laws by Parseval. The mean square of the row biases is exactly
$$
                       \ell_X=\tfrac18\sum_\chi P_B(\chi)P_C(\chi).     \tag{2}
$$
The other two formulas permute the axes. Thus for $n\ge32$ a colouring of form (1) minimizes the unordered monochromatic count exactly if the three supports are pairwise disjoint. Every minimizer has such a description, by [signed eighth §9](signed-eighth.md). Its quotient kernel is determined by the square products, even if the functions representing the signs are not unique.

For (2), we only need the elementary identity
$$
    \sum_{u}\left(\sum_v \sigma(u,v)b_v c_{u+v}\right)^2
                           =\left(\sum_v b_v^2\right)\left(\sum_w c_w^2\right).
$$
The diagonal terms give the right side. For $v\ne v'$ the two terms indexed by $u$ and $u+v+v'$ have opposite signs and the same unsigned monomial, since any nonzero simultaneous shift on the three-bit table has negative product. This proof works in each orientation because the same four signed cells occur after permuting the axes. In a row mean drop $A_u(s)$ before squaring and apply the Fourier expansion on $H$. The coefficient at $\chi$ before squaring is
$$
       \tfrac18\sum_v \sigma(u,v)\widehat B_v(\chi)\widehat C_{u+v}(\chi).
$$
Now average squares over $s$ by Parseval and over $u$ by the identity. The factor is $8^{-3}\cdot 8^2=1/8$. The two other averages follow identically.

In particular, if $N$ counts unordered monochromatic sets spanning at most seven points, then
$$
     N-\frac{n^2(n-32)}{128}
        =\frac{n^3}{128}\sum_{\{D,E\}\subset\{A,B,C\}}
                                      \sum_\chi P_D(\chi)P_E(\chi).    \tag{3}
$$
Here $n\ge32$ and we used the exact count $16N/n^3=\eta+\sum_i\ell_i-4/n$ with $\eta=1/8$. The number of colours is two and the three vertex parts remain distinct.

## 2. A quadratic excess far from every minimizer

Take $H=\mathbb F_2^k\oplus\mathbb F_2^k$ for any $k\ge1$. On every coset and axis use the same sign
$$
               A_u(p,q)=B_u(p,q)=C_u(p,q)=(-1)^{p\cdot q}.
$$
Summing first over $q$ shows that the normalized Fourier coefficient at $(a,b)$ is $2^{-k}(-1)^{a\cdot b}$. Thus all three $P$ are uniform, so that $\ell_X=\ell_Y=\ell_Z=1/n$. By (3) the excess is exactly
$$
                                3n^2/16 .                             \tag{4}
$$
Yet **at least $n^2/32$ cell recolourings are needed** to reach any exact minimizer. Indeed if its recovered kernel $H'$ differs, the two parity tests disagree on density $|H\mathbin{\triangle} H'|/n\ge1/8$. Any one of the four sampled corners is uniform. Their union bound gives the claimed edit distance.

For the same kernel all exact minimizers can be written with the very same $\sigma$. Subtract that twist in bits and use the exact zero-square reconstruction of [signed eighth §7](signed-eighth.md). Denote the other three gauges by $A',B',C'$. By (2), one of their supports on $\widehat H$ has size at most $h/3$, say the support for $A'$. For every fixed $u$ and every $\chi$, Parseval and Cauchy give
$$
       |\widehat{(A_u A'_u)}(\chi)|
       \le\sum_{\psi\in\operatorname{supp}P_{A'}}h^{-1/2}
                        |\widehat A'_u(\psi)|\le 1/\sqrt3 .
$$
For fixed $u,v$ the correlation on the corresponding cells equals
$$
   \sum_{\chi}\widehat{(A_u A'_u)}(\chi)
             \widehat{(B_v B'_v)}(\chi)
             \widehat{(C_{u+v} C'_{u+v})}(\chi).
$$
It is at most $1/\sqrt3$ in absolute value by Cauchy on the other two sequences, each of norm one. The argument works whichever axis has small support. The distance is therefore at least $(1-1/\sqrt3)/2>1/32$ in this case.

Consequently even an additive $O(n^2)$ tolerance, and hence a vanishing normalized cubic excess, cannot guarantee vanishing edit distance to the exact Ramsey minimizers. This coexists with the positive stability statement for the entire signed equality family in [signed stability](signed-stability.md). The present construction already belongs to that larger family.

## 3. What smaller excess implies inside (1)

Suppose a colouring of form (1) has excess $D=o(n^2)$. At each character assign ownership to an axis with largest $P$, breaking ties arbitrarily. If the masses are $a\ge b\ge c$, the lost mass $b+c$ satisfies $(b+c)^2\le2(ab+ac+bc)$. By (3) and Cauchy over the $h=n/8$ characters, the total mass lost by all axes is at most
$$
                   \sqrt{2h\cdot128D/n^3}=\sqrt{32D/n^2}.
$$
Thus the three gauges can be approximated in mean square by real functions with disjoint Fourier supports. This last assertion follows by setting the unowned coefficients to zero, with the displayed bound on the sum of mean squared errors. It leaves the exact sign condition open. Pointwise rounding need not preserve Fourier support.


## 4. Integer gaps within the signed equality family

Still take $n=8h\ge32$. For any two coset signs $B_v,C_w$ from different axes put $b_\chi=h\widehat B_v(\chi)$ and $c_\chi=h\widehat C_w(\chi)$. In unnormalized notation put $K(t)=\sum_{s\in H}B_v(s) C_w(t+s)$. Their contribution to the excess $D$ in (3) is
$$
           \frac1{16h}\sum_\chi b_\chi^2 c_\chi^2
                      =\frac1{16}\sum_t K(t)^2.                     \tag{5}
$$
Sum over the three choices of two axes and all $8^2$ choices of their cosets. This is Parseval applied to ordinary convolution.

If any coset sign has an odd number of negatives, every one of its unnormalized Fourier coefficients is $2\bmod 4$. Indeed each coefficient is the sum of the character minus twice its sum on the negative set, and $4\mid h$. Pair this sign with each of the sixteen cosets on the other two axes. For each pair (5) is at least $4h^2/(16h)=h/4$. Thus $D\ge4h=n/2$.

Otherwise every coset has an even number of negatives. Each term (5) is a multiple of four. To see this let $I,J$ be the two negative sets, of sizes $i,j$, and write $R(t)=|I\cap(J+t)|$. Then
$$
         K(t)/4=h/4-(i+j)/2+R(t).
$$
The constant is integral and $\sum R(t)=ij$ is a multiple of four. Further,
$$
          \sum_t R(t)^2
            =ij+\sum_{d\ne0}|I\cap(I+d)|\,|J\cap(J+d)|
            \equiv 0\pmod4 ,
$$
since each nonzero translate intersection is partitioned into pairs by adding $d$. Expanding the square proves the claim. In particular every positive $D$ in (1) is at least four, and every $D<n/2$ in (1) is divisible by four.

**Attainment.** Every multiple of four from zero through $n$ occurs in (1). Choose two coordinate vectors $e_1,e_2$ of $H$, identify the dual via the coordinate dot product, and use characters at $e_1,0,e_1+e_2$ respectively on the three axes, constant across cosets. On just one $C$ coset flip the values at $0,e_2$. On any $B_v$ choose $r_v$ distinct cosets of $\langle e_1,e_2\rangle$ in $H$, using representatives $t$ with first two coordinates zero. Flip $t,t+e_1$ for each such representative.

All $B$ spectra remain in $\chi_1=0$ and all $C$ spectra in $\chi_2=1$, hence both miss the $A$ frequency. Only the changed $C$ coset can meet a $B$ spectrum, and only on $\chi_1=0,\chi_2=1$. There its coefficient has absolute value four, while that of $B_v$ is $-4\sum_t\chi(t)$ over the chosen representatives. Orthogonality on the remaining coordinates gives $\sum_{\chi_1=0,\chi_2=1}(\sum_t\chi(t))^2=(h/4)r_v$. Thus (5) is exactly $4r_v$. The choices $0\le r_v\le h/4$ independently on eight cosets give the stated interval.

## 5. The initial spectrum for unrestricted two-colourings

For binary addition, let $n=2^m\ge1024$ and $N_0=n^2(n-32)/128$. Among *all* two-colourings the possible excesses $D=N-N_0$ up through $3n/16+1$ are exactly
$$
                  \boxed{\quad 0,4,8,\ldots,3n/16,\quad 3n/16+1.\quad} \tag{6}
$$
The final value is the first excess outside the signed equality family and is attained precisely by changing one cell of a Ramsey minimizer. The cutoff on $n$ is sufficient, with no claim that it is needed.

Indeed if $D\le3n/16+1$, the counting identity gives
$$
         16D=n^3\varepsilon+\sum_{\text{all lines }l}
                           \left(\sum_{z\in l}F(z)\right)^2,          \tag{7}
$$
where $F(z)$ denotes the cell sign and $\varepsilon=\eta-1/8$. Thus $\varepsilon\le 3/n^2+16/n^3<10^{-5}$. By [signed stability §6](signed-stability.md), some signed equality table differs on $k\le(3+16/n)/(3/2-72\varepsilon)<3$ cells. For $k=0$ use §4 and $3n/16+1<n/2$.

For $k=2$, let $r_i$ be the error line densities as in [signed stability §6](signed-stability.md). The sum of squared error counts over all lines is at most eight, because the two distinct cells share at most one line. Thus $s\le8/n^3$ there. Using (10) of that note gives $n^3\varepsilon\ge6n-28>3n+16$, impossible.

For $k=1$ the parity toggles on exactly four starting corners per nonzero direction. There are $n-h$ directions outside the kernel and $h-1$ nonzero ones inside. Hence $n^3\varepsilon=4(n-2h+1)=3n+4$. By (7) the remaining squared line sums total at most twelve. In the signed equality table before the edit, all line sums of each fixed axis are congruent to each other modulo four. To prove this for the rows, take the product of signs over each row in (1). The row gauge and every quotient twist entry occur an even number of times, so only the products of the entire column and label gauges remain. The same proof works on the other axes. For sign sums of length $n$ this product controls the residue modulo four. If an axis had sums $2\bmod4$, its $n-1$ unedited lines alone would cost at least $4(n-1)$. Thus all three original residues are zero. The three edited lines now have sums $2\bmod4$, exhausting the budget with sums $\pm2$. All other lines have sum zero. Before editing, each of the three exceptional sums was therefore zero or $\pm4$. By (7) the original signed equality table had excess at most three. By §4 that excess had to vanish. Conversely one edit from a minimizer gives the indicated signed excess and precisely twelve from its three line sums, proving (6) including the equality claim.

The conclusion about an additive gap of four here uses $n\ge1024$ for arbitrary colourings. Section 4 works already at $n=32$ within (1). No exhaustive optimization over smaller unrestricted orders is assumed.


## 6. Two further holes and the end of the gaps at this scale

Let $Q=3n/16$ and $U_0=n^3/131072$, with $n=2^m\ge1024$. The exact set of possible values of $D$ in $[0,U_0]$ is
$$
     \boxed{\quad\{0,4,8,\ldots,Q\}\ \cup\ \{Q+1\}\
                   \cup\ \{Q+4,Q+5,\ldots,U_0\}.\quad}             \tag{8}
$$
This concerns the tripartite binary addition table with two colours. We make no assertion about the end of the full spectrum above $U_0$.

First exclude $Q+2,Q+3$. The stability proof of §5 still gives $k<3$ and rules out $k=2$ on replacing $16$ by $48$ in the bound on $16D-3n$. The case $k=0$ is excluded by §4. A single cell flip on an arbitrary signed equality colouring of excess $D_0$ gives
$$
            D=Q+1+D_0-F(z)(S_X+S_Y+S_Z)/4,                          \tag{9}
$$
where $S_i$ are the three line sums at that cell before the change. Indeed its parity charge is $3n+4$ in (7) and each squared line sum increases by $4-4F(z)S_i$. By (7) before the edit, $\sum S_i^2\le16D_0$. Thus $D_0-\sqrt{3D_0}\le2$, giving $D_0<7$. By §4 we need only consider $D_0=4$ besides the immediate exclusion of $D_0=0$.

When $D_0=4$, only one coset pair has a nonzero contribution in (5), since these contributions are nonnegative multiples of four. By (2) only one axis can have nonzero line sums. They sum to zero since the other axes are balanced. They are multiples of four by the product argument of §5 (a nonzero residue would cost at least $4n>64$). Their squares sum to 64, so none can have magnitude eight since it would be the only nonzero sum. Thus the last term of (9) has magnitude at most one. This excludes both proposed values.

## 7. A family with adjustable excess and line sums

Identify $H$ with $\mathbb F_2^3\oplus T$, with variables $(p,q,r,t)$, $p,q,r$ bits and $|T|=l=h/8=n/64\ge16$. These three bits are separate from the quotient coordinates $u,v,w\in U$. We describe each gauge by its sign bit. Begin with
$$
          A_u=p+q+r,\qquad B_v=p,\qquad C_w=p+r.
$$
Make the following changes.

1. For $w=0$, replace $C_0$ on $t=0$ by $qr$.
2. Optionally replace $C_1$ everywhere by $r$, where $1$ denotes one fixed nonzero quotient index. Write $b=1$ when this is done and $b=0$ otherwise.
3. For each quotient index $v$, choose disjoint subsets of $T$ of sizes $a_v,c_v$ with $a_v+c_v\le l$. At each of the first $a_v$ selected values replace $B_v$ everywhere on that slice by $qr$. At each of the other $c_v$ selected values replace it only at $q=0$, there by the zero bit.

Then the excess is exactly
$$
                  D_0=\sum_v(8a_v+4c_v+b h a_v^2).                 \tag{10}
$$
Every column and label is balanced. When $b=0$, a first-type slice supplies rows of absolute sum eight and a second-type slice supplies rows of absolute sum four. There are also rows of sum zero. When $b=1$ the same assertion holds on quotient row $u=0$ provided $a_1=0$ and the specified slices are present at $v=0$.

Here are the convolution details. The frequency of $A$ in $p,q,r$ is $(1,1,1)$. Every term of $B$ with $p$ frequency one is independent of $r$, and every term of $C$ with $p$ frequency one is independent of $q$ and has $r$ frequency one. These three uses of $p$ frequency one are disjoint. Only the $p$ frequency zero parts of $B,C$ contribute to (5). They are supported precisely on the replaced regions. On a $B$ slice of the first type and $C_0$'s changed slice, convolution at shift $(P,Q',R,t)$ is supported at the selected $t$. The sum over $p,q,r$ is eight for $Q'=R=0$ and zero otherwise by cancellation in $qr+(q+Q')(r+R)$. The two choices of $P$ give total cost $2\cdot8^2/16=8$. On the second type the sum is four for $Q'=0$ and zero otherwise, giving $4\cdot4^2/16=4$. Distinct selected $t$ do not overlap here. With the optional $C_1$, summing against $(-1)^{r+R}$ gives $4(-1)^R$ from each first-type slice for every shift, and zero from every second-type slice. Thus the additional cost is $h(4a_v)^2/16=h a_v^2$.

The row sum at $(u,s)$ is its $A$ sign times the sum over $v$ of these convolutions at $s$ with $w=u+v$, weighted by $\sigma(u,v)$. For $b=0$ only $v=u$ can contribute. For $b=1,u=0,a_1=0$, only $v=0$ can contribute. This proves the claimed absolute values. In particular signs of both kinds occur on each of these rows, since the absolute sum is strictly below $n$.

## 8. Filling the interval

We use [Lagrange's four-square theorem](https://isa-afp.org/browser_info/current/AFP/SumSquares/outline.pdf#page=3) in the second step only.

* With $b=0$ we have $8l$ available places across the $B_v$, each contributing zero, four or eight. Thus every multiple of four through $n=64l$ is obtained. For $0<D_0<n$ a place contributing four can be prescribed, since the other $8l-1$ places can supply the rest. For $8\le D_0\le n$ a place contributing eight can be prescribed instead. These prescriptions are separate. A zero row exists even in a filled slice by the shift calculation.
* With $b=1$ take any multiple of four $4h\le D_0\le h l^2/4=U_0$. Set $K=\lfloor D_0/h\rfloor-2$. Use $a_0=1$, $a_1=0$ and four other indices for a representation of $K-1$ by four nonnegative integer squares. Take all remaining $a_v=0$. Each $a_v\le l$ and $A_*=\sum a_v\le1+2\sqrt{K-1}\le l+1$. The remaining cost $D_0-hK-8A_*$ is a multiple of four, at least $2h-8(l+1)=h-8>0$ and less than $3h$. We need fewer than $6l$ second-type places. At least $7l-1$ are free, so one can insist that $c_0\ge1$. Thus this same construction has rows of absolute sums zero, four and eight.

Finally, any multiple of four is already covered over the required range. For a target $D$ above $Q+3$ of residue $j=1,2,3$ modulo four, take $D_0=D-Q-j$. This is a multiple of four. When $j=1$ take a zero row. When $j=2$ we have $D_0\ge4$ and use a row of absolute sum four. When $j=3$ we need $D_0\ge8$, except for $D=Q+7$ where $D_0=4$. In that case instead take $D_0=8$ and a row of absolute sum eight, flipping a cell of the majority sign. More generally the same alternative $D_0=D-Q+1$ works at residue three throughout the range. For the other choices flip a minority sign on a nonzero row or either sign on a zero row. The column and label terms vanish in (9), giving the desired $D$. This proves (8).


## 9. Finite checks and scope

[The Python checks](check_signed_stability.py) include 33 Fourier bias identities and 2,306,048 direct unordered squares on balanced, random-gauge and flat examples. The flat examples at orders 32 and 128 have counts 192 and 15,360 respectively, with excesses 192 and 3,072. [The spectrum checker](check_twist_spectrum.cpp) constructs 2,050 actual order-1,024 tables and evaluates the three families of line sums on all 2,149,580,800 cells. It compares all 8,193 target values from zero to 8,192 with the set generated there and by the indicated edits. All 8,047 allowed values occur. For the edits it directly checks 12,572,670 incident squares. For excesses zero, 516 and 8,192 it also enumerates the 804,519,936 unordered squares in the three full examples. It makes no claim to exhaust arbitrary colourings. Exclusion of other values in the interval uses the proof.

The four-cell pattern is also called a bow tie in the parallel repetition literature, for example [Parallel Repetition for the GHZ Game: A Simpler Proof, p. 4](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.62/LIPIcs.APPROX-RANDOM.2021.62.pdf#page=4). The colouring here is an arbitrary function on cells, and the objective counts unordered monochromatic sets. A limited search using intercalates, simultaneous squares and bow ties did not establish priority. All deductions remain local hand proofs.

