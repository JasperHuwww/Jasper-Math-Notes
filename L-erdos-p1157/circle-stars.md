# Approximate point evaluations and Latin squares without intercalates

[PROOF, provisional hand proof] We work with finite cyclic groups. The logarithm in the estimates can be taken to any fixed base larger than one. This construction is independent of the analytic inputs in the earlier notes.

## 1. Statements

For each fixed $0<\delta<1/2$, and every sufficiently large $n$, there is a full Latin table with two disjoint marks of size at least $\delta n^2$ each, with
$$
          N_1+N_2\ \le\ n^3 \exp(-c_\delta\log n/\log\log n).
                                                                   \tag{1}
$$
Here $c_\delta>0$ and $N_i$ counts unordered sets of four distinct entries in mark $i$ spanning at most seven vertices. **Every such witness uses exactly seven vertices.** In an infinite sequence of orders even the whole ambient table has no intercalates. One can in addition forbid both crossed positions being in the same mark whenever the two original matched positions lie over distinct cells of the small base, regardless of the marks on the matched positions.

There is also a full three-colouring, at every sufficiently large order, with (1) for the sum over the three colours, with an absolute constant. At the unextended orders all three colours are exactly balanced and the host has no intercalates. At arbitrary orders one can balance the colours to within one entry, allowing witnesses on six vertices as well. This second conclusion uses a different choice of the same functions.

The saving in (1) is stronger than in [separated stars](separated-stars.md), where the surviving witnesses were all on six vertices. It still leaves $n^{3-o(1)}$ witnesses at the displayed scale. In particular the construction does not resolve BES(7,4).

## 2. A small additive group and sections of all evaluations

Use the base $V=\mathbb F_3^d$ with $M=3^d$ and the Latin triples $i+j+s=0$. Fix a small constant $\eta>0$. Choose $r=\lceil C_\eta d\rceil+O(1)$ and $q=2r+1$, adjusting $r$ if desired to have $3\mid q$. Put $A=\mathbb Z/q$. Choose linear forms $\ell_1,\ldots,\ell_r$ on $V$ such that
$$
  \max_{0\ne u\in V,\ 0\le h\le r}
     \left|\sum_{j=1}^h (3\,1_{\ell_j(u)=0}-1)\right|\le \eta q.
                                                                   \tag{2}
$$
Indeed use independent uniform forms. For fixed $u\ne0$ the summands are independent, centered and in $[-1,2]$. For a centered variable in an interval of length three the logarithm of its exponential moment at $\lambda$ is at most $9\lambda^2/8$, by bounding its second derivative by the variance bound $9/4$ under exponential tilting. Thus the failure probability is at most
$2\cdot 3^d r\exp(-2\eta^2q^2/(9r))$, less than one for a sufficiently large $C_\eta$ and large $d$. In particular $C_\eta=10/\eta^2$ suffices for fixed small $\eta$.

Let $W$ consist of a **formal** constant and $r$ formal functions $f_j:\mathbb F_3\to A$ with $f_j(0)=0$. Add componentwise and write
$$
              w(k)=w_0+\sum_j f_j(\ell_j(k)).
$$
The constant unit is $\mathbf1$. We only use evaluation to apply specified homomorphisms to these data. Two formal elements giving identical numerical readings may be different. The group $W$ has order $q^{2r+1}$. On it there is an involution $D_s$ giving evaluation at $-s-k$ in place of $k$. Replace $f_j(a)$ by $f_j(-\ell_j(s)-a)-f_j(-\ell_j(s))$ and add all the subtracted constants to $w_0$. This is an additive involution on the formal data themselves and fixes constants. Write $U=W/A\mathbf1$, $|U|=q^{2r}$, and for $p\in U$ use
$$
                  \partial_i p=w-w(i)\mathbf1
$$
with any representative $w$. This identifies $U$ isomorphically with the kernel of evaluation at $i$.

