# The top of the Pasch spectrum via small trades in binary geometry

[PROOF, provisional hand proof for independent audit] This uses only [Pasch charts §§1–2](pasch-charts.md) and finite combinatorics. In particular it uses neither the box inverse theorem nor the four-position argument. The general upper bound and equality examples are classical, see [Grannell and Lovegrove](https://grannell.net/Papers/maxpasch.pdf). There is a general classification of small Steiner triple trades, see [On 2-(v,3) Steiner Trades of Small Volumes](https://combinatorialpress.com/ars-articles/volume-052-ars-articles/on-2-v3-steiner-trades-of-small-volumes/). We use a direct calculation for trades starting in binary geometry. No priority claim for the classification or spectrum consequences.

## 1. Statement

Let an arbitrary Steiner triple system on $n$ points have $P$ Pasches and write
$$
                   D=n(n-1)(n-3)/24-P .
$$
For $n\ge767$, if $D<8n-136$ then $n+1$ is a power of two and
$$
              D\in\{0,\ 4(n-7),\ 6(n-7),\ 7(n-7)\}.              \tag{1}
$$
In the coordinates supplied by Pasch charts, every nonzero case comes from changing just one Fano subsystem, retaining respectively three, one or zero of its seven lines. All four values are attained for such projective orders. Thus in particular the second-largest Pasch count for those orders is $n(n-1)(n-3)/24-4(n-7)$, realized precisely by a single Pasch switch up to relabelling. The numerical size cutoff is deliberately loose.

## 2. Reduction to a bounded trade

Put $m=n+1$, $e=24D/m^3$ and use the exact metric of Pasch charts §1. We first sharpen the reconstruction for $m\ge768$. In this case
$$
                   \sum_{x,y}d(x,y)=m^2e<192.
$$
The three values $e_x,e_y,e_w$ on any block $\{x,y,w\}$ satisfy
$$
             m e_x<64,\qquad m(e_x+e_y+e_w)<68.
$$
Indeed each block contributes six equal terms to the total and two to the row sum at a specified point on it. For the sum over three rows at a block, every other block contributes at most two terms. The given block contributes at most four extra terms.

For $w=x*y$ write $d=d(x,y)$. At uniform $z$, compare $T_x T_y T_z$ and $T_w T_z$ first as words and then by the translations at $x*(y*z)$ and $w*z$. The first distance is $d$ and the second is 0 or 1, equal to 1 with probability **exactly $d$**. By the triangle inequality and bi-invariance,
$$
  2d(1-d)\le\mathbb E_z[d(y,z)+d(x,y*z)+d(w,z)]
               =e_y+e_x+e_w .
$$
Thus for all pairs either $d<\tau=1/21$ or $d>1-\tau$, since $68/768<40/441$. Pairs including zero and repeated inputs have distance zero. The high-distance fraction in any row is below $64/(m(1-\tau))<1/10$.

For clarity here are the adjusted constants in the short-word proof of Pasch charts §2. Use all indices, calling a transition successful if its distance is below $\tau$. For any two words of lengths $a,b\le4$ a common start succeeds throughout both paths since $(a+b)/10<1$. Their distance is therefore at most $(a+b)\tau$ or at least $1-(a+b)\tau$. Use only words of length at most **two** as representatives and identify any two at distance below $1/2$. This is an equivalence relation since $8\tau<1/2$. Shorten any length at most four to length at most two within $4\tau$ by a successful start. Changing both representatives and shortening the two products costs at most $16\tau$. Comparing the two bracketings via the unshortened product of three representatives likewise costs at most $16\tau$. Both are below $1-4\tau$, the minimum separation of inequivalent short representatives. This proves well-defined associative multiplication. Reversal and the empty word give inverses and identity. The $m$ translation classes are distinct and every successful pair multiplies to its correct class.

Writing $S$ for the translation classes and $M$ for the group order, every element translates at least $0.8m$ members of $S$ back into $S$ by the two-step success estimate. Indeed $gT_z$ for a length-two representative is within $2\tau$ of its endpoint translation, and shortening costs at most $4\tau$ more. Thus $M\le1.25m$ by summing intersections. As in Pasch charts §2 the group is elementary abelian since more than three quarters of its elements square to the identity. Any missing element requires at least $2m-M\ge0.75m$ failed ordered pairs, but in total fewer than $192/(1-\tau)<202$ pairs fail. Therefore $M=m$.

Take the old system to be the projective one in this chart, the new one the given system. Write $\mathcal R$ for old lines removed and $\mathcal T$ for new ones added. Both have the same size $t$ and cover exactly the same pairs. Every changed ordered input has $d(x,y)>1-\tau$, so $6t<202$ and $t\le33$. This step uses the full chart, including every point.

Each removed line lies in $n-3$ old Pasches by the loop identity. Any two different lines lie together in at most two Pasches in any Steiner system. Indeed they must intersect and the remaining two lines use a pairing of their other two points on each side, with the respective third points forced and required equal. Thus at least $t(n-3)-2\binom t2$ old Pasches disappear. Every gained Pasch contains at least two members of $\mathcal T$, since the binary sums of its four triples add to zero by the point degrees. Therefore
$$
             t(n-3)-4\binom t2\le D\le t(n-3).                    \tag{2}
$$
The lower bound increases with $t$ throughout $0\le t\le33$ at the indicated orders. At $t=8$ it is $8n-136$, hence $t\le7$.

More generally if $D\le Cn$ for fixed $C$, the same argument for sufficiently large $n$ gives $M=m$, $t\le400C$ and $D=tn+O_C(1)$. Each fixed bounded portion of the linear deficit range therefore has only bounded-width bands at integer slopes.

## 3. Binary labels on the changed triples

Assume $1\le t\le7$. For $B\in\mathcal T$ write $h_B=\sum_{x\in B}x\ne0$. At each vertex $v$ one has
$$
                    \sum_{B\in\mathcal T:v\in B} h_B=0.          \tag{3}
$$
Indeed the old and new sides have identical neighbour sets at $v$ and identical degrees. Thus this sum equals the corresponding sum for the old lines, which is zero. In particular every used vertex has degree at least two. Write $r$ for the dimension of the span of the $h_B$.

Each nonzero linear functional on the span selects those changed triples on which it is one. They give a nonempty even-degree configuration by (3), necessarily of even size and of size at least four by linearity. Summing the sizes over all such functionals gives
$$
                        t\,2^{r-1}\ge4(2^r-1).                   \tag{4}
$$
For $r=1$ all new sums equal one fixed nonzero $h$. Each covered pair $x,y$ belongs to the old triple with third point $z=x+y$ and the new one with third point $z+h$. On the old side, using the newly covered pair $x,z+h$ forces the triple $x,y+h,z+h$. Similarly one may shift either of the other two pairs of points in the old line by $h$. All these points are nonzero and the three original points are in distinct cosets of $\langle h\rangle$, since otherwise a new third point would be zero or a repeated point. Hence each occupied triple of cosets gives exactly four old lines, all the lifts with sum zero. Thus $t$ is divisible by four. In our range $t=4$, one such set of lifts inside a Fano space $\langle x,y,h\rangle$. The four removed lines on six points are a Pasch and the four changed triples are its mate.

By (4) only $t=6,7$ remain, with $r=2$ or $3$.

## 4. Six and seven changes

For $t=6$, necessarily $r=2$, and the three possible nonzero sums occur twice each. Indeed all three functional weights equal four by (4). There are at least seven used vertices, since on six points the maximum degree is two. No vertex can have degree four or more, since then the support has at least nine vertices and total degree at least $4+2\cdot8>18$. A degree-two vertex is the intersection of two blocks having the same sum by (3). There are at most three such vertices by linearity. If there are $v$ vertices the number of degree-two vertices equals $3v-18$, forcing $v=7$. Their three missing pairs form a triangle, since the four degree-three vertices see every other vertex. The two sides of the trade on these seven points complete by that same triangle to Steiner systems.

For $t=7$, (4) allows $r=3$ only with all seven weights four. Fourier inversion on the binary three-space gives multiplicity one on every nonzero sum. Explicitly extend the multiplicity to zero by zero, so its character sums are seven at the trivial character and minus one elsewhere. There is then no vertex of degree two, and total degree 21 forces exactly seven points with every pair covered.

If $t=7,r=2$, the three multiplicities must be $3,3,1$ in some order, since each weight is four or six. Call the three classes $U,V,W$, with $|W|=1$. At each vertex their incident counts have the same parity by (3). There are at most six degree-two vertices by linearity within $U,V$. Degree at least four would require at least nine vertices, and at least seven of degree two by total degree 21, impossible. Each degree-three vertex meets the sole $W$ block, so there are at most three. With minimum degree two, maximum three and total 21 the only possibility is nine vertices, three of degree three and six of degree two. Write the $W$ block as $\{c_1,c_2,c_3\}$. Every two of the three $U$ triples meet in their own degree-two vertex and each triple contains exactly one $c_i$. Thus the $U$ triples have the form $\{c_i,d_j,d_k\}$ for $\{i,j,k\}=\{1,2,3\}$. Likewise $V$ uses $\{c_i,e_j,e_k\}$ on disjoint new points.

In the old system the third point on $d_j,d_k$ must be a common neighbour in the covered-pair graph different from $c_i$, hence it is $d_i$. This forces the old line $\{d_1,d_2,d_3\}$ and then the three old triples $\{d_i,c_j,c_k\}$ by the remaining neighbours of $d_i$. Repeating for the $e_i$ uses each pair $c_j,c_k$ twice, a contradiction.

## 5. Identifying the space and evaluating the losses

In the seven-point support cases of §4, at least four points have degree three also in the old lines. For each such point $x$, translation by $x$ preserves the support with zero adjoined. This follows because every other support point is paired with $x$ in an old line. The four points generate a binary subspace of order at least eight, so the support with zero is exactly a three-dimensional binary subspace. In particular in the six-change case the missing triangle is an unchanged old line. The four-change case already lies in such a space by §3. Hence only a single Fano subsystem was changed.

Both restrictions on its seven points contain seven Pasches. For instance in any Steiner system of order seven, the three lines through a point cover the other six points, and the remaining four lines form a Pasch on precisely these six points. Conversely every Pasch misses one point and uses those four lines. Any Pasch with two lines in the subsystem lies wholly inside it, because the two other lines are forced by pairs of the first two. Thus no new Pasch outside the subsystem is gained, by the two-changed-triple test of §2. Each removed line loses exactly $n-3-4=n-7$ external Pasches, none counted twice. This proves $D=t(n-7)$.

To realize all three positive values start with a Fano subspace, identify its seven nonzero points with binary strings numbered $1,\ldots,7$, and relabel its lines only. A transposition gives four changed lines. A three-cycle on three noncollinear points gives six changes. Inverting the nonzero elements of $\mathbb F_8$ gives seven changes, since $t/(1+t)\ne1+t$ for any allowed off-diagonal ratio by [line products §7](line-products.md). These changes preserve all external blocks. For the transposition the two swapped points lie on one fixed line and exactly four lines through one or the other are changed. For the three-cycle on a noncollinear triple the three pairwise lines and the three lines containing exactly one of the triple all change, leaving only the disjoint line.

The argument determines which near-top counts occur for sufficiently large orders, without identifying every isomorphism class at the third or fourth value. It makes no claim that the size cutoff or the constant 136 is optimal.

## 6. Verification boundary

[PaschGaps.lean](PaschGaps.lean) checks the finite summation from agreement and disagreement costs to the amplified lower bound, the scaled dichotomy, the row and total bad-pair inequalities and the reduction from at most 33 changes to at most seven. Lean 4.36.0 reports only propext, Classical.choice and Quot.sound. The input Hamming inequalities, the construction of the group and the trade classification are hand arguments.

[Finite checker](check_pasch_gaps.py) enumerates all 5,040 Fano relabellings. The 30 different systems give counts $1,7,14,8$ at $t=0,4,6,7$ respectively. For each of these systems embedded at each order $7,15,31,63$, an independent enumeration through triples of intersecting blocks gives the predicted Pasch count. Direct loop comparisons agree for all 163,200 ordered inputs. The checker also enumerates the five possible multiplicity patterns passing (4) and the even-weight test for $t\le7$. These examples test the identities, not the general inverse implication at large orders.