Given **any** function $c:A\to A$, and a point $i\in V$, there is a section $R_i:A\to W$ with
$$
          R_i(t)(i)=t,\qquad
          |R_i(t)(k)-c(t)|_q\le\eta q\quad(k\ne i),                \tag{3}
$$
where $|a|_q$ is distance to zero in the cyclic metric. Take the unique integer $a\in[-r,r]$ satisfying $2a=t-c(t)\pmod q$. Use the formal sum
$$
 R_i(t)(k)=c(t)+\operatorname{sgn}(a)
                \sum_{j\le |a|}(3\,1_{\ell_j(k)=\ell_j(i)}-1).
$$
Move the constant of each summand to $w_0$ in forming the data. The diagonal sum gives $2a$ exactly and the other evaluations satisfy (2). The map $R_i$ need not be additive.

## 3. Three simultaneous equations

Above each point use $W\times W\times U$, of order $b=q^{6r+2}$. Denote the actual points by $(i,x),(j,y),(s,z)$, where $x=(X_1,X_2,p_x)$ and likewise for $y,z$. Put a triple of reading $t\in A$ over $i+j+s=0$ when
$$
\begin{aligned}
           D_s X_1+Y_2&=\partial_i p_z+R_i(t),\\
           D_i Y_1+Z_2&=\partial_j p_x+R_j(t),\\
           D_j Z_1+X_2&=\partial_s p_y+R_s(t).
\end{aligned}                                                     \tag{4}
$$
All three equalities are in the formal group $W$. Two points determine the third. For example $x,y$ determine $s$, and evaluation of the first line at $i$ gives
$$
             X_1(j)+Y_2(i)=t=Y_1(s)+Z_2(j)=Z_1(i)+X_2(s).
                                                                   \tag{5}
$$
The first line now determines $p_z$ by the kernel isomorphism. The second and third give $Z_2,Z_1$ using the involution. Cyclic rotation deals with the other inputs. Each reading occurs equally often even with one actual endpoint and the base triple fixed, by varying a free constant on the second endpoint. The full order is $n_0=Mb$.

Take two triples at the same actual $(s,z)$ above $(i,j,s),(k,l,s)$, with $i\ne k$. Denote their readings by $t,t'$ and the crossed readings by $v,v'$. The first equation evaluated at $k$ on the first triple and at $i$ on the second gives
$$
             v+v'=R_i(t)(k)+R_k(t')(i).                           \tag{6}
$$
Indeed the incident terms regroup into the two readings by (5), and the potential terms are $p_z(k)-p_z(i)$ and its negative, using any common representative. In particular
$$
                   |v+v'-c(t)-c(t')|_q\le 2\eta q .               \tag{7}
$$
The two other pivots have the identical conclusion. No approximation occurs in the Latin property or the cancellation of potentials.

## 4. Two large marks or a full three-colouring

For two marks fix $\delta<\delta'<1/2$, take $\eta>0$ so small that $2\eta+\delta'<1/2$, and use $c(t)=\lfloor q/4\rceil$ constant, with nearest-integer rounding. Take the two cyclic intervals of size $L=\lfloor\delta' q\rfloor$ centered as closely as possible at zero and at $q/2$. They are disjoint for large $q$. Within either interval all sums have distance at most $L+1$ from zero. By (7) the two crosses cannot both be in either one interval when the matched base cells differ. This conclusion needs no restriction on $t,t'$.

For the three-colouring take $3\mid q$ and partition $A$ into three consecutive intervals of size $L=q/3$. Let $u_j$ be the midpoint in interval $j$, an integer since $L$ is odd. On this interval put $c(t)=u_j+\lfloor q/4\rceil$. For the four readings to be in this one interval, $v+v'$ must have distance at most $L-1$ from $2u_j$, but (7) requires distance at least $q/2-1-2\eta q$. This is impossible for $\eta<1/12$. The same argument works for any fixed partition into intervals of maximum length at most $(1/2-\epsilon)q$, taking $2\eta<\epsilon$ and rounding the midpoints if necessary.

Thus in each version all one-colour witnesses project to single base cells. We use here that in any four-set of linear triples in three separate parts on at most seven points, every part supplies at least two vertices. Two of the parts supply exactly two each, their four pairs are present and some symbol of the remaining part repeats on a diagonal. The witness is therefore a matched square in at least one orientation.

## 5. Exact multiplicity and exclusion of intercalates

The base and all the local tables have no intercalates. To check this for a fixed base triple, project the internal vertices onto their selected pairs of evaluations
$$
          (a,c_0)=(X_1(j),X_2(s)),\qquad (e,d_0)=(Y_1(s),Y_2(i)),
             \qquad (Z_1(i),Z_2(j)).
$$
The last pair is
$$
      (a+d_0-c_0,a+d_0-e)=(a-c_0,a)+(d_0,d_0-e).                 \tag{8}
$$
This is an isotope of addition on $A^2$ since both maps on the right are invertible. Above a fixed cell of (8) the reading is fixed. Passing (4) to $U$ on each line leaves three independent additive equations with constant shifts and invertible coordinate changes. Each vertex contributes one free $U$ on each line, since its selected evaluations and the two quotient coordinates specify its incident words. Hence above each projected cell is an isotope of addition on $U^3$.

In any Latin lift of a Latin base, an intercalate projects either to an intercalate or to one cell. Indeed a coincidence of the two rows forces the two columns to coincide by the two equalities across diagonals, and conversely. In an additive table of odd order equality on both diagonals forces the row difference to be killed by two, hence zero. Applying these facts at the base, (8) and $U^3$ proves the assertion. This argument allows the nonadditive sections of §2.

For a colour interval $I$ in §4 put
$$
       \rho=L/q,\qquad
       \alpha=q^{-3}|\{(t,t',v)\in I^3:t+t'-v\in I\}|
                   =\frac{2L^3+L}{3q^3}.                         \tag{9}
$$
The last formula follows by summing the squares of the triangular sum multiplicities, since $2L-1\le q$. In each orientation, a random ordered matched pair, including repetitions, uses the same base cell with probability $1/M$. Conditional on a fixed actual pivot and that cell the readings $t,t',v$ are independent uniform, and $v'=t+t'-v$. Indeed for the $Z$ pivot take two independent rows above $i$. The two readings are determined by their two $X_2(s)$ values and $Z_1(i)$, and $v=t'+X_1(j)-X'_1(j)$. Use rotation for the other pivots. Thus the ordered count in this colour at each pivot and the number of unordered witnesses are exactly
$$
       Q_I=\alpha n_0^3/M,\qquad
       N_I=\frac32(\alpha n_0^3/M-\rho n_0^2).                    \tag{10}
$$
A six-point witness would be an intercalate. A seven-point witness has part sizes $2,2,3$ and precisely one doubled symbol in the part of size three. It is counted at just that pivot and there in two orders. This explains the factor $3/2$.

## 6. Every large order

For target $n$ and fixed $\eta$ choose
$$
        d=\lfloor c_\eta\log n/\log\log n\rfloor
$$
with $c_\eta>0$ sufficiently small that $n_0=3^d(2r+1)^{6r+2}\le n^{1/4}$. This follows from $r=O_\eta(d)$ and $\log q\le 2\log\log n$ for large $n$. Multiply the table by the odd cyclic table of largest odd order $w\le n/n_0$, keeping the readings on the first factor. Write $n_1=n_0 w$ and $a=n-n_1<2n_0$. The formulas (10) remain exact with $n_1$ in place of $n_0$. Indeed the extra coordinate has no intercalates and no influence on the readings.

This table partitions into disjoint transversals. Addition in any odd abelian group has the partition given by $y=x+h$ for fixed $h$. In a Latin lift where the base and every local table each partition into transversals, number the local transversals separately within each cell. For each base transversal and each local number take the union of the local transversals of this number above that transversal. This works here on all three levels by §5 and also after the odd cyclic product.

Prolong by $a$ disjoint transversals. For the $h$th transversal replace its entries $(x,y,z)$ by $(x,y,z_h^*)$, and add $(x,y_h^*,z),(x_h^*,y,z)$. Fill the new $a$ by $a$ corner on the new symbols by any Latin table, doing nothing at $a=0$. Each old row, column and symbol was used exactly once on each selected transversal, proving unique pair completion. At most $a n_1$ old entries are removed and at most $3a n_1+a^2$ entries added.

In the two-mark version retain just the old unchanged marked entries. For the three-colouring distribute the new entries to balance the sizes to within one. Each old class was of size $n_1^2/3$, so all the deficits to the target balanced sizes are nonnegative. One entry participates in $O(n)$ witnesses, since for each pivot and each of the four positions there are at most $n$ choices, by choosing the common symbol for a crossed entry or its partner for a matched entry. Thus for each interval the new count is
$$
        N_I=\frac{3\alpha n^3}{2M}+O(n^2(1+a))
                       =\left(\frac{3\alpha}{2}+o(1)\right)n^3/M.
                                                                   \tag{11}
$$
Here $M\le n_0\le n^{1/4}$. All two-mark witnesses still have seven points. The mark density is at least $\delta'-o(1)$ and $M=\exp(\Theta_\eta(\log n/\log\log n))$, proving §1.

## 7. A lower comparison inside these examples

**Update.** [Slice transfer §§1–4](slice-transfer.md) removes the entire $q^2$ loss below and gives $\Omega_\gamma(n^3/M)$ seven-point witnesses, also for the digit variants. The following weaker comparison is retained because it needs only the local additive pieces.

For every fixed $\gamma>0$, any subset of at least $\gamma n^2$ entries of these hosts, even after prolongation, contains
$$
                 \Omega_\gamma(n^3/(M q^2))                       \tag{12}
$$
witnesses on exactly seven points. To see it, retain only unchanged entries and split into the $M^2 q^4$ cells of (8) over the base, leaving the cyclic factor of order $w$ in each cell. These are additive isotopes of order $H=|U|^3w$, tending to infinity. A fraction at least $\gamma/4$ of the cells have density at least $\gamma/4$. Inside each such cell use [abelian steps §1](abelian-steps.md) to obtain $\Omega_\gamma(H^3)$ witnesses, all on seven points by odd order. They are counted disjointly and $M^2q^4 H^3=n_1^3/(M q^2)$. This lower estimate uses the abelian removal input. The construction, the exact counts and the upper bounds above are elementary.

## 8. Extremal consequences

Let $w_*(n)\to\infty$ with $w_*(n)=o(\log n/\log\log n)$. The largest number of entries of a partial Latin table with at most $n^3\exp(-w_*(n))$ witnesses is
$$
                              (1/2+o(1))n^2.
$$
This holds even requiring extension to a full table and exclusion of all six-point witnesses in the chosen entries. For linear systems on one set the corresponding maximum is $(1/18+o(1))n^2$ under the same restriction on six-point witnesses. Indeed the upper bounds follow from [half cap](half-cap.md). For the lower bounds use §6 at each fixed $\delta<1/2$ and let $\delta$ increase to $1/2$ after taking limits. For a single set take the three parts of order $\lfloor n/3\rfloor$ and keep the remaining vertices isolated. For the single-set lower bound the marks can be embedded in Steiner triple systems along the orders in [three stars §7](three-stars.md), using the full table of §6. The no-Pasch restriction in that application concerns the marks.

Likewise one can colour $(1-o(1))n^2$ entries of full Latin tables with two colours under this witness budget in total. The construction at two marks does not give a two-colouring of every entry with that saving.

## 9. Checks

[DATA] [Checker](code/check_codex_circle_stars.py) exhausts 665444 projected pairs from (8) at $q=3,5,7,9$, checking the reading distribution and absence of intercalates. It also checks 1600 random formal-data instances of (4)–(6) including repeated and zero forms. With all forms repeated twelve times and an extra zero form in dimension one or two, it tests 921522 remote reading combinations by translation and another 340 actual completions and crossing tests. These finite checks are independent of the large-parameter probability bound.
